#!/usr/bin/env python3
"""Generate the GitHub Pages index.html from README content."""
html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Agent Task Scheduler · Agent 任务调度器</title>
  <meta name="description" content="轻量级任务调度器——比 cron 更聪明，专为 Agent 任务设计。任务用自然语言 prompt 定义，支持依赖链编排、失败重试、多平台投递。">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #0d1117;
      --bg-elevated: #161b22;
      --fg: #e6edf3;
      --fg-muted: #8b949e;
      --accent: #58a6ff;
      --accent-hover: #79b8ff;
      --green: #3fb950;
      --border: #30363d;
      --card: #161b22;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Noto Sans SC', system-ui, sans-serif;
      background: var(--bg);
      color: var(--fg);
      line-height: 1.6;
      min-height: 100vh;
    }
    code, pre { font-family: 'JetBrains Mono', monospace; }
    a { color: var(--accent); text-decoration: none; }
    a:hover { color: var(--accent-hover); text-decoration: underline; }
    .container { max-width: 900px; margin: 0 auto; padding: 0 24px; }
    
    /* Hero */
    .hero {
      padding: 80px 0 60px;
      text-align: center;
      background: radial-gradient(ellipse 80% 50% at 50% 0%, rgba(88,166,255,0.15), transparent 70%),
                  radial-gradient(ellipse 60% 40% at 50% 100%, rgba(63,185,80,0.1), transparent 60%);
    }
    .hero h1 {
      font-size: clamp(2.5rem, 6vw, 3.5rem);
      font-weight: 700;
      letter-spacing: -0.02em;
      margin-bottom: 16px;
      background: linear-gradient(135deg, var(--fg) 0%, var(--accent) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    .hero .tagline {
      font-size: clamp(1.1rem, 2.5vw, 1.35rem);
      color: var(--fg-muted);
      max-width: 700px;
      margin: 0 auto 32px;
      font-weight: 400;
    }
    .hero .badges { display: flex; gap: 12px; justify-content: center; flex-wrap: wrap; margin-bottom: 32px; }
    .badge {
      display: inline-flex; align-items: center; gap: 6px;
      padding: 6px 14px;
      background: var(--bg-elevated);
      border: 1px solid var(--border);
      border-radius: 999px;
      font-size: 0.85rem;
      color: var(--fg-muted);
    }
    .badge img { height: 18px; }
    .hero .cta { display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }
    .btn {
      display: inline-flex; align-items: center; gap: 8px;
      padding: 12px 28px;
      border-radius: 8px;
      font-weight: 600;
      font-size: 1rem;
      transition: all 0.15s ease;
      border: none;
      cursor: pointer;
    }
    .btn-primary {
      background: var(--accent);
      color: #0d1117;
    }
    .btn-primary:hover { background: var(--accent-hover); color: #0d1117; text-decoration: none; }
    .btn-secondary {
      background: var(--bg-elevated);
      color: var(--fg);
      border: 1px solid var(--border);
    }
    .btn-secondary:hover { background: var(--border); text-decoration: none; }
    
    /* Sections */
    section { padding: 64px 0; border-top: 1px solid var(--border); }
    section:first-of-type { border-top: none; }
    h2 { font-size: 1.75rem; font-weight: 700; margin-bottom: 24px; }
    h3 { font-size: 1.25rem; font-weight: 600; margin: 32px 0 16px; }
    p { color: var(--fg-muted); margin-bottom: 16px; }
    ul { margin-left: 24px; margin-bottom: 16px; color: var(--fg-muted); }
    li { margin-bottom: 8px; }
    
    /* Code blocks */
    pre {
      background: #010409;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      overflow-x: auto;
      margin: 16px 0;
      line-height: 1.5;
    }
    pre code { color: var(--fg); font-size: 0.9rem; }
    .token.comment { color: #6a737d; }
    .token.keyword { color: #ff7b72; }
    .token.string { color: #a5d6ff; }
    .token.function { color: #d2a8ff; }
    .token.number { color: #79c0ff; }
    .token.operator { color: #ffa657; }
    .token.punctuation { color: #c9d1d9; }
    
    /* Features grid */
    .features { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-top: 24px; }
    .feature-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 24px;
      transition: border-color 0.15s, transform 0.15s;
    }
    .feature-card:hover { border-color: var(--accent); transform: translateY(-2px); }
    .feature-card h3 { margin-top: 0; font-size: 1.1rem; display: flex; align-items: center; gap: 10px; }
    .feature-card .icon { font-size: 1.4rem; }
    
    /* Table */
    table { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 0.9rem; }
    th, td { padding: 12px 16px; text-align: left; border-bottom: 1px solid var(--border); }
    th { color: var(--fg); font-weight: 600; background: var(--bg-elevated); }
    td { color: var(--fg-muted); }
    tr:hover td { color: var(--fg); }
    
    /* Architecture */
    .arch { font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; line-height: 1.8; background: var(--bg-elevated); border: 1px solid var(--border); border-radius: 12px; padding: 24px; overflow-x: auto; }
    .arch .dim { color: var(--fg-muted); }
    .arch .green { color: var(--green); }
    .arch .blue { color: var(--accent); }
    
    /* Footer */
    footer { padding: 40px 0; text-align: center; color: var(--fg-muted); font-size: 0.9rem; border-top: 1px solid var(--border); }
    footer a { color: var(--fg-muted); }
    footer a:hover { color: var(--accent); }
    
    @media (max-width: 640px) {
      .hero { padding: 60px 0 40px; }
      section { padding: 48px 0; }
      .container { padding: 0 16px; }
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- Hero -->
    <header class="hero">
      <h1>Agent Task Scheduler</h1>
      <p class="tagline">轻量级任务调度器——比 cron 更聪明，专为 Agent 任务设计。任务用自然语言 prompt 定义，支持依赖链编排、失败重试、多平台投递。</p>
      <div class="badges">
        <span class="badge"><img src="https://img.shields.io/badge/license-MIT-green" alt="License"></span>
        <span class="badge"><img src="https://img.shields.io/badge/python-3.10+-blue" alt="Python"></span>
        <span class="badge"><img src="https://img.shields.io/github/actions/workflow/status/wholegale39/agent-scheduler/ci.yml" alt="CI"></span>
        <span class="badge"><img src="https://img.shields.io/github/stars/wholegale39/agent-scheduler" alt="Stars"></span>
      </div>
      <div class="cta">
        <a class="btn btn-primary" href="https://github.com/wholegale39/agent-scheduler">GitHub 仓库</a>
        <a class="btn btn-secondary" href="#快速开始">快速开始</a>
      </div>
    </header>

    <!-- 为什么做这个？ -->
    <section id="为什么做这个">
      <h2>为什么做这个？</h2>
      <p>我们用 Hermes Agent 跑定时任务（收盘汇总→画图→持仓汇总），原生 cron 的痛点：</p>
      <ul>
        <li>❌ 没有依赖链 — 得手动算时间错开</li>
        <li>❌ prompt 任务和 shell 脚本混着管</li>
        <li>❌ 失败了不会自动重试</li>
        <li>❌ 投递目标得各任务自己处理</li>
      </ul>
      <p>这个调度器把这些问题一次性解决。</p>
    </section>

    <!-- 核心特性 -->
    <section id="核心特性">
      <h2>✨ 核心特性</h2>
      <div class="features">
        <div class="feature-card">
          <h3><span class="icon">🔗</span> 依赖链编排</h3>
          <p>声明 <code>depends_on</code>，自动拓扑排序，下游任务接力执行</p>
        </div>
        <div class="feature-card">
          <h3><span class="icon">🔄</span> 失败重试</h3>
          <p>指数退避 + 连续失败告警，任务挂了自动重试</p>
        </div>
        <div class="feature-card">
          <h3><span class="icon">📮</span> 多平台投递</h3>
          <p>Feishu / Telegram / stdout / HTTP webhook 统一配置</p>
        </div>
        <div class="feature-card">
          <h3><span class="icon">🤖</span> LLM 原生集成</h3>
          <p>直接配 model + provider + system_prompt，prompt 任务零胶水</p>
        </div>
        <div class="feature-card">
          <h3><span class="icon">⏰</span> 灵活调度</h3>
          <p>cron 表达式 / interval（<code>every 30m</code>）/ 手动触发</p>
        </div>
        <div class="feature-card">
          <h3><span class="icon">📝</span> YAML 定义</h3>
          <p>任务文件放 <code>tasks/</code> 目录，启动时自动加载</p>
        </div>
      </div>
    </section>

    <!-- 快速开始 -->
    <section id="快速开始">
      <h2>🚀 快速开始</h2>
      <pre><code>git clone https://github.com/wholegale39/agent-scheduler.git
cd agent-scheduler

# 安装
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 配好你的 LLM API Key
export LLM_API_KEY="sk-..."

# 启动
python3 -m uvicorn src.main:app --host 0.0.0.0 --port 8767</code></pre>
    </section>

    <!-- 定义任务 -->
    <section id="定义任务">
      <h2>📝 定义任务</h2>
      <p>YAML 文件写任务定义，服务启动自动加载：</p>
      <pre><code># tasks/my-tasks.yaml
- name: market-summary
  description: "全球市场收盘汇总"
  type: prompt                # prompt | script | webhook
  schedule: "0 18 * * 1-5"    # cron 表达式或 "every 30m"
  prompt: |
    生成全球市场收盘汇总，包含 A股、港股、亚太、美股、欧洲、外汇。
  llm:
    provider: deepseek
    model: deepseek-chat
    system_prompt: "你是金融数据分析师"
  retry:
    max_attempts: 3

- name: gen-chart
  depends_on: [market-summary]  # 依赖链！
  type: script
  script: "/opt/data/scripts/gen_chart.sh"
  deliver:
    - platform: stdout
      target: console</code></pre>
    </section>

    <!-- API -->
    <section id="api">
      <h2>🔌 REST API</h2>
      <table>
        <thead>
          <tr><th>Method</th><th>Path</th><th>说明</th></tr>
        </thead>
        <tbody>
          <tr><td><code>GET</code></td><td><code>/health</code></td><td>健康检查</td></tr>
          <tr><td><code>GET</code></td><td><code>/tasks</code></td><td>任务列表与状态</td></tr>
          <tr><td><code>POST</code></td><td><code>/tasks</code></td><td>创建/更新任务</td></tr>
          <tr><td><code>DELETE</code></td><td><code>/tasks/{name}</code></td><td>删除任务</td></tr>
          <tr><td><code>POST</code></td><td><code>/tasks/{name}/run</code></td><td>手动触发执行</td></tr>
        </tbody>
      </table>
    </section>

    <!-- 配置 -->
    <section id="配置">
      <h2>⚙️ 配置</h2>
      <pre><code># config.yaml
db_path: data/scheduler.db
tasks_dir: tasks
api_port: 8767
default_llm:
  provider: deepseek
  model: deepseek-chat
  api_key_env: LLM_API_KEY
alert_on_failure_after: 3
alert_deliver:
  - platform: stdout
    target: console</code></pre>
    </section>

    <!-- 架构 -->
    <section id="架构">
      <h2>🏗️ 架构</h2>
      <pre class="arch"><span class="dim">FastAPI (8767)</span>
  └─ <span class="blue">APScheduler</span> — cron/interval 触发器
       └─ <span class="green">依赖拓扑排序</span>
            └─ <span class="dim">Executor</span> — 执行 prompt/script/webhook
                 └─ <span class="dim">Deliver</span> — 投递到各平台
                      └─ <span class="dim">SQLite</span> — 持久化状态+历史</pre>
    </section>

    <!-- 许可证 -->
    <section id="许可证">
      <h2>📄 许可证</h2>
      <p>MIT License — 详见 <a href="https://github.com/wholegale39/agent-scheduler/blob/main/LICENSE">LICENSE</a></p>
    </section>
  </div>

  <footer>
    <p>Built with ❤️ by <a href="https://github.com/wholegale39">wholegale39</a> · Powered by <a href="https://github.com/actions/pages">GitHub Pages</a></p>
  </footer>
</body>
</html>'''

import os
os.makedirs('_site', exist_ok=True)
with open('_site/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Site built to _site/')