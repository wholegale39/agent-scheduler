#!/usr/bin/env python3
"""Health check script for agent-scheduler - runs built-in example tasks and generates report."""

import asyncio
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from src.config import load_config
from src.models import TaskDef, TaskType, DeliveryTarget, LLMConfig, RetryConfig
from src.scheduler import AgentScheduler, parse_schedule


async def run_health_check():
    """Run scheduler self-check with built-in example tasks."""
    print("🔍 Starting Agent Scheduler health check...")
    
    # Create a temporary config for testing
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = Path(tmpdir) / "config.yaml"
        config_path.write_text(f"""
db_path: {tmpdir}/scheduler.db
tasks_dir: {tmpdir}/tasks
api_port: 8767
log_level: INFO
default_llm:
  provider: deepseek
  model: deepseek-chat
  api_key_env: LLM_API_KEY
  temperature: 0.7
  max_tokens: 8192
alert_on_failure_after: 3
alert_deliver:
  - platform: stdout
    target: console
""")
        
        # Create tasks directory with example tasks (simplified for health check)
        tasks_dir = Path(tmpdir) / "tasks"
        tasks_dir.mkdir()
        
        # Simple test task that just prints success
        example_task = {
            "name": "health-check-task",
            "description": "Health check test task",
            "type": "script",
            "schedule": "every 1m",
            "script": "echo 'Health check OK' && exit 0",
            "timeout_seconds": 30,
            "retry": {"max_attempts": 1},
            "deliver": [{"platform": "stdout", "target": "console"}]
        }
        
        import yaml
        (tasks_dir / "health-check.yaml").write_text(yaml.dump([example_task]))
        
        # Initialize scheduler
        scheduler = AgentScheduler(str(config_path))
        await scheduler.start()
        
        # Wait a moment for scheduler to initialize
        await asyncio.sleep(1)
        
        # Manually trigger the health check task
        print("🚀 Running health check task...")
        run = await scheduler.run_task_now("health-check-task")
        
        # Get status
        status = await scheduler.get_status()
        
        await scheduler.stop()
        
        # Generate report
        report = generate_report(run, status)
        return report


def generate_report(run, status):
    """Generate markdown health report."""
    now = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    
    lines = [
        f"# 🏥 Agent Scheduler Health Report",
        f"",
        f"**Generated:** {now}",
        f"**Scheduler Version:** 0.1.0",
        f"",
        f"## 📊 Summary",
        f"",
    ]
    
    if run:
        status_emoji = "✅" if run.status.value == "success" else "❌"
        lines.extend([
            f"- **Test Task:** `health-check-task`",
            f"- **Result:** {status_emoji} {run.status.value.upper()}",
            f"- **Duration:** {(run.finished_at - run.started_at).total_seconds():.2f}s" if run.started_at and run.finished_at else "- **Duration:** N/A",
            f"- **Output:** ```{run.output[:200] if run.output else 'No output'}```" if run.output else "- **Output:** No output",
            f"- **Error:** {run.error if run.error else 'None'}",
            f"",
        ])
    else:
        lines.extend([
            f"- **Test Task:** `health-check-task`",
            f"- **Result:** ❌ FAILED (task not found or not executed)",
            f"",
        ])
    
    lines.extend([
        f"## 📋 Scheduler Status",
        f"",
        f"- **Running:** {'✅ Yes' if status.get('running') else '❌ No'}",
        f"- **Task Count:** {status.get('task_count', 0)}",
        f"",
        f"## 📝 Task Details",
        f"",
    ])
    
    for task in status.get('tasks', []):
        lines.extend([
            f"### {task['name']}",
            f"- **Type:** {task['type']}",
            f"- **Schedule:** {task['schedule'] or 'manual'}",
            f"- **Depends on:** {', '.join(task['depends_on']) if task['depends_on'] else 'none'}",
            f"- **Dependents:** {', '.join(task['dependents']) if task['dependents'] else 'none'}",
            f"- **Enabled:** {'✅' if task['enabled'] else '❌'}",
            f"- **Last Status:** {task['last_status'] or 'never run'}",
            f"- **Last Run:** {task['last_run_at'] or 'never'}",
            f"- **Consecutive Failures:** {task['consecutive_failures']}",
            f"",
        ])
    
    lines.extend([
        f"---",
        f"*This report was generated automatically by the weekly health check workflow.*",
        f"*Repository: https://github.com/wholegale39/agent-scheduler*",
    ])
    
    return "\n".join(lines)


def main():
    """Main entry point."""
    try:
        report = asyncio.run(run_health_check())
        print(report)
        
        # Write report to file for GitHub Actions
        with open("health-report.md", "w") as f:
            f.write(report)
        print("\n📄 Report written to health-report.md")
        
    except Exception as e:
        error_report = f"""# 🏥 Agent Scheduler Health Report - ERROR

**Generated:** {datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")}

## ❌ Health Check Failed

**Error:** `{type(e).__name__}: {e}`

---

*This report was generated automatically by the weekly health check workflow.*
*Repository: https://github.com/wholegale39/agent-scheduler*
"""
        print(error_report)
        with open("health-report.md", "w") as f:
            f.write(error_report)
        sys.exit(1)


if __name__ == "__main__":
    main()