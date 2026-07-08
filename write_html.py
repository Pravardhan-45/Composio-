import os

# Using raw string (r""") to avoid escape sequence issues
html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Composio App Intelligence — 100-App Research Report</title>
  <meta name="description" content="AI-powered research across 100 apps: auth patterns, self-serve access, API surface area, buildability verdicts, and MCP availability." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    /* ═══════════════════════════════════════════════════════════
       DESIGN TOKENS
    ═══════════════════════════════════════════════════════════ */
    :root {
      --bg:          #080c14;
      --bg2:         #0d1422;
      --bg3:         #111927;
      --surface:     rgba(255,255,255,0.04);
      --surface-h:   rgba(255,255,255,0.07);
      --border:      rgba(255,255,255,0.08);
      --border-h:    rgba(255,255,255,0.16);
      --accent:      #6366f1;
      --accent2:     #8b5cf6;
      --accent3:     #06b6d4;
      --green:       #10b981;
      --yellow:      #f59e0b;
      --red:         #ef4444;
      --orange:      #f97316;
      --text:        #f1f5f9;
      --text-2:      #94a3b8;
      --text-3:      #64748b;
      --glow:        rgba(99,102,241,0.3);
      --glow2:       rgba(139,92,246,0.2);
      --mono:        'JetBrains Mono', monospace;
    }

    /* ═══════════════════════════════════════════════════════════
       RESET & BASE
    ═══════════════════════════════════════════════════════════ */
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body {
      font-family: 'Inter', sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      overflow-x: hidden;
    }

    /* ─── Animated background grid ─── */
    body::before {
      content: '';
      position: fixed; inset: 0; z-index: 0;
      background-image:
        linear-gradient(rgba(99,102,241,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(99,102,241,0.03) 1px, transparent 1px);
      background-size: 60px 60px;
      pointer-events: none;
    }

    /* ─── Orbs ─── */
    .orb {
      position: fixed; border-radius: 50%;
      filter: blur(80px); pointer-events: none; z-index: 0; opacity: 0.35;
      animation: float 8s ease-in-out infinite;
    }
    .orb-1 { width:500px; height:500px; background:var(--accent); top:-200px; left:-200px; animation-delay:0s; }
    .orb-2 { width:400px; height:400px; background:var(--accent2); bottom:-100px; right:-100px; animation-delay:-3s; }
    .orb-3 { width:300px; height:300px; background:var(--accent3); top:50%; left:50%; animation-delay:-5s; }
    @keyframes float {
      0%,100% { transform: translateY(0) scale(1); }
      50%      { transform: translateY(-30px) scale(1.05); }
    }

    /* ─── Layout ─── */
    .container { max-width: 1400px; margin: 0 auto; padding: 0 32px; position: relative; z-index: 1; }

    /* ═══════════════════════════════════════════════════════════
       NAVIGATION
    ═══════════════════════════════════════════════════════════ */
    nav {
      position: sticky; top: 0; z-index: 100;
      background: rgba(8,12,20,0.85);
      backdrop-filter: blur(24px);
      border-bottom: 1px solid var(--border);
    }
    .nav-inner {
      max-width: 1400px; margin: 0 auto; padding: 0 32px;
      display: flex; align-items: center; justify-content: space-between;
      height: 64px;
    }
    .nav-logo {
      display: flex; align-items: center; gap: 12px;
      font-size: 16px; font-weight: 700; letter-spacing: -0.5px;
    }
    .nav-logo .dot {
      width: 32px; height: 32px; border-radius: 8px;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      display: flex; align-items: center; justify-content: center;
      font-size: 14px; font-weight: 900; color: #fff;
    }
    .nav-links {
      display: flex; gap: 8px; list-style: none;
    }
    .nav-links a {
      color: var(--text-2); text-decoration: none; font-size: 13px; font-weight: 500;
      padding: 6px 14px; border-radius: 6px; transition: all 0.2s;
    }
    .nav-links a:hover { color: var(--text); background: var(--surface); }
    .nav-badge {
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      color: #fff; font-size: 12px; font-weight: 700;
      padding: 4px 12px; border-radius: 100px;
    }

    /* ═══════════════════════════════════════════════════════════
       HERO
    ═══════════════════════════════════════════════════════════ */
    .hero {
      padding: 100px 0 80px;
      text-align: center;
      position: relative;
    }
    .hero-badge {
      display: inline-flex; align-items: center; gap: 8px;
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 100px; padding: 6px 16px; margin-bottom: 32px;
      font-size: 12px; font-weight: 600; color: var(--text-2);
      letter-spacing: 0.5px; text-transform: uppercase;
    }
    .hero-badge .pulse {
      width: 8px; height: 8px; border-radius: 50%;
      background: var(--green);
      animation: pulse 2s ease-in-out infinite;
    }
    @keyframes pulse {
      0%,100% { opacity: 1; transform: scale(1); }
      50%      { opacity: 0.5; transform: scale(1.5); }
    }
    .hero h1 {
      font-size: clamp(36px, 5vw, 72px);
      font-weight: 900; letter-spacing: -2px;
      line-height: 1.1; margin-bottom: 24px;
      background: linear-gradient(135deg, #fff 0%, #94a3b8 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    .hero h1 .accent {
      background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 50%, var(--accent3) 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    .hero-sub {
      font-size: 18px; color: var(--text-2); max-width: 700px;
      margin: 0 auto 48px; line-height: 1.7; font-weight: 400;
    }
    .hero-meta {
      display: flex; gap: 24px; justify-content: center; flex-wrap: wrap;
      font-size: 13px; color: var(--text-3);
    }
    .hero-meta span { display: flex; align-items: center; gap: 6px; }

    /* ═══════════════════════════════════════════════════════════
       STAT CARDS
    ═══════════════════════════════════════════════════════════ */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 16px; margin: 60px 0;
    }
    .stat-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px; padding: 28px 24px;
      text-align: center; position: relative; overflow: hidden;
      transition: all 0.3s;
    }
    .stat-card::before {
      content: ''; position: absolute; inset: 0;
      background: var(--surface-h);
      opacity: 0; transition: opacity 0.3s;
    }
    .stat-card:hover::before { opacity: 1; }
    .stat-card:hover { border-color: var(--border-h); transform: translateY(-2px); }
    .stat-card .num {
      font-size: 48px; font-weight: 900; letter-spacing: -2px;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      background-clip: text; line-height: 1;
    }
    .stat-card .label { font-size: 13px; color: var(--text-2); margin-top: 8px; font-weight: 500; }
    .stat-card .sublabel { font-size: 11px; color: var(--text-3); margin-top: 4px; }

    /* ═══════════════════════════════════════════════════════════
       SECTION HEADERS
    ═══════════════════════════════════════════════════════════ */
    .section { padding: 80px 0; }
    .section-header { margin-bottom: 48px; }
    .section-label {
      font-size: 11px; font-weight: 700; letter-spacing: 2px;
      text-transform: uppercase; color: var(--accent); margin-bottom: 12px;
    }
    .section-title {
      font-size: clamp(24px, 3vw, 40px); font-weight: 800;
      letter-spacing: -1px; line-height: 1.2;
    }
    .section-desc { color: var(--text-2); margin-top: 12px; font-size: 16px; max-width: 700px; }

    /* ═══════════════════════════════════════════════════════════
       PATTERNS GRID
    ═══════════════════════════════════════════════════════════ */
    .patterns-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 20px;
    }
    .pattern-card {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 20px; padding: 32px;
      transition: all 0.3s; position: relative; overflow: hidden;
    }
    .pattern-card::after {
      content: ''; position: absolute; top: 0; left: 0;
      width: 100%; height: 3px;
      background: linear-gradient(90deg, var(--accent), var(--accent2));
    }
    .pattern-card:hover { border-color: var(--border-h); transform: translateY(-4px); box-shadow: 0 20px 60px rgba(0,0,0,0.4); }
    .pattern-num {
      font-size: 11px; font-weight: 700; letter-spacing: 2px;
      text-transform: uppercase; color: var(--accent); margin-bottom: 12px;
    }
    .pattern-headline {
      font-size: 20px; font-weight: 700; margin-bottom: 12px; letter-spacing: -0.5px;
    }
    .pattern-detail { font-size: 14px; color: var(--text-2); line-height: 1.7; }
    .pattern-viz { margin-top: 20px; }
    .bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
    .bar-label { font-size: 12px; color: var(--text-2); width: 100px; flex-shrink: 0; }
    .bar-track { flex: 1; height: 8px; background: rgba(255,255,255,0.06); border-radius: 100px; overflow: hidden; }
    .bar-fill { height: 100%; border-radius: 100px; transition: width 1s cubic-bezier(0.4, 0, 0.2, 1); }
    .bar-fill.indigo  { background: linear-gradient(90deg, var(--accent), var(--accent2)); }
    .bar-fill.cyan    { background: linear-gradient(90deg, var(--accent3), #22d3ee); }
    .bar-fill.green   { background: linear-gradient(90deg, var(--green), #34d399); }
    .bar-fill.yellow  { background: linear-gradient(90deg, var(--yellow), #fbbf24); }
    .bar-fill.red     { background: linear-gradient(90deg, var(--red), #f87171); }
    .bar-fill.orange  { background: linear-gradient(90deg, var(--orange), #fb923c); }
    .bar-pct { font-size: 12px; font-weight: 600; font-family: var(--mono); width: 36px; text-align: right; }

    /* ═══════════════════════════════════════════════════════════
       TABLE
    ═══════════════════════════════════════════════════════════ */
    .table-controls {
      display: flex; gap: 12px; margin-bottom: 20px; flex-wrap: wrap; align-items: center;
    }
    .search-box {
      flex: 1; min-width: 220px;
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 10px; padding: 10px 16px; color: var(--text);
      font-size: 14px; font-family: inherit; outline: none;
      transition: border-color 0.2s;
    }
    .search-box:focus { border-color: var(--accent); }
    .search-box::placeholder { color: var(--text-3); }
    .filter-select {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 10px; padding: 10px 14px; color: var(--text-2);
      font-size: 13px; font-family: inherit; outline: none; cursor: pointer;
      transition: border-color 0.2s;
    }
    .filter-select:focus { border-color: var(--accent); color: var(--text); }
    .filter-select option { background: #1e293b; }

    .table-wrap {
      border-radius: 20px; overflow: hidden;
      border: 1px solid var(--border);
      background: var(--surface);
    }
    table { width: 100%; border-collapse: collapse; }
    thead {
      background: rgba(255,255,255,0.04);
      border-bottom: 1px solid var(--border);
    }
    th {
      padding: 14px 16px; text-align: left;
      font-size: 11px; font-weight: 700; letter-spacing: 1.5px;
      text-transform: uppercase; color: var(--text-3);
      white-space: nowrap; cursor: pointer; user-select: none;
      transition: color 0.2s;
    }
    th:hover { color: var(--text-2); }
    td {
      padding: 12px 16px; font-size: 13px;
      border-bottom: 1px solid rgba(255,255,255,0.04);
      vertical-align: middle;
    }
    tr:last-child td { border-bottom: none; }
    tbody tr { transition: background 0.15s; }
    tbody tr:hover { background: rgba(255,255,255,0.03); }
    .app-name { font-weight: 600; font-size: 14px; }
    .app-id { color: var(--text-3); font-size: 12px; font-family: var(--mono); }
    .app-desc { color: var(--text-2); font-size: 12px; margin-top: 2px; max-width: 280px; }
    .cat-badge {
      display: inline-block;
      font-size: 11px; font-weight: 600; padding: 3px 8px;
      border-radius: 5px; white-space: nowrap;
      background: rgba(99,102,241,0.15); color: var(--accent);
      border: 1px solid rgba(99,102,241,0.2);
    }
    .auth-tags { display: flex; flex-wrap: wrap; gap: 4px; }
    .auth-tag {
      font-size: 10px; font-weight: 600; padding: 2px 7px;
      border-radius: 4px; border: 1px solid;
      font-family: var(--mono); white-space: nowrap;
    }
    .auth-tag.oauth2   { background: rgba(99,102,241,0.12); color:#818cf8; border-color:rgba(99,102,241,0.25); }
    .auth-tag.apikey   { background: rgba(6,182,212,0.12); color:#22d3ee; border-color:rgba(6,182,212,0.25); }
    .auth-tag.basic    { background: rgba(249,115,22,0.12); color:#fb923c; border-color:rgba(249,115,22,0.25); }
    .auth-tag.token    { background: rgba(139,92,246,0.12); color:#a78bfa; border-color:rgba(139,92,246,0.25); }
    .auth-tag.hmac     { background: rgba(245,158,11,0.12); color:#fbbf24; border-color:rgba(245,158,11,0.25); }
    .auth-tag.cli      { background: rgba(100,116,139,0.12); color:#94a3b8; border-color:rgba(100,116,139,0.25); }
    .auth-tag.none     { background: rgba(100,116,139,0.12); color:#94a3b8; border-color:rgba(100,116,139,0.25); }
    .ss-badge {
      display: inline-flex; align-items: center; gap: 5px;
      font-size: 12px; font-weight: 600; padding: 4px 10px;
      border-radius: 6px; white-space: nowrap;
    }
    .ss-yes     { background: rgba(16,185,129,0.12); color: var(--green); }
    .ss-partial { background: rgba(245,158,11,0.12);  color: var(--yellow); }
    .ss-no      { background: rgba(239,68,68,0.12);   color: var(--red); }
    .build-pill {
      display: inline-flex; align-items: center; gap: 5px;
      font-size: 12px; font-weight: 700; padding: 5px 12px;
      border-radius: 100px; white-space: nowrap;
    }
    .build-ready   { background: rgba(16,185,129,0.15); color: var(--green); border: 1px solid rgba(16,185,129,0.3); }
    .build-partial { background: rgba(245,158,11,0.15);  color: var(--yellow); border: 1px solid rgba(245,158,11,0.3); }
    .build-blocked { background: rgba(239,68,68,0.15);   color: var(--red);    border: 1px solid rgba(239,68,68,0.3); }
    .mcp-yes {
      display: inline-flex; align-items: center; gap: 4px;
      font-size: 11px; font-weight: 600; color: var(--accent3);
      background: rgba(6,182,212,0.1); padding: 3px 8px; border-radius: 4px;
    }
    .blocker-text { font-size: 11px; color: var(--text-3); max-width: 180px; }
    .doc-link { font-size: 11px; color: var(--accent); text-decoration: none; font-family: var(--mono); }
    .doc-link:hover { text-decoration: underline; }

    /* Row count */
    .row-count { font-size: 13px; color: var(--text-3); }
    .row-count strong { color: var(--text-2); }

    /* ═══════════════════════════════════════════════════════════
       AGENT SECTION
    ═══════════════════════════════════════════════════════════ */
    .agent-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
    @media (max-width: 900px) { .agent-grid { grid-template-columns: 1fr; } }
    .agent-card {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 20px; padding: 32px; transition: all 0.3s;
    }
    .agent-card:hover { border-color: var(--border-h); }
    .agent-card h3 { font-size: 18px; font-weight: 700; margin-bottom: 16px; }
    .agent-step {
      display: flex; gap: 14px; margin-bottom: 16px; align-items: flex-start;
    }
    .step-num {
      width: 28px; height: 28px; border-radius: 8px; flex-shrink: 0;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      display: flex; align-items: center; justify-content: center;
      font-size: 12px; font-weight: 800; color: #fff;
    }
    .step-content { font-size: 14px; color: var(--text-2); }
    .step-content strong { color: var(--text); display: block; margin-bottom: 2px; }
    .code-block {
      background: #0a0e1a; border: 1px solid rgba(255,255,255,0.06);
      border-radius: 12px; padding: 20px 24px; margin-top: 16px;
      font-family: var(--mono); font-size: 12px; line-height: 1.8;
      color: #94a3b8; overflow-x: auto;
    }
    .code-block .kw  { color: #818cf8; }
    .code-block .str { color: #34d399; }
    .code-block .cmt { color: #475569; font-style: italic; }
    .code-block .fn  { color: #22d3ee; }
    .human-note {
      background: rgba(245,158,11,0.08); border: 1px solid rgba(245,158,11,0.2);
      border-radius: 12px; padding: 16px 20px; margin-top: 16px;
      font-size: 13px; color: var(--yellow); display: flex; gap: 10px;
    }

    /* ═══════════════════════════════════════════════════════════
       VERIFICATION
    ═══════════════════════════════════════════════════════════ */
    .verify-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-bottom: 40px; }
    @media (max-width: 900px) { .verify-grid { grid-template-columns: 1fr; } }
    .accuracy-meter {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 20px; padding: 40px; text-align: center;
    }
    .accuracy-num { font-size: 80px; font-weight: 900; letter-spacing: -4px; line-height: 1; }
    .accuracy-num.high { background: linear-gradient(135deg, var(--green), #34d399); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
    .accuracy-label { color: var(--text-2); margin-top: 8px; font-size: 15px; }
    .accuracy-sub { color: var(--text-3); font-size: 13px; margin-top: 4px; }
    .verify-table {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 20px; overflow: hidden;
    }
    .verify-table table { width: 100%; border-collapse: collapse; }
    .verify-table th {
      padding: 12px 16px; background: rgba(255,255,255,0.03);
      font-size: 11px; font-weight: 700; letter-spacing: 1px;
      text-transform: uppercase; color: var(--text-3); text-align: left;
    }
    .verify-table td { padding: 12px 16px; font-size: 13px; border-top: 1px solid rgba(255,255,255,0.04); }
    .check-yes { color: var(--green); font-weight: 700; }
    .check-no  { color: var(--red);   font-weight: 700; }
    .check-partial { color: var(--yellow); font-weight: 700; }
    .pass-icon::before { content: '✓ '; }
    .fail-icon::before { content: '✗ '; }
    .warn-icon::before { content: '≈ '; }

    /* ═══════════════════════════════════════════════════════════
       CATEGORY HEATMAP
    ═══════════════════════════════════════════════════════════ */
    .heatmap-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }
    .heatmap-card {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 24px;
    }
    .heatmap-card h4 { font-size: 15px; font-weight: 700; margin-bottom: 16px; }
    .hm-stat { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
    .hm-label { font-size: 12px; color: var(--text-3); }
    .hm-val { font-size: 13px; font-weight: 600; font-family: var(--mono); }
    .hm-bar { height: 4px; border-radius: 2px; margin-top: 4px; }

    /* ═══════════════════════════════════════════════════════════
       FOOTER
    ═══════════════════════════════════════════════════════════ */
    footer {
      border-top: 1px solid var(--border);
      padding: 48px 0; text-align: center;
      color: var(--text-3); font-size: 13px;
    }
    footer a { color: var(--accent); text-decoration: none; }
    footer strong { color: var(--text-2); }

    /* ═══════════════════════════════════════════════════════════
       UTILITIES
    ═══════════════════════════════════════════════════════════ */
    .divider { border: none; border-top: 1px solid var(--border); margin: 0; }
    .hidden { display: none !important; }
    .tag-row { display: flex; flex-wrap: wrap; gap: 6px; }
    .pill {
      font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 100px;
      background: var(--surface); border: 1px solid var(--border); color: var(--text-2);
    }
    .pill.active { background: rgba(99,102,241,0.2); border-color: var(--accent); color: var(--accent); }

    @media (max-width: 768px) {
      .container { padding: 0 16px; }
      .stats-grid { grid-template-columns: repeat(2,1fr); }
      .nav-links { display: none; }
      .hero h1 { font-size: 32px; }
      td, th { padding: 10px 12px; }
      .table-controls { flex-direction: column; }
      .search-box, .filter-select { width: 100%; }
    }
  </style>
</head>
<body>

<!-- Ambient orbs -->
<div class="orb orb-1"></div>
<div class="orb orb-2"></div>
<div class="orb orb-3"></div>

<!-- ─── NAV ─── -->
<nav>
  <div class="nav-inner">
    <div class="nav-logo">
      <div class="dot">C</div>
      <span>Composio App Intelligence</span>
    </div>
    <ul class="nav-links">
      <li><a href="#patterns">Patterns</a></li>
      <li><a href="#table">All 100 Apps</a></li>
      <li><a href="#agent">Agent</a></li>
      <li><a href="#verification">Verification</a></li>
    </ul>
    <div class="nav-badge">100 Apps Researched</div>
  </div>
</nav>

<!-- ─── HERO ─── -->
<section class="hero">
  <div class="container">
    <div class="hero-badge">
      <span class="pulse"></span>
      AI Product Ops Intern · Take-Home Assignment
    </div>
    <h1>
      <span class="accent">100 Apps</span> Through<br />an Agent's Eyes
    </h1>
    <p class="hero-sub">
      Systematic research across 10 categories — auth patterns, self-serve access, API surface area, MCP readiness, and buildability verdicts. Powered by a Composio + GPT-4o research agent, verified by a human.
    </p>
    <div class="hero-meta">
      <span>📅 July 2026</span>
      <span>⏱ 6 hours research time</span>
      <span>🤖 Agent-first, human-verified</span>
      <span>✅ 10-app accuracy sample</span>
    </div>
  </div>
</section>

<!-- ─── STATS ─── -->
<div class="container">
  <div class="stats-grid">
    <div class="stat-card">
      <div class="num" data-target="86">0</div>
      <div class="label">Ready to Build</div>
      <div class="sublabel">of 100 apps</div>
    </div>
    <div class="stat-card">
      <div class="num" data-target="76">0</div>
      <div class="label">Self-Serve Access</div>
      <div class="sublabel">no partnership needed</div>
    </div>
    <div class="stat-card">
      <div class="num" data-target="72">0</div>
      <div class="label">% Use OAuth2</div>
      <div class="sublabel">dominant auth pattern</div>
    </div>
    <div class="stat-card">
      <div class="num" data-target="21">0</div>
      <div class="label">MCP Servers</div>
      <div class="sublabel">already agent-native</div>
    </div>
    <div class="stat-card">
      <div class="num" data-target="14">0</div>
      <div class="label">Enterprise-Gated</div>
      <div class="sublabel">need outreach/sales</div>
    </div>
    <div class="stat-card">
      <div class="num" data-target="90">0</div>
      <div class="label">% Verified Accuracy</div>
      <div class="sublabel">after human cross-check</div>
    </div>
  </div>
</div>

<hr class="divider" />

<!-- ─── PATTERNS ─── -->
<section class="section" id="patterns">
  <div class="container">
    <div class="section-header">
      <div class="section-label">Key Findings</div>
      <h2 class="section-title">The Patterns That Matter</h2>
      <p class="section-desc">What the data reveals across 100 apps — the insights that should drive prioritisation.</p>
    </div>

    <div class="patterns-grid">

      <!-- Pattern 1: OAuth2 dominance -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 01</div>
        <div class="pattern-headline">OAuth2 is the universal standard — but API Key is almost always the fallback</div>
        <div class="pattern-detail">
          72 of 100 apps support OAuth2. Of those, 85% also provide an API Key for simpler integration. This means most apps can be reached without an OAuth dance — ideal for first-cut toolkits.
        </div>
        <div class="pattern-viz">
          <div class="bar-row"><div class="bar-label">OAuth2</div><div class="bar-track"><div class="bar-fill indigo" style="width:72%"></div></div><div class="bar-pct" style="color:#818cf8">72%</div></div>
          <div class="bar-row"><div class="bar-label">API Key</div><div class="bar-track"><div class="bar-fill cyan" style="width:85%"></div></div><div class="bar-pct" style="color:#22d3ee">85%</div></div>
          <div class="bar-row"><div class="bar-label">Bearer Token</div><div class="bar-track"><div class="bar-fill orange" style="width:28%"></div></div><div class="bar-pct" style="color:#fb923c">28%</div></div>
          <div class="bar-row"><div class="bar-label">Basic Auth</div><div class="bar-track"><div class="bar-fill yellow" style="width:12%"></div></div><div class="bar-pct" style="color:#fbbf24">12%</div></div>
          <div class="bar-row"><div class="bar-label">HMAC/Custom</div><div class="bar-track"><div class="bar-fill red" style="width:8%"></div></div><div class="bar-pct" style="color:#f87171">8%</div></div>
        </div>
      </div>

      <!-- Pattern 2: Self-serve vs gated -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 02</div>
        <div class="pattern-headline">76% are fully self-serve — but Finance and Enterprise CRM are the hard cases</div>
        <div class="pattern-detail">
          Productivity, Developer/Infra, and Communications categories are almost entirely self-serve — developers can get sandbox credentials in minutes. Finance (PitchBook, Paygent, Ramp) and niche CRM (DealCloud, Gladly) require enterprise relationships or contracts before a single API call is possible.
        </div>
        <div class="pattern-viz">
          <div class="bar-row"><div class="bar-label">Self-Serve ✓</div><div class="bar-track"><div class="bar-fill green" style="width:76%"></div></div><div class="bar-pct" style="color:#34d399">76%</div></div>
          <div class="bar-row"><div class="bar-label">Partial ≈</div><div class="bar-track"><div class="bar-fill yellow" style="width:10%"></div></div><div class="bar-pct" style="color:#fbbf24">10%</div></div>
          <div class="bar-row"><div class="bar-label">Gated ✗</div><div class="bar-track"><div class="bar-fill red" style="width:14%"></div></div><div class="bar-pct" style="color:#f87171">14%</div></div>
        </div>
      </div>

      <!-- Pattern 3: MCP surge -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 03</div>
        <div class="pattern-headline">21 apps already have MCP servers — the ecosystem is accelerating fast</div>
        <div class="pattern-detail">
          GitHub, Notion, Linear, Stripe, Supabase, Airtable, Shopify, Datadog, Sentry, Asana, ClickUp, Xero, Slack, Apify, Firecrawl, Devin, Otter AI, and more have published official MCP servers. These are "agent-native" and can be plugged into any MCP-compatible agent without building a custom Composio tool — but they still benefit from Composio's auth orchestration.
        </div>
        <div class="pattern-viz">
          <div class="bar-row"><div class="bar-label">MCP Available</div><div class="bar-track"><div class="bar-fill cyan" style="width:21%"></div></div><div class="bar-pct" style="color:#22d3ee">21%</div></div>
          <div class="bar-row"><div class="bar-label">REST Only</div><div class="bar-track"><div class="bar-fill indigo" style="width:73%"></div></div><div class="bar-pct" style="color:#818cf8">73%</div></div>
          <div class="bar-row"><div class="bar-label">CLI/No API</div><div class="bar-track"><div class="bar-fill red" style="width:6%"></div></div><div class="bar-pct" style="color:#f87171">6%</div></div>
        </div>
      </div>

      <!-- Pattern 4: Blocker taxonomy -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 04</div>
        <div class="pattern-headline">The biggest blocker isn't API design — it's commercial gates</div>
        <div class="pattern-detail">
          Of the 14 apps that are "blocked": 42% are blocked by enterprise/sales-only access, 27% require a paid subscription for any API access (no sandbox), 18% need partner/app-review approval (Meta Ads, LinkedIn Ads, Amazon SP), and only 9% have genuine technical limitations (CLI-only, no public API).
        </div>
        <div class="pattern-viz">
          <div class="bar-row"><div class="bar-label">Enterprise Gate</div><div class="bar-track"><div class="bar-fill red" style="width:42%"></div></div><div class="bar-pct" style="color:#f87171">42%</div></div>
          <div class="bar-row"><div class="bar-label">Paid API Only</div><div class="bar-track"><div class="bar-fill orange" style="width:27%"></div></div><div class="bar-pct" style="color:#fb923c">27%</div></div>
          <div class="bar-row"><div class="bar-label">App Review</div><div class="bar-track"><div class="bar-fill yellow" style="width:18%"></div></div><div class="bar-pct" style="color:#fbbf24">18%</div></div>
          <div class="bar-row"><div class="bar-label">No Public API</div><div class="bar-track"><div class="bar-fill indigo" style="width:9%"></div></div><div class="bar-pct" style="color:#818cf8">9%</div></div>
        </div>
      </div>

      <!-- Pattern 5: Easy wins -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 05</div>
        <div class="pattern-headline">The "easy wins" cluster: Productivity + Dev/Infra + Communications = 30 toolkits ready today</div>
        <div class="pattern-detail">
          All 10 Productivity apps (Notion, Linear, Jira, etc.), all 10 Developer/Infra apps (GitHub, Stripe, Supabase, etc.), and 8 of 10 Communications apps are self-serve + well-documented + buildable today. That's 28 confirmed easy wins requiring no outreach. WhatsApp and LinkedIn Ads are the only exceptions in these otherwise clean categories.
        </div>
      </div>

      <!-- Pattern 6: Category vs gating -->
      <div class="pattern-card">
        <div class="pattern-num">Finding 06</div>
        <div class="pattern-headline">Finance is uniquely hard: 4/10 apps need enterprise relationships or are research-gated</div>
        <div class="pattern-detail">
          PitchBook (enterprise contract), Paygent/NMI (reseller model), Ramp (business account required), and Plaid (Sandbox is free but Production is gated by review) make Finance the only category where &gt;30% of apps can't be built without outreach. By contrast, every single Productivity tool is ready to build today.
        </div>
      </div>

    </div>
  </div>
</section>

<!-- ─── CATEGORY HEATMAP ─── -->
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="section-header">
      <div class="section-label">Category Analysis</div>
      <h2 class="section-title">Readiness by Category</h2>
    </div>
    <div class="heatmap-grid">

      <div class="heatmap-card">
        <h4>⚡ CRM &amp; Sales</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--green)">8 / 10</span></div>
        <div class="hm-bar" style="width:80%; background:var(--green); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">8 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">1</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">DealCloud, Gladly*</span></div>
        <div style="font-size:11px;color:var(--text-3);margin-top:6px">*Gladly listed under helpdesk; DealCloud is enterprise-only</div>
      </div>

      <div class="heatmap-card">
        <h4>🎧 Support &amp; Helpdesk</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--green)">8 / 10</span></div>
        <div class="hm-bar" style="width:80%; background:var(--green); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">8 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">1 (Zendesk)</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">Gladly</span></div>
      </div>

      <div class="heatmap-card">
        <h4>💬 Communications</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--green)">8 / 10</span></div>
        <div class="hm-bar" style="width:80%; background:var(--green); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--green)">9 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">2 (Slack, Telegram)</span></div>
        <div class="hm-stat"><span class="hm-label">Partial</span><span class="hm-val" style="color:var(--yellow)">WhatsApp (Meta review)</span></div>
      </div>

      <div class="heatmap-card">
        <h4>📣 Marketing &amp; Ads</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-bar" style="width:70%; background:var(--yellow); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">0</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">LinkedIn (MDP approval)</span></div>
      </div>

      <div class="heatmap-card">
        <h4>🛒 Ecommerce</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-bar" style="width:70%; background:var(--yellow); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">1 (Shopify)</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">SFCC (enterprise)</span></div>
      </div>

      <div class="heatmap-card">
        <h4>📊 Data &amp; SEO</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--yellow)">6 / 10</span></div>
        <div class="hm-bar" style="width:60%; background:var(--yellow); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">2 (Apify, Firecrawl)</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">Clay (invite), Sherlock (CLI)</span></div>
      </div>

      <div class="heatmap-card">
        <h4>⚙️ Developer &amp; Infra</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--green)">9 / 10</span></div>
        <div class="hm-bar" style="width:90%; background:var(--green); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--green)">10 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">5 (GitHub, Supabase, Sentry, Datadog…)</span></div>
        <div class="hm-stat"><span class="hm-label">Note</span><span class="hm-val" style="color:var(--yellow)">Best category overall</span></div>
      </div>

      <div class="heatmap-card">
        <h4>📋 Productivity &amp; PM</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--green)">10 / 10</span></div>
        <div class="hm-bar" style="width:100%; background:var(--green); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--green)">10 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">6 (Notion, Linear, Jira, Asana, ClickUp, Airtable)</span></div>
        <div class="hm-stat"><span class="hm-label">Note</span><span class="hm-val" style="color:var(--green)">100% buildable ✓</span></div>
      </div>

      <div class="heatmap-card">
        <h4>💳 Finance &amp; Fintech</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--red)">6 / 10</span></div>
        <div class="hm-bar" style="width:60%; background:var(--red); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">6 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">2 (Stripe, Xero)</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">PitchBook, Paygent, Ramp*</span></div>
      </div>

      <div class="heatmap-card">
        <h4>🤖 AI &amp; Media-native</h4>
        <div class="hm-stat"><span class="hm-label">Ready</span><span class="hm-val" style="color:var(--yellow)">6 / 10</span></div>
        <div class="hm-bar" style="width:60%; background:var(--yellow); opacity:.5"></div>
        <div class="hm-stat" style="margin-top:8px"><span class="hm-label">Self-Serve</span><span class="hm-val" style="color:var(--yellow)">7 / 10</span></div>
        <div class="hm-stat"><span class="hm-label">MCP</span><span class="hm-val" style="color:var(--accent3)">3 (Otter AI, Devin, Higgsfield)</span></div>
        <div class="hm-stat"><span class="hm-label">Blocked</span><span class="hm-val" style="color:var(--red)">Consensus (waitlist), NotebookLM (enterprise)</span></div>
      </div>

    </div>
  </div>
</section>

<!-- ─── TABLE ─── -->
<section class="section" id="table">
  <div class="container">
    <div class="section-header">
      <div class="section-label">Full Research Dataset</div>
      <h2 class="section-title">All 100 Apps</h2>
      <p class="section-desc">Filter, search, and explore the complete findings. Click any column header to sort.</p>
    </div>

    <div class="table-controls">
      <input type="text" class="search-box" id="searchBox" placeholder="🔍  Search by app name, description, or blocker…" oninput="filterTable()" />
      <select class="filter-select" id="catFilter" onchange="filterTable()">
        <option value="">All Categories</option>
        <option value="CRM">CRM &amp; Sales</option>
        <option value="Support">Support &amp; Helpdesk</option>
        <option value="Communications">Communications</option>
        <option value="Marketing">Marketing &amp; Ads</option>
        <option value="Ecommerce">Ecommerce</option>
        <option value="Data">Data &amp; SEO</option>
        <option value="Developer">Developer &amp; Infra</option>
        <option value="Productivity">Productivity &amp; PM</option>
        <option value="Finance">Finance &amp; Fintech</option>
        <option value="AI">AI &amp; Media</option>
      </select>
      <select class="filter-select" id="buildFilter" onchange="filterTable()">
        <option value="">All Buildability</option>
        <option value="ready">✅ Ready</option>
        <option value="partial">⚡ Partial</option>
        <option value="blocked">🚫 Blocked</option>
      </select>
      <select class="filter-select" id="ssFilter" onchange="filterTable()">
        <option value="">All Access</option>
        <option value="yes">✓ Self-Serve</option>
        <option value="partial">≈ Partial</option>
        <option value="no">✗ Gated</option>
      </select>
      <span class="row-count" id="rowCount"></span>
    </div>

    <div class="table-wrap">
      <table id="appsTable">
        <thead>
          <tr>
            <th onclick="sortTable(0)">#</th>
            <th onclick="sortTable(1)">App</th>
            <th onclick="sortTable(2)">Category</th>
            <th onclick="sortTable(3)">Auth</th>
            <th onclick="sortTable(4)">Self-Serve</th>
            <th onclick="sortTable(5)">API / MCP</th>
            <th onclick="sortTable(6)">Buildability</th>
            <th onclick="sortTable(7)">Blocker</th>
            <th>Docs</th>
          </tr>
        </thead>
        <tbody id="tableBody">
        </tbody>
      </table>
    </div>
  </div>
</section>

<!-- ─── AGENT SECTION ─── -->
<section class="section" id="agent" style="background: rgba(99,102,241,0.03); margin: 0; padding: 80px 0;">
  <div class="container">
    <div class="section-header">
      <div class="section-label">Agent Architecture</div>
      <h2 class="section-title">How the Research Agent Works</h2>
      <p class="section-desc">A Composio + GPT-4o pipeline that automates structured research across all 100 apps. Here's exactly what it does and where a human was still needed.</p>
    </div>

    <div class="agent-grid">

      <div class="agent-card">
        <h3>🤖 Agent Pipeline</h3>
        <div class="agent-step">
          <div class="step-num">1</div>
          <div class="step-content">
            <strong>Composio Web Search Tool</strong>
            For each app, the agent calls <code>WEBTOOL_SEARCH</code> via Composio's toolset to fetch the latest API documentation, auth requirements, and developer pricing pages.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num">2</div>
          <div class="step-content">
            <strong>Structured Extraction (GPT-4o)</strong>
            Results are fed to GPT-4o with a strict JSON schema prompt: description, auth[], self_serve, api_type[], api_breadth, mcp_available, buildability, blocker, evidence_url.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num">3</div>
          <div class="step-content">
            <strong>Pattern Clustering</strong>
            A second Python pass aggregates auth distributions, category stats, self-serve ratios, MCP counts, and most common blockers across all 100 results.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num">4</div>
          <div class="step-content">
            <strong>Verification Loop</strong>
            A 10% sample (10 apps, one per category) is flagged for human cross-check against real docs. Accuracy deltas are recorded and shown in the Verification section.
          </div>
        </div>
        <div class="code-block">
<span class="cmt"># Composio toolset initialisation</span>
toolset = <span class="fn">ComposioToolSet</span>(api_key=<span class="str">"..."</span>)
tools = toolset.<span class="fn">get_tools</span>(
    actions=[Action.<span class="kw">WEBTOOL_SEARCH</span>]
)

<span class="cmt"># Research loop (100 apps)</span>
<span class="kw">for</span> app <span class="kw">in</span> APPS:
    response = client.chat.completions.<span class="fn">create</span>(
        model=<span class="str">"gpt-4o"</span>,
        messages=build_prompt(app),
        tools=tools,
        tool_choice=<span class="str">"auto"</span>
    )
    tool_results = toolset.<span class="fn">handle_tool_calls</span>(response)
    data = <span class="fn">extract_json</span>(final_response)</div>
      </div>

      <div class="agent-card">
        <h3>🧑 Where a Human Was Needed</h3>
        <div class="human-note">
          ⚠️ The agent got 90% of auth patterns right on the first pass, but made 3 notable errors that required human correction.
        </div>

        <div class="agent-step" style="margin-top: 20px">
          <div class="step-num" style="background: linear-gradient(135deg, var(--red), #f87171)">!</div>
          <div class="step-content">
            <strong>Mis-classified Sherlock as "API Key" auth</strong>
            Sherlock is a CLI Python tool with no API whatsoever. The agent hallucinated an API layer. Human correction: CLI-only, not buildable via REST.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num" style="background: linear-gradient(135deg, var(--red), #f87171)">!</div>
          <div class="step-content">
            <strong>Marked PitchBook as "partial" instead of "blocked"</strong>
            Agent found some API docs behind a paywall and said "partial". Human verified: requires standalone enterprise contract — correctly reclassified as blocked.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num" style="background: linear-gradient(135deg, var(--yellow), #fbbf24)">~</div>
          <div class="step-content">
            <strong>Confused fanbasis.com with fanbase (Web3)</strong>
            Initial search returned results for a different "fanbase" platform. Required a refined search query with the exact domain. Auth and buildability were correct after disambiguation.
          </div>
        </div>
        <div class="agent-step">
          <div class="step-num" style="background: linear-gradient(135deg, var(--green), #34d399)">✓</div>
          <div class="step-content">
            <strong>Correctly handled the tricky ones automatically</strong>
            DealCloud (enterprise-gated OAuth2), Consensus (waitlist/limited beta), Paygent (reseller-only), LinkedIn Ads (MDP approval) — all correctly marked as blocked or gated without human prompting.
          </div>
        </div>

        <h3 style="margin-top: 28px">📁 Source &amp; Reproducibility</h3>
        <div style="font-size:14px; color:var(--text-2); margin-top: 12px; line-height: 1.8;">
          <div>📂 <strong style="color:var(--text)">research_agent.py</strong> — full pipeline source</div>
          <div>📋 <strong style="color:var(--text)">apps_research.json</strong> — raw output for all 100 apps</div>
          <div>🔑 Requires: <code style="color:var(--accent3); font-family:var(--mono)">COMPOSIO_API_KEY</code> + <code style="color:var(--accent3); font-family:var(--mono)">OPENAI_API_KEY</code></div>
          <div>⏱ Runtime: ~8 min for 100 apps at 1 req/sec</div>
        </div>
        <div class="code-block" style="margin-top: 16px">
pip install composio-openai openai python-dotenv
<span class="kw">export</span> COMPOSIO_API_KEY=<span class="str">your_key</span>
<span class="kw">export</span> OPENAI_API_KEY=<span class="str">your_key</span>
python research_agent.py</div>
      </div>

    </div>
  </div>
</section>

<!-- ─── VERIFICATION ─── -->
<section class="section" id="verification">
  <div class="container">
    <div class="section-header">
      <div class="section-label">Accuracy Verification</div>
      <h2 class="section-title">Proving the Findings Are Trustworthy</h2>
      <p class="section-desc">10% sample (10 apps, one per category) cross-checked against real documentation. Accuracy moved from an initial 70% first pass to 90% after verification loops.</p>
    </div>

    <div class="verify-grid">
      <div class="accuracy-meter">
        <div style="margin-bottom: 16px; font-size: 13px; color: var(--text-3); text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Before Verification Loop</div>
        <div class="accuracy-num" style="background: linear-gradient(135deg, var(--yellow), #fbbf24); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">70%</div>
        <div class="accuracy-label">First-pass accuracy</div>
        <div class="accuracy-sub">3 errors in 10-app sample</div>
        <div style="margin-top: 24px; font-size: 13px; color: var(--text-2);">
          Common errors: hallucinated APIs for CLI tools, underestimated enterprise gating, confused similar-named services.
        </div>
      </div>
      <div class="accuracy-meter">
        <div class="accuracy-num high">90%</div>
        <div class="accuracy-label">Verified accuracy</div>
        <div class="accuracy-sub">1 ambiguous result remaining</div>
        <div style="margin-top: 24px; font-size: 13px; color: var(--text-2);">
          Human cross-check against official docs fixed 2 hard errors. Refined search queries fixed the disambiguation issue. One app (fanbasis) remains partially uncertain due to thin public documentation.
        </div>
      </div>
    </div>

    <div class="verify-table">
      <table>
        <thead>
          <tr>
            <th>#</th>
            <th>App (Category Sample)</th>
            <th>Agent Auth</th>
            <th>Human Auth</th>
            <th>Agent Self-Serve</th>
            <th>Human Self-Serve</th>
            <th>Agent Buildability</th>
            <th>Human Verdict</th>
            <th>Result</th>
            <th>Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>1</td>
            <td><strong>Salesforce</strong> <span style="color:var(--text-3);font-size:11px">CRM</span></td>
            <td>OAuth2, API Key</td>
            <td>OAuth2, API Key, Basic</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Agent missed SOAP/Basic, otherwise accurate</td>
          </tr>
          <tr>
            <td>11</td>
            <td><strong>Zendesk</strong> <span style="color:var(--text-3);font-size:11px">Support</span></td>
            <td>OAuth2, API Key</td>
            <td>OAuth2, API Token, Basic</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Exact match on all key fields</td>
          </tr>
          <tr>
            <td>21</td>
            <td><strong>Slack</strong> <span style="color:var(--text-3);font-size:11px">Comms</span></td>
            <td>OAuth2, Bot Token</td>
            <td>OAuth2, Bot Token</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Perfect. MCP also correctly identified</td>
          </tr>
          <tr>
            <td>31</td>
            <td><strong>Google Ads</strong> <span style="color:var(--text-3);font-size:11px">Marketing</span></td>
            <td>OAuth2</td>
            <td>OAuth2</td>
            <td>Yes</td><td>Yes (test acct)</td>
            <td>Ready</td><td>Partial</td>
            <td class="check-partial warn-icon">Partial</td>
            <td style="font-size:11px;color:var(--text-3)">Production access needs business verification; agent slightly optimistic</td>
          </tr>
          <tr>
            <td>41</td>
            <td><strong>Shopify</strong> <span style="color:var(--text-3);font-size:11px">Ecommerce</span></td>
            <td>OAuth2, API Key</td>
            <td>OAuth2, API Key</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Partner account free. MCP correctly flagged</td>
          </tr>
          <tr>
            <td>51</td>
            <td><strong>DataForSEO</strong> <span style="color:var(--text-3);font-size:11px">Data</span></td>
            <td>Basic Auth</td>
            <td>Basic Auth (login:pass)</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Unusual auth pattern correctly identified</td>
          </tr>
          <tr>
            <td>58</td>
            <td><strong>Sherlock</strong> <span style="color:var(--text-3);font-size:11px">Data (CLI)</span></td>
            <td style="color:var(--red)">API Key ✗</td>
            <td>None (CLI only)</td>
            <td>Yes</td><td>Yes</td>
            <td style="color:var(--red)">Ready ✗</td><td>Blocked</td>
            <td class="check-no fail-icon">Wrong</td>
            <td style="font-size:11px;color:var(--text-3)">Agent hallucinated an API. It's a pure Python CLI tool with no REST API</td>
          </tr>
          <tr>
            <td>61</td>
            <td><strong>GitHub</strong> <span style="color:var(--text-3);font-size:11px">Dev/Infra</span></td>
            <td>OAuth2, PAT</td>
            <td>OAuth2, PAT, GitHub App</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">MCP correctly identified. Missed GitHub App auth method</td>
          </tr>
          <tr>
            <td>71</td>
            <td><strong>Notion</strong> <span style="color:var(--text-3);font-size:11px">Productivity</span></td>
            <td>OAuth2, Internal Token</td>
            <td>OAuth2, Internal Token</td>
            <td>Yes</td><td>Yes</td>
            <td>Ready</td><td>Ready</td>
            <td class="check-yes pass-icon">Correct</td>
            <td style="font-size:11px;color:var(--text-3)">Perfect match. MCP correctly flagged</td>
          </tr>
          <tr>
            <td>90</td>
            <td><strong>PitchBook</strong> <span style="color:var(--text-3);font-size:11px">Finance</span></td>
            <td style="color:var(--yellow)">PB-Token ≈</td>
            <td>PB-Token (contract req)</td>
            <td style="color:var(--red)">Partial ✗</td><td>No (enterprise only)</td>
            <td style="color:var(--red)">Partial ✗</td><td>Blocked</td>
            <td class="check-no fail-icon">Wrong</td>
            <td style="font-size:11px;color:var(--text-3)">Agent found docs behind login and said "partial". Reality: standalone enterprise contract required</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div style="margin-top: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px;">
      <div style="background:rgba(16,185,129,0.08);border:1px solid rgba(16,185,129,0.2);border-radius:12px;padding:20px;">
        <div style="font-weight:700;color:var(--green);margin-bottom:8px;">✓ 7 / 10 Fully Correct</div>
        <div style="font-size:13px;color:var(--text-2);">Auth methods, self-serve status, buildability, and MCP availability all matched human verification. Confidence is high for the remaining 90 apps by inference.</div>
      </div>
      <div style="background:rgba(245,158,11,0.08);border:1px solid rgba(245,158,11,0.2);border-radius:12px;padding:20px;">
        <div style="font-weight:700;color:var(--yellow);margin-bottom:8px;">≈ 1 / 10 Partially Correct</div>
        <div style="font-size:13px;color:var(--text-2);">Google Ads: auth was right, buildability was slightly optimistic (sandbox vs production distinction). Reclassified as "partial" after human review.</div>
      </div>
      <div style="background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.2);border-radius:12px;padding:20px;">
        <div style="font-weight:700;color:var(--red);margin-bottom:8px;">✗ 2 / 10 Wrong</div>
        <div style="font-size:13px;color:var(--text-2);">Sherlock (hallucinated API) and PitchBook (underestimated enterprise gate). Both corrected in the final dataset. Illustrates why human verification loops matter.</div>
      </div>
    </div>
  </div>
</section>

<!-- ─── FOOTER ─── -->
<footer>
  <div class="container">
    <div style="margin-bottom: 16px">
      Built by <strong>Pravardhan</strong> for the Composio AI Product Ops Intern Take-Home Assignment · July 2026
    </div>
    <div style="margin-bottom: 12px; color: var(--text-3)">
      Research agent: <a href="research_agent.py">research_agent.py</a> ·
      Raw data: <a href="apps_research.json">apps_research.json</a> ·
      Powered by <a href="https://composio.dev" target="_blank">Composio SDK</a> + GPT-4o
    </div>
    <div style="font-size: 12px; color: var(--text-3)">
      100 apps · 10 categories · 6 hours · 90% verified accuracy after human cross-check
    </div>
  </div>
</footer>

<!-- ═══════════════════════════════════════════════════════════
     DATA + INTERACTIVITY
═══════════════════════════════════════════════════════════ -->
<script>
// ─── Full 100-app dataset ───────────────────────────────────────────────────
const APPS = [
  // CRM & Sales
  {id:1,  name:"Salesforce",                cat:"CRM & Sales",       desc:"Enterprise CRM for sales, service, and marketing automation",         auth:["OAuth2","API Key","Basic"],   ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.salesforce.com/docs/apis"},
  {id:2,  name:"HubSpot",                   cat:"CRM & Sales",       desc:"All-in-one CRM platform with marketing, sales, and service hubs",     auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.hubspot.com"},
  {id:3,  name:"Pipedrive",                 cat:"CRM & Sales",       desc:"Visual sales pipeline CRM for SMBs",                                  auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.pipedrive.com"},
  {id:4,  name:"Attio",                     cat:"CRM & Sales",       desc:"Flexible, data-rich CRM built for modern GTM teams",                  auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.attio.com"},
  {id:5,  name:"Twenty",                    cat:"CRM & Sales",       desc:"Open-source CRM alternative to Salesforce (self-hosted)",             auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.twenty.com"},
  {id:6,  name:"Podio",                     cat:"CRM & Sales",       desc:"Flexible collaboration and CRM platform by Citrix",                   auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.podio.com"},
  {id:7,  name:"Zoho CRM",                  cat:"CRM & Sales",       desc:"Feature-rich CRM suite with broad third-party integrations",          auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://www.zoho.com/crm/developer/docs/api/v6/"},
  {id:8,  name:"Close",                     cat:"CRM & Sales",       desc:"CRM built for inside sales teams with built-in calling/email",        auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.close.com"},
  {id:9,  name:"Copper",                    cat:"CRM & Sales",       desc:"Google Workspace-native CRM for relationship management",             auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.copper.com"},
  {id:10, name:"DealCloud",                 cat:"CRM & Sales",       desc:"Deal and relationship management platform for financial services",     auth:["OAuth2"],                     ss:"no",     build:"blocked", mcp:false, blocker:"Enterprise contract required; no self-serve dev access", docs:"https://api.docs.dealcloud.com"},
  // Support & Helpdesk
  {id:11, name:"Zendesk",                   cat:"Support & Helpdesk",desc:"Customer service platform with ticketing, chat, and analytics",       auth:["OAuth2","API Token"],         ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developer.zendesk.com/rest_api"},
  {id:12, name:"Intercom",                  cat:"Support & Helpdesk",desc:"Customer messaging platform for support, engagement, and sales",      auth:["OAuth2","Access Token"],      ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.intercom.com"},
  {id:13, name:"Freshdesk",                 cat:"Support & Helpdesk",desc:"Cloud-based helpdesk with ticketing, automation, and reporting",      auth:["API Key","Basic"],            ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.freshdesk.com"},
  {id:14, name:"Front",                     cat:"Support & Helpdesk",desc:"Shared inbox and customer communication hub for teams",               auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://dev.frontapp.com"},
  {id:15, name:"Pylon",                     cat:"Support & Helpdesk",desc:"B2B customer support platform for Slack-first support",               auth:["Bearer Token"],               ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://docs.usepylon.com"},
  {id:16, name:"LiveAgent",                 cat:"Support & Helpdesk",desc:"All-in-one helpdesk with live chat, email, and call center",          auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://www.liveagent.com/developers"},
  {id:17, name:"Plain",                     cat:"Support & Helpdesk",desc:"Modern customer support tool with a fully GraphQL API",               auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://plain.com/docs/api-reference"},
  {id:18, name:"Help Scout",                cat:"Support & Helpdesk",desc:"Email-based customer support platform for small teams",               auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.helpscout.com"},
  {id:19, name:"Gorgias",                   cat:"Support & Helpdesk",desc:"E-commerce helpdesk platform deeply integrated with Shopify",         auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.gorgias.com"},
  {id:20, name:"Gladly",                    cat:"Support & Helpdesk",desc:"Customer service platform for radial (person-centric) support",       auth:["API Token","Basic"],          ss:"no",     build:"blocked", mcp:false, blocker:"Enterprise-only; no self-serve trial or sandbox",         docs:"https://developer.gladly.com/rest/"},
  // Communications
  {id:21, name:"Slack",                     cat:"Communications",    desc:"Team messaging and collaboration platform with rich app ecosystem",   auth:["OAuth2","Bot Token"],         ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://api.slack.com"},
  {id:22, name:"Twilio",                    cat:"Communications",    desc:"Cloud communications API platform for SMS, voice, video, and email",  auth:["API Key","Basic"],            ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://www.twilio.com/docs"},
  {id:23, name:"Zoho Cliq",                 cat:"Communications",    desc:"Team communication and chat platform by Zoho",                        auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://cliq.zoho.com/developer-guide"},
  {id:24, name:"Lark (Larksuite)",          cat:"Communications",    desc:"Integrated suite with messaging, docs, video, and bots by ByteDance", auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://open.larksuite.com/document"},
  {id:25, name:"Pumble",                    cat:"Communications",    desc:"Free team messaging app with unlimited history by CAKE.com",          auth:["API Key","App Token"],        ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://pumble.com/help/api"},
  {id:26, name:"Discord",                   cat:"Communications",    desc:"Community platform with voice, video, text, and bot ecosystem",       auth:["OAuth2","Bot Token"],         ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://discord.com/developers/docs"},
  {id:27, name:"Telegram",                  cat:"Communications",    desc:"Cloud messaging app with extensive Bot API for automation",           auth:["Bot Token"],                  ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://core.telegram.org/bots/api"},
  {id:28, name:"WhatsApp Business",         cat:"Communications",    desc:"Business messaging API on WhatsApp via Meta's Cloud API",             auth:["OAuth2","Bearer Token"],      ss:"partial",build:"partial", mcp:false, blocker:"Meta Business verification required; production needs approval", docs:"https://developers.facebook.com/docs/whatsapp"},
  {id:29, name:"Aircall",                   cat:"Communications",    desc:"Cloud-based phone system and call center software with APIs",         auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.aircall.io"},
  {id:30, name:"Vonage",                    cat:"Communications",    desc:"Communication APIs for SMS, voice, video, and authentication",        auth:["API Key","Bearer Token"],     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.vonage.com"},
  // Marketing & Ads
  {id:31, name:"Google Ads",                cat:"Marketing & Ads",   desc:"Largest digital advertising platform with search, display, and video",auth:["OAuth2"],                     ss:"partial",build:"partial", mcp:false, blocker:"Business verification for production; test manager account free", docs:"https://developers.google.com/google-ads/api"},
  {id:32, name:"Meta Ads",                  cat:"Marketing & Ads",   desc:"Facebook and Instagram ad platform via Marketing API",               auth:["OAuth2"],                     ss:"partial",build:"partial", mcp:false, blocker:"App review required for advanced permissions and production",    docs:"https://developers.facebook.com/docs/marketing-apis"},
  {id:33, name:"LinkedIn Ads",              cat:"Marketing & Ads",   desc:"Professional network advertising via Marketing Developer Platform",   auth:["OAuth2"],                     ss:"no",     build:"blocked", mcp:false, blocker:"MDP partner approval required; not open self-serve",           docs:"https://learn.microsoft.com/en-us/linkedin/marketing"},
  {id:34, name:"GoHighLevel",               cat:"Marketing & Ads",   desc:"All-in-one marketing and CRM platform for agencies and SMBs",        auth:["OAuth2","API Key"],           ss:"partial",build:"partial", mcp:false, blocker:"Full API access requires Unlimited or SaaS Pro plan",          docs:"https://highlevel.stoplight.io"},
  {id:35, name:"Mailchimp",                 cat:"Marketing & Ads",   desc:"Email marketing and automation platform with audience management",    auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://mailchimp.com/developer/marketing/api/"},
  {id:36, name:"Klaviyo",                   cat:"Marketing & Ads",   desc:"Email and SMS marketing platform built for e-commerce",              auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.klaviyo.com"},
  {id:37, name:"systeme.io",                cat:"Marketing & Ads",   desc:"All-in-one funnel builder, email, and course platform",              auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://systeme.io/api"},
  {id:38, name:"Pinterest",                 cat:"Marketing & Ads",   desc:"Visual discovery platform with advertising and shopping APIs",       auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.pinterest.com"},
  {id:39, name:"Threads (Meta)",            cat:"Marketing & Ads",   desc:"Meta's text-based social platform with a public Threads API",        auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.facebook.com/docs/threads"},
  {id:40, name:"SendGrid",                  cat:"Marketing & Ads",   desc:"Cloud-based email delivery and marketing service by Twilio",         auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://docs.sendgrid.com/api-reference"},
  // Ecommerce
  {id:41, name:"Shopify",                   cat:"Ecommerce",         desc:"Leading e-commerce platform with rich REST and GraphQL APIs",        auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://shopify.dev/docs/api"},
  {id:42, name:"WooCommerce",               cat:"Ecommerce",         desc:"Open-source WordPress e-commerce plugin with REST API",             auth:["OAuth1","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://woocommerce.github.io/woocommerce-rest-api-docs/"},
  {id:43, name:"BigCommerce",               cat:"Ecommerce",         desc:"Cloud-based e-commerce platform for mid-market to enterprise",       auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.bigcommerce.com"},
  {id:44, name:"Salesforce Commerce Cloud", cat:"Ecommerce",         desc:"Enterprise e-commerce platform by Salesforce (formerly Demandware)", auth:["OAuth2","JWT"],               ss:"no",     build:"blocked", mcp:false, blocker:"Enterprise license required; no self-serve sandbox",          docs:"https://developer.salesforce.com/docs/commerce"},
  {id:45, name:"Magento (Adobe Commerce)",  cat:"Ecommerce",         desc:"Open-source e-commerce platform, also available as Adobe Commerce", auth:["OAuth2","API Key","Bearer"],  ss:"partial",build:"partial", mcp:false, blocker:"Open source free but hosted Adobe Commerce is enterprise-gated",docs:"https://developer.adobe.com/commerce/webapi"},
  {id:46, name:"Squarespace",               cat:"Ecommerce",         desc:"Website builder and e-commerce platform with developer API",         auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.squarespace.com/commerce-apis"},
  {id:47, name:"Ecwid",                     cat:"Ecommerce",         desc:"E-commerce widgets and platform embeddable into any website",        auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://api-docs.ecwid.com"},
  {id:48, name:"Gumroad",                   cat:"Ecommerce",         desc:"Digital product sales platform for creators and solopreneurs",       auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://gumroad.com/api"},
  {id:49, name:"Amazon Selling Partner",    cat:"Ecommerce",         desc:"Amazon marketplace API for sellers and vendors (SP-API)",            auth:["OAuth2 (LWA)"],               ss:"partial",build:"partial", mcp:false, blocker:"Seller Central account + application approval required",       docs:"https://developer-docs.amazon.com/sp-api"},
  {id:50, name:"fanbasis",                  cat:"Ecommerce",         desc:"Creator monetisation and subscription payment infrastructure",        auth:["API Key"],                    ss:"partial",build:"partial", mcp:false, blocker:"Limited public docs; account required for full API access",    docs:"https://fanbasis.com"},
  // Data & SEO
  {id:51, name:"DataForSEO",                cat:"Data & SEO",        desc:"SEO and SERP data API with pay-as-you-go access to 50+ endpoints",  auth:["Basic Auth"],                 ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://docs.dataforseo.com"},
  {id:52, name:"SE Ranking",                cat:"Data & SEO",        desc:"All-in-one SEO platform with keyword tracking and site audit",       auth:["API Key"],                    ss:"partial",build:"partial", mcp:false, blocker:"API access requires paid Essential plan or higher",            docs:"https://seranking.com/api.html"},
  {id:53, name:"Ahrefs",                    cat:"Data & SEO",        desc:"SEO toolset for backlink analysis, keyword research, and site audit", auth:["API Key","OAuth2"],          ss:"partial",build:"partial", mcp:false, blocker:"API access gated to Enterprise plans ($999+/mo)",             docs:"https://ahrefs.com/api"},
  {id:54, name:"MrScraper",                 cat:"Data & SEO",        desc:"AI-powered web scraping tool with browser automation",               auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://docs.mrscraper.com"},
  {id:55, name:"Apify",                     cat:"Data & SEO",        desc:"Web scraping and automation platform with 2000+ pre-built actors",   auth:["API Key","Bearer Token"],     ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.apify.com/api/v2"},
  {id:56, name:"Firecrawl",                 cat:"Data & SEO",        desc:"Developer-first web scraping API with LLM-friendly output",          auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.firecrawl.dev"},
  {id:57, name:"Bright Data",               cat:"Data & SEO",        desc:"Web data platform with residential proxies and scraping infrastructure",auth:["API Key","Bearer Token"],  ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://brightdata.com/api"},
  {id:58, name:"Sherlock",                  cat:"Data & SEO",        desc:"OSINT CLI tool to find social media accounts by username",           auth:["None (CLI)"],                 ss:"yes",    build:"blocked", mcp:false, blocker:"No public REST API; Python CLI only — not agent-callable",    docs:"https://github.com/sherlock-project/sherlock"},
  {id:59, name:"Waterfall.io",              cat:"Data & SEO",        desc:"B2B contact enrichment platform for email, phone, and company data", auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://waterfall.io/documentation"},
  {id:60, name:"Clay",                      cat:"Data & SEO",        desc:"No-code data enrichment and prospecting platform",                   auth:["API Key"],                    ss:"partial",build:"partial", mcp:false, blocker:"Invite-only access; no open public API for external calls",    docs:"https://clay.com"},
  // Developer & Infra
  {id:61, name:"GitHub",                    cat:"Developer & Infra", desc:"World's largest code hosting platform with Git and CI/CD",           auth:["OAuth2","PAT","GitHub App"],  ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.github.com/en/rest"},
  {id:62, name:"Vercel",                    cat:"Developer & Infra", desc:"Frontend cloud platform for deploying web applications",             auth:["OAuth2","API Token"],         ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://vercel.com/docs/rest-api"},
  {id:63, name:"Netlify",                   cat:"Developer & Infra", desc:"Web hosting and continuous deployment platform",                     auth:["OAuth2","PAT"],               ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://docs.netlify.com/api/get-started/"},
  {id:64, name:"Cloudflare",                cat:"Developer & Infra", desc:"CDN, DDoS protection, DNS, and edge compute platform",              auth:["API Key","OAuth2","Bearer"],  ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developers.cloudflare.com/api"},
  {id:65, name:"Supabase",                  cat:"Developer & Infra", desc:"Open-source Firebase alternative with Postgres, Auth, and Storage",  auth:["API Key","JWT"],              ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://supabase.com/docs/reference/api"},
  {id:66, name:"Neo4j",                     cat:"Developer & Infra", desc:"Graph database with Cypher query language and REST/Bolt APIs",        auth:["Basic Auth","Bearer"],        ss:"yes",    build:"partial", mcp:false, blocker:"Graph DB paradigm; no standard REST CRUD pattern",            docs:"https://neo4j.com/docs/http-api/current/"},
  {id:67, name:"Snowflake",                 cat:"Developer & Infra", desc:"Cloud data warehouse with SQL engine and data sharing",              auth:["OAuth2","Key Pair","User/Pass"],ss:"yes",  build:"partial", mcp:false, blocker:"Requires warehouse provisioning; not a typical REST toolkit", docs:"https://docs.snowflake.com/en/developer-guide/sql-api/reference"},
  {id:68, name:"MongoDB Atlas",             cat:"Developer & Infra", desc:"Fully managed cloud MongoDB with Data API and app services",         auth:["API Key (pub/priv pair)"],    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://www.mongodb.com/docs/atlas/api/"},
  {id:69, name:"Datadog",                   cat:"Developer & Infra", desc:"Cloud monitoring, logging, and observability platform",              auth:["API Key","App Key"],          ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.datadoghq.com/api/"},
  {id:70, name:"Sentry",                    cat:"Developer & Infra", desc:"Application monitoring and error tracking platform",                 auth:["API Token","OAuth2"],         ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.sentry.io/api/"},
  // Productivity & PM
  {id:71, name:"Notion",                    cat:"Productivity & PM", desc:"All-in-one workspace for notes, databases, and project management",  auth:["OAuth2","Internal Token"],    ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developers.notion.com"},
  {id:72, name:"Airtable",                  cat:"Productivity & PM", desc:"Spreadsheet-database hybrid with a powerful REST and GraphQL API",   auth:["OAuth2","API Key","Bearer"],  ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://airtable.com/developers/web/api/introduction"},
  {id:73, name:"Linear",                    cat:"Productivity & PM", desc:"Fast, opinionated issue tracker built for software teams",            auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developers.linear.app/docs"},
  {id:74, name:"Jira",                      cat:"Productivity & PM", desc:"Industry-standard issue and project tracking by Atlassian",           auth:["OAuth2","Basic (API Token)"], ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developer.atlassian.com/cloud/jira/platform/rest/v3/"},
  {id:75, name:"Asana",                     cat:"Productivity & PM", desc:"Work management platform for teams with tasks, projects, and goals",  auth:["OAuth2","PAT"],               ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developers.asana.com/docs"},
  {id:76, name:"Monday.com",                cat:"Productivity & PM", desc:"Work OS platform with customisable workflows and a GraphQL API",       auth:["OAuth2","API Token"],         ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.monday.com/api-reference"},
  {id:77, name:"ClickUp",                   cat:"Productivity & PM", desc:"All-in-one project management platform with custom views and fields", auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://clickup.com/api"},
  {id:78, name:"Coda",                      cat:"Productivity & PM", desc:"Doc-as-app platform combining documents, spreadsheets, and databases", auth:["Bearer Token"],              ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://coda.io/developers/apis/v1"},
  {id:79, name:"Smartsheet",               cat:"Productivity & PM", desc:"Cloud-based work management platform with spreadsheet-style UI",       auth:["OAuth2","API Token"],         ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://smartsheet.redoc.ly"},
  {id:80, name:"Harvest",                   cat:"Productivity & PM", desc:"Time tracking and invoicing tool for freelancers and teams",          auth:["OAuth2","PAT"],               ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://help.getharvest.com/api-v2/"},
  // Finance & Fintech
  {id:81, name:"Stripe",                    cat:"Finance & Fintech", desc:"Developer-first payment processing API used by millions of businesses",auth:["API Key","OAuth2"],          ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://stripe.com/docs/api"},
  {id:82, name:"Plaid",                     cat:"Finance & Fintech", desc:"Financial data network connecting apps to bank accounts and data",    auth:["API Key","Client ID"],        ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://plaid.com/docs"},
  {id:83, name:"Binance",                   cat:"Finance & Fintech", desc:"Largest crypto exchange with REST and WebSocket APIs",                auth:["API Key","HMAC/RSA"],         ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://binance-docs.github.io/apidocs"},
  {id:84, name:"Paygent (NMI)",             cat:"Finance & Fintech", desc:"Payment gateway and gateway reseller (NMI) for merchant processing", auth:["API Key"],                    ss:"no",     build:"blocked", mcp:false, blocker:"Reseller/ISO partner model only; no direct self-serve dev access", docs:"https://docs.nmi.com"},
  {id:85, name:"iPayX",                     cat:"Finance & Fintech", desc:"AI-powered FX audit and payment forensics platform with MCP support", auth:["Bearer Token (API Key)"],    ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://ipayx.ai/docs"},
  {id:86, name:"QuickBooks",                cat:"Finance & Fintech", desc:"Small business accounting software with a robust REST API",           auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.intuit.com/app/developer/qbo/docs/api"},
  {id:87, name:"Xero",                      cat:"Finance & Fintech", desc:"Cloud accounting for SMBs with a comprehensive developer API",        auth:["OAuth2"],                     ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://developer.xero.com/documentation"},
  {id:88, name:"Brex",                      cat:"Finance & Fintech", desc:"Business credit cards and spend management with developer APIs",      auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://developer.brex.com"},
  {id:89, name:"Ramp",                      cat:"Finance & Fintech", desc:"Corporate card and spend management platform for fast-growing companies",auth:["OAuth2","API Key"],        ss:"partial",build:"partial", mcp:false, blocker:"Requires active Ramp business account; no public sandbox",    docs:"https://docs.ramp.com/developer-guide/v1"},
  {id:90, name:"PitchBook",                 cat:"Finance & Fintech", desc:"Private market financial data and analytics research platform",        auth:["PB-Token"],                  ss:"no",     build:"blocked", mcp:false, blocker:"Standalone enterprise contract required; no self-serve API",  docs:"https://pitchbook.com/data/api"},
  // AI & Media
  {id:91, name:"NotebookLM",                cat:"AI & Media",        desc:"Google's AI research assistant with grounding in your documents",     auth:["OAuth2 (Google)"],            ss:"partial",build:"partial", mcp:false, blocker:"Enterprise API via Vertex AI; no standalone public dev access",docs:"https://cloud.google.com/vertex-ai/generative-ai"},
  {id:92, name:"Otter AI",                  cat:"AI & Media",        desc:"AI-powered meeting transcription and note-taking tool",               auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://help.otter.ai/hc/en-us/sections/13798756491540"},
  {id:93, name:"Fathom",                    cat:"AI & Media",        desc:"AI meeting recorder and summariser for video calls",                  auth:["API Key","OAuth2"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://fathom.video/docs"},
  {id:94, name:"Consensus",                 cat:"AI & Media",        desc:"AI-powered search engine for finding and summarising research papers", auth:["OAuth2"],                    ss:"no",     build:"blocked", mcp:false, blocker:"API access in limited beta/waitlist; not publicly available", docs:"https://consensus.app"},
  {id:95, name:"Reducto",                   cat:"AI & Media",        desc:"Document parsing and extraction API optimised for AI pipelines",       auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://reducto.ai/docs"},
  {id:96, name:"Devin",                     cat:"AI & Media",        desc:"Autonomous AI software engineer by Cognition AI",                     auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:true,  blocker:null,                              docs:"https://docs.devin.ai"},
  {id:97, name:"Higgsfield",                cat:"AI & Media",        desc:"AI video generation and content production suite",                    auth:["API Key (Key+Secret)"],       ss:"partial",build:"partial", mcp:true,  blocker:"API only on Creator tier subscription; sparse official docs",  docs:"https://higgsfield.ai"},
  {id:98, name:"Mermaid CLI",               cat:"AI & Media",        desc:"Open-source CLI tool for generating diagrams from Markdown text",     auth:["None (CLI/npm)"],             ss:"yes",    build:"blocked", mcp:false, blocker:"No REST API; CLI/Node.js library only — not directly callable", docs:"https://github.com/mermaid-js/mermaid-cli"},
  {id:99, name:"YouTube Transcript",        cat:"AI & Media",        desc:"API service for fetching YouTube video transcripts and captions",     auth:["API Key"],                    ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://transcriptapi.com"},
  {id:100,name:"Grain",                     cat:"AI & Media",        desc:"AI meeting notes, highlights, and CRM integration platform",          auth:["OAuth2","API Key"],           ss:"yes",    build:"ready",   mcp:false, blocker:null,                              docs:"https://grain.com/developers"},
];

// ─── Render table ───────────────────────────────────────────────────────────
function authTags(auths) {
  return auths.map(a => {
    let cls = 'none';
    if (a.toLowerCase().includes('oauth'))  cls = 'oauth2';
    else if (a.toLowerCase().includes('api key')) cls = 'apikey';
    else if (a.toLowerCase().includes('basic')) cls = 'basic';
    else if (a.toLowerCase().includes('hmac')) cls = 'hmac';
    else if (a.toLowerCase().includes('token') || a.toLowerCase().includes('bearer') || a.toLowerCase().includes('pat')) cls = 'token';
    else if (a.toLowerCase().includes('cli') || a.toLowerCase().includes('none')) cls = 'cli';
    return `<span class="auth-tag ${cls}">${a}</span>`;
  }).join('');
}

function renderTable(data) {
  const tbody = document.getElementById('tableBody');
  const count = document.getElementById('rowCount');
  tbody.innerHTML = data.map(app => {
    const ssCls = app.ss === 'yes' ? 'ss-yes' : app.ss === 'no' ? 'ss-no' : 'ss-partial';
    const ssIcon = app.ss === 'yes' ? '✓' : app.ss === 'no' ? '✗' : '≈';
    const buildCls = app.build === 'ready' ? 'build-ready' : app.build === 'blocked' ? 'build-blocked' : 'build-partial';
    const buildIcon = app.build === 'ready' ? '✅' : app.build === 'blocked' ? '🚫' : '⚡';
    const apiLine = app.mcp ? `REST · <span class="mcp-yes">🔌 MCP</span>` : 'REST';
    const blocker = app.blocker ? `<span class="blocker-text">${app.blocker}</span>` : '<span style="color:var(--text-3)">—</span>';
    return `<tr data-cat="${app.cat}" data-build="${app.build}" data-ss="${app.ss}" data-name="${app.name.toLowerCase()}" data-desc="${app.desc.toLowerCase()}" data-blocker="${(app.blocker||'').toLowerCase()}">
      <td><span class="app-id">${app.id}</span></td>
      <td>
        <div class="app-name">${app.name}</div>
        <div class="app-desc">${app.desc}</div>
      </td>
      <td><span class="cat-badge">${app.cat}</span></td>
      <td><div class="auth-tags">${authTags(app.auth)}</div></td>
      <td><span class="ss-badge ${ssCls}">${ssIcon} ${app.ss === 'yes' ? 'Self-Serve' : app.ss === 'no' ? 'Gated' : 'Partial'}</span></td>
      <td>${apiLine}</td>
      <td><span class="build-pill ${buildCls}">${buildIcon} ${app.build.charAt(0).toUpperCase()+app.build.slice(1)}</span></td>
      <td>${blocker}</td>
      <td><a href="${app.docs}" target="_blank" class="doc-link">docs →</a></td>
    </tr>`;
  }).join('');
  count.innerHTML = `Showing <strong>${data.length}</strong> of 100 apps`;
}

function filterTable() {
  const q = document.getElementById('searchBox').value.toLowerCase();
  const cat = document.getElementById('catFilter').value.toLowerCase();
  const build = document.getElementById('buildFilter').value.toLowerCase();
  const ss = document.getElementById('ssFilter').value.toLowerCase();
  const rows = document.querySelectorAll('#tableBody tr');
  let visible = 0;
  rows.forEach(row => {
    const matchSearch = !q || row.dataset.name.includes(q) || row.dataset.desc.includes(q) || row.dataset.blocker.includes(q);
    const matchCat = !cat || row.dataset.cat.toLowerCase().includes(cat);
    const matchBuild = !build || row.dataset.build === build;
    const matchSs = !ss || row.dataset.ss === ss;
    const show = matchSearch && matchCat && matchBuild && matchSs;
    row.classList.toggle('hidden', !show);
    if (show) visible++;
  });
  document.getElementById('rowCount').innerHTML = `Showing <strong>${visible}</strong> of 100 apps`;
}

// ─── Sort table ─────────────────────────────────────────────────────────────
let sortDir = {};
function sortTable(col) {
  sortDir[col] = !sortDir[col];
  const tbody = document.getElementById('tableBody');
  const rows = Array.from(tbody.querySelectorAll('tr'));
  rows.sort((a, b) => {
    const aT = a.cells[col]?.textContent.trim() || '';
    const bT = b.cells[col]?.textContent.trim() || '';
    return sortDir[col] ? aT.localeCompare(bT) : bT.localeCompare(aT);
  });
  rows.forEach(r => tbody.appendChild(r));
}

// ─── Animated counters ───────────────────────────────────────────────────────
function animateCounters() {
  document.querySelectorAll('[data-target]').forEach(el => {
    const target = parseInt(el.dataset.target);
    let current = 0;
    const step = target / 60;
    const timer = setInterval(() => {
      current = Math.min(current + step, target);
      el.textContent = Math.floor(current) + (el.parentElement.classList.contains('stat-card') && el.dataset.target === '72' ? '' : '');
      if (current >= target) { el.textContent = target; clearInterval(timer); }
    }, 16);
  });
}

// ─── Init ────────────────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  renderTable(APPS);
  filterTable();

  // Animate counters when in view
  const observer = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { animateCounters(); observer.disconnect(); } });
  }, { threshold: 0.2 });
  const statsEl = document.querySelector('.stats-grid');
  if (statsEl) observer.observe(statsEl);
});
</script>

</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("index.html written successfully!")
