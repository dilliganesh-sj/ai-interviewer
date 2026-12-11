"""Premium landing page for the existing Streamlit interview application."""

import streamlit as st


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AI Interviewer</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Plus+Jakarta+Sans:wght@500;600&display=swap');
    [data-testid="stAppViewContainer"] > .main { padding:0; }
    [data-testid="stMainBlockContainer"], .block-container {
      max-width:none !important;
      padding:0 !important;
      padding-top:0 !important;
      padding-bottom:0 !important;
    }
    [data-testid="stHeader"] { height:0 !important; min-height:0 !important; display:none; }
    [data-testid="stToolbar"], [data-testid="stFooter"] { display:none; }
    :root {
      --bg:#F6FBF8; --panel:#E7F5EE; --border:#CFE3D8; --ink:#0F172A; --muted:#475569;
      --on-primary:#FFFFFF; --primary:#047857; --primary-hover:#065F46; --primary-soft:#D9F0E4;
      --accent:#F59E0B; --accent-soft:#FEF3C7; --accent-text:#B45309;
      --radius:14px; --radius-sm:10px;
      --shadow:0 1px 2px rgba(15,23,42,0.04),0 8px 24px rgba(15,23,42,0.06);
      --ring:0 0 0 3px rgba(4,120,87,0.28); --ease:220ms ease;
      --font-heading:'Plus Jakarta Sans',system-ui,sans-serif;
      --font-body:'Inter',system-ui,sans-serif;
    }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; font-family:var(--font-body); color:var(--ink); background:var(--bg); -webkit-font-smoothing:antialiased; }
    a { color:inherit; text-decoration:none; }
    button { font:inherit; }
    .container { width:min(1180px,calc(100% - 48px)); margin-inline:auto; }
    .nav { height:76px; border-bottom:1px solid var(--border); background:var(--bg); position:sticky; top:0; z-index:50; backdrop-filter:blur(14px); }
    .nav-inner { height:100%; display:grid; grid-template-columns:1fr auto 1fr; align-items:center; }
    .brand { display:inline-flex; align-items:center; gap:10px; font-family:var(--font-heading); font-size:18px; font-weight:600; letter-spacing:-.4px; }
    .logo-mark { width:36px; height:36px; border-radius:10px; background:var(--primary) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7.9 20A9 9 0 1 0 4 16.1L2 22Z'/%3E%3C/svg%3E") center / 20px 20px no-repeat; flex:none; }
    .nav-links { display:flex; align-items:center; gap:32px; font-size:14px; font-weight:500; color:var(--muted); }
    .nav-links a { transition:color var(--ease); }
    .nav-links a:hover { color:var(--primary); }
    .nav-action { justify-self:end; display:flex; align-items:center; gap:9px; }
    .btn { min-height:48px; border-radius:var(--radius-sm); display:inline-flex; align-items:center; justify-content:center; gap:9px; padding:0 20px; border:1px solid transparent; font-weight:600; font-size:14px; cursor:pointer; transition:transform var(--ease),box-shadow var(--ease),background var(--ease),border-color var(--ease); }
    .btn:hover { transform:translateY(-2px); }
    .btn-primary { color:var(--on-primary); background:var(--primary); box-shadow:var(--shadow); }
    .btn-primary:hover { background:var(--primary-hover); }
    .btn-secondary { background:var(--on-primary); border-color:var(--border); color:var(--ink); }
    .btn-secondary:hover { border-color:var(--primary); box-shadow:var(--shadow); }
    .menu-button { display:none; width:44px; height:44px; border:1px solid var(--border); border-radius:var(--radius-sm); background:var(--on-primary); align-items:center; justify-content:center; cursor:pointer; }
    .hero { overflow:hidden; background:var(--bg); }
    .hero-inner { min-height:590px; display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:54px; align-items:center; padding-top:24px; padding-bottom:52px; }
    .badge { display:inline-flex; align-items:center; gap:9px; height:34px; padding:0 12px; border:1px solid var(--border); border-radius:999px; background:var(--primary-soft); color:var(--primary-hover); font-size:11px; font-weight:600; letter-spacing:.08em; }
    .badge-dot { width:7px; height:7px; border-radius:50%; background:var(--accent); }
    h1,h2,h3 { font-family:var(--font-heading); font-weight:600; }
    h1 { margin:22px 0 22px; max-width:620px; font-size:58px; line-height:1.02; letter-spacing:-3.2px; }
    .hero-headline { max-width:20ch; font-family:var(--font-heading); font-weight:600; font-size:clamp(2.25rem,4.2vw,3.5rem); line-height:1.12; letter-spacing:-0.01em; word-spacing:0.08em; text-wrap:balance; }
    .hero-headline span { color:var(--primary); white-space:nowrap; }
    .hero-copy { max-width:590px; margin:0; color:var(--muted); font-size:18px; line-height:1.75; }
    .hero-actions { display:flex; gap:12px; margin-top:30px; }
    .support { margin:16px 0 0; color:var(--muted); font-size:12px; line-height:1.6; }
    .mock-shell { position:relative; }
    .mock-shell::before { content:""; position:absolute; width:420px; height:420px; border-radius:50%; background:var(--primary-soft); right:-60px; bottom:-80px; z-index:-1; }
    .browser { border:1px solid var(--border); border-radius:var(--radius); background:var(--on-primary); box-shadow:var(--shadow); overflow:hidden; }
    .browser-bar { height:54px; border-bottom:1px solid var(--border); display:flex; align-items:center; justify-content:space-between; padding:0 16px; background:var(--panel); }
    .browser-title { display:flex; align-items:center; gap:9px; font-family:var(--font-heading); font-size:12px; font-weight:600; }
    .window-dots { display:flex; gap:5px; }
    .window-dots i { width:7px; height:7px; border-radius:50%; background:var(--border); }
    .preview-label { color:var(--accent-text); font-size:11px; font-weight:600; background:var(--accent-soft); border:1px solid var(--accent); border-radius:999px; padding:7px 9px; }
    .session { display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px; background:var(--bg); }
    .video-panel { height:230px; border-radius:var(--radius-sm); border:1px solid var(--border); background:var(--panel); position:relative; overflow:hidden; }
    .video-panel.ai { background:var(--primary-soft); }
    .video-panel.ai::before,.candidate-view::before { content:"✦"; position:absolute; top:22px; right:22px; color:var(--accent); font-size:22px; }
    .video-panel.ai::after { content:""; position:absolute; width:172px; height:100px; border-radius:90px 90px 0 0; left:50%; bottom:-38px; transform:translateX(-50%); background:var(--primary); }
    .character { position:absolute; left:50%; bottom:0; transform:translateX(-50%); z-index:2; }
    .character.bot { width:128px; height:168px; }
    .bot-antenna { position:absolute; left:50%; top:0; width:4px; height:24px; transform:translateX(-50%); background:var(--primary); border-radius:4px; }
    .bot-antenna::before { content:""; position:absolute; width:12px; height:12px; left:50%; top:-7px; transform:translateX(-50%); border-radius:50%; background:var(--accent); border:3px solid var(--on-primary); }
    .character-head { position:absolute; left:50%; top:22px; transform:translateX(-50%); }
    .bot .character-head { width:82px; height:68px; border:3px solid var(--primary); border-radius:22px; background:var(--on-primary); box-shadow:0 6px 12px rgba(15,23,42,.08); }
    .bot .character-head i { position:absolute; top:23px; width:9px; height:9px; border-radius:50%; background:var(--primary); }
    .bot .character-head i:first-child { left:20px; }
    .bot .character-head i:nth-child(2) { right:20px; }
    .bot .character-head b { position:absolute; bottom:13px; left:50%; width:24px; height:7px; transform:translateX(-50%); border-radius:0 0 10px 10px; background:var(--accent); }
    .bot .character-body { position:absolute; left:50%; bottom:-8px; width:102px; height:76px; transform:translateX(-50%); border-radius:34px 34px 14px 14px; background:var(--primary); border:5px solid var(--on-primary); }
    .bot .character-body::before,.bot .character-body::after { content:""; position:absolute; top:19px; width:12px; height:28px; border-radius:10px; background:var(--primary-hover); }
    .bot .character-body::before { left:19px; } .bot .character-body::after { right:19px; }
    .video-label { position:absolute; left:10px; bottom:9px; z-index:3; color:var(--ink); font-size:9px; font-weight:600; background:var(--on-primary); border:1px solid var(--border); border-radius:5px; padding:5px 7px; }
    .candidate-view { background:var(--panel); }
    .candidate-view::after { content:""; position:absolute; width:168px; height:94px; border-radius:90px 90px 0 0; left:50%; bottom:-35px; transform:translateX(-50%); background:var(--border); }
    .character.person { width:138px; height:166px; }
    .person .character-head { width:68px; height:76px; top:22px; border-radius:48% 48% 44% 44%; background:var(--accent-soft); border:3px solid var(--on-primary); box-shadow:0 3px 8px rgba(15,23,42,.1); }
    .person .character-head::before { content:""; position:absolute; left:-3px; right:-3px; top:-5px; height:31px; border-radius:42px 42px 15px 15px; background:var(--ink); }
    .person .character-head::after { content:""; position:absolute; left:17px; bottom:22px; width:7px; height:7px; border-radius:50%; background:var(--ink); box-shadow:24px 0 var(--ink); }
    .person .character-body { position:absolute; left:50%; bottom:-7px; width:114px; height:74px; transform:translateX(-50%); border-radius:42px 42px 12px 12px; background:var(--primary); border:5px solid var(--on-primary); }
    .person .character-body::before { content:""; position:absolute; left:50%; top:10px; width:30px; height:16px; transform:translateX(-50%); border-radius:0 0 16px 16px; background:var(--primary-soft); }
    .question-card { margin:0 12px 12px; border:1px solid var(--border); border-radius:var(--radius-sm); padding:13px 14px; background:var(--on-primary); }
    .question-card small { color:var(--primary); font-weight:600; }
    .question-card p { margin:7px 0 0; font-size:11px; line-height:1.55; font-weight:500; }
    .mode-row { display:flex; align-items:center; justify-content:space-between; padding:0 12px 12px; }
    .mode-toggle { display:flex; background:var(--panel); border-radius:7px; padding:3px; font-size:9px; font-weight:600; }
    .mode-toggle span { padding:6px 9px; border-radius:5px; }
    .mode-toggle .active { background:var(--on-primary); color:var(--primary); box-shadow:var(--shadow); }
    .live { display:flex; align-items:center; gap:6px; color:var(--muted); font-size:9px; font-weight:600; }
    .live i { width:7px; height:7px; border-radius:50%; background:var(--accent); }
    .score-float { position:absolute; right:-28px; bottom:-30px; width:174px; border:1px solid var(--border); border-radius:var(--radius-sm); background:var(--on-primary); padding:12px; box-shadow:var(--shadow); }
    .score-float small { color:var(--muted); font-size:9px; font-weight:600; }
    .score-float strong { display:block; margin-top:4px; font-size:20px; }
    .value-strip { border-top:1px solid var(--border); border-bottom:1px solid var(--border); background:var(--on-primary); }
    .values { min-height:88px; display:grid; grid-template-columns:repeat(4,1fr); align-items:center; }
    .value { display:flex; align-items:center; justify-content:center; gap:10px; min-height:38px; border-right:1px solid var(--border); font-size:13px; font-weight:600; }
    .value:last-child { border-right:0; }
    .value-icon { display:grid; width:34px; height:34px; place-items:center; border-radius:var(--radius-sm); background:var(--primary-soft); flex:none; font-size:19px; line-height:1; }
    section { scroll-margin-top:76px; }
    .section { padding:112px 0; }
    .section-alt { background:var(--panel); }
    .section-head { max-width:720px; margin:0 auto 50px; text-align:center; }
    .section-head h2 { margin:0 0 14px; font-size:44px; line-height:1.12; letter-spacing:-2.2px; font-weight:600; }
    .section-head p { margin:0; color:var(--muted); font-size:17px; line-height:1.7; }
    .problem-grid,.feature-grid,.process { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
    .card { border:1px solid var(--border); border-radius:var(--radius); background:var(--panel); padding:28px; transition:transform var(--ease),box-shadow var(--ease),border-color var(--ease); }
    .card:hover { transform:translateY(-5px); box-shadow:var(--shadow); border-color:var(--primary); }
    .feature-grid .card { position:relative; overflow:hidden; }
    .feature-grid .card::after { content:"✦"; position:absolute; top:18px; right:20px; color:var(--accent); font-size:18px; }
    .icon-box { width:44px; height:44px; border-radius:var(--radius-sm); background:var(--accent-soft); color:var(--accent-text); display:grid; place-items:center; margin-bottom:22px; font-size:21px; }
    .icon-box svg { width:21px; height:21px; }
    .card h3 { margin:0 0 10px; font-size:18px; letter-spacing:-.4px; font-weight:600; }
    .card p { margin:0; color:var(--muted); line-height:1.7; font-size:14px; }
    .step-copy { text-align:center; min-height:145px; }
    .step-copy small { color:var(--primary); font-size:11px; font-weight:600; letter-spacing:.08em; }
    .step-copy h3 { margin:8px 0 10px; font-size:20px; font-weight:600; }
    .step-copy p { margin:0; color:var(--muted); font-size:14px; line-height:1.68; }
    .step-visual { height:238px; border:1px solid var(--border); border-radius:var(--radius); background:var(--on-primary); padding:18px; box-shadow:var(--shadow); }
    .score-section { background:var(--bg); }
    .score-layout { display:grid; grid-template-columns:.82fr 1.18fr; gap:80px; align-items:center; }
    .score-copy h2 { margin:0 0 18px; font-size:44px; line-height:1.12; letter-spacing:-2.1px; font-weight:600; }
    .score-copy > p { color:var(--muted); line-height:1.75; font-size:16px; }
    .check-list { list-style:none; padding:0; margin:24px 0 30px; }
    .check-list li { display:flex; align-items:center; gap:10px; margin:12px 0; font-size:14px; font-weight:500; }
    .check { width:20px; height:20px; border-radius:50%; background:var(--primary-soft); color:var(--primary); display:grid; place-items:center; font-size:11px; }
    .dashboard-card { border:1px solid var(--border); border-radius:var(--radius); background:var(--on-primary); padding:18px; box-shadow:var(--shadow); }
    .demo-label { display:inline-flex; margin-bottom:10px; padding:5px 8px; border-radius:5px; background:var(--accent-soft); color:var(--accent-text); font-size:9px; font-weight:600; }
    .dashboard-head { display:flex; align-items:flex-end; justify-content:space-between; border-bottom:1px solid var(--border); padding:4px 0 14px; }
    .overall-ring { width:58px; height:58px; border-radius:50%; background:var(--primary); display:grid; place-items:center; color:var(--on-primary); font-weight:600; }
    .metrics { display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin:12px 0; }
    .metric { border:1px solid var(--border); border-radius:var(--radius-sm); padding:10px; }
    .metric span { display:block; color:var(--muted); font-size:8px; }
    .metric strong { display:block; margin-top:4px; font-size:12px; }
    .answer-feedback,.skills,.recommendation { border:1px solid var(--border); border-radius:var(--radius-sm); padding:12px; background:var(--on-primary); }
    .answer-feedback h4,.recommendation h4,.skills h4 { margin:0 0 7px; font-size:10px; }
    .answer-feedback p,.recommendation p { margin:0; color:var(--muted); font-size:9px; line-height:1.55; }
    .lower-grid { display:grid; grid-template-columns:.72fr 1.28fr; gap:10px; margin-top:10px; }
    .recommendation { background:var(--primary-soft); }
    .comparison-grid { display:grid; grid-template-columns:1fr 1fr; gap:18px; max-width:900px; margin:0 auto; }
    .comparison { border:1px solid var(--border); border-radius:var(--radius); padding:28px; background:var(--on-primary); }
    .comparison.traditional { background:var(--bg); }
    .comparison.ai { border-color:var(--primary); box-shadow:var(--shadow); }
    .comparison h3 { margin:0 0 18px; font-size:17px; font-weight:600; }
    .comparison ul { list-style:none; margin:0; padding:0; }
    .comparison li { display:flex; align-items:flex-start; gap:10px; padding:10px 0; border-bottom:1px solid var(--border); color:var(--muted); font-size:13px; }
    .comparison li:last-child { border-bottom:0; }
    .comparison li::before { content:""; width:7px; height:7px; border-radius:50%; background:var(--accent); margin-top:6px; flex:none; }
    .final-cta { padding:84px 0 100px; background:var(--on-primary); }
    .cta-box { position:relative; overflow:hidden; border-radius:var(--radius); background:var(--primary); min-height:330px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; color:var(--on-primary); padding:48px 24px; }
    .cta-box h2 { margin:0 0 14px; max-width:780px; font-size:46px; line-height:1.1; letter-spacing:-2px; font-weight:600; }
    .cta-box p { margin:0 0 24px; max-width:650px; color:var(--on-primary); line-height:1.7; }
    .cta-box .btn-primary { background:var(--on-primary); color:var(--primary); }
    .cta-support { margin:14px 0 0; color:var(--on-primary); font-size:12px; }
    footer { border-top:1px solid var(--border); background:var(--panel); }
    .footer-main { min-height:150px; display:flex; align-items:center; justify-content:space-between; }
    .footer-brand p { margin:8px 0 0; color:var(--muted); font-size:12px; }
    .footer-links { display:flex; gap:28px; color:var(--muted); font-size:13px; font-weight:600; }
    .built-by { border-top:1px solid var(--border); min-height:72px; width:100%; display:flex; align-items:center; justify-content:center; gap:24px; color:var(--muted); font-size:12px; text-align:center; }
    .built-by strong { color:var(--ink); }
    .footer-bottom { height:62px; width:100%; border-top:1px solid var(--border); display:flex; align-items:center; justify-content:center; color:var(--muted); font-size:11px; text-align:center; }
    .reveal { opacity:0; transform:translateY(14px); transition:opacity var(--ease),transform var(--ease); }
    .reveal.visible { opacity:1; transform:none; }
    @media (prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } .reveal { opacity:1; transform:none; transition:none; } .btn,.card { transition:none; } }
    @media (max-width:980px) {
      .container { width:min(100% - 36px,900px); }
      .nav-inner { grid-template-columns:1fr auto; }
      .nav-links { display:none; position:absolute; left:18px; right:18px; top:68px; background:var(--on-primary); border:1px solid var(--border); border-radius:var(--radius); padding:16px; box-shadow:var(--shadow); flex-direction:column; align-items:stretch; }
      .nav-links.open { display:flex; }
      .nav-action { display:none; } .menu-button { display:flex; }
      .hero-inner { grid-template-columns:1fr; } h1 { font-size:54px; }
      .mock-shell { max-width:680px; width:100%; margin:10px auto 0; }
      .values { grid-template-columns:repeat(2,1fr); padding:12px 0; }
      .problem-grid,.feature-grid { grid-template-columns:repeat(2,1fr); }
      .score-layout { grid-template-columns:1fr; gap:44px; }
    }
    @media (max-width:700px) {
      .container { width:calc(100% - 32px); } .nav { height:68px; }
      .brand { font-size:16px; }
      .hero-inner { min-height:auto; gap:38px; padding-top:20px; padding-bottom:52px; }
      .hero-headline { font-size:clamp(2.25rem,9vw,2.6rem); }
      .hero-copy { font-size:16px; } .hero-actions { flex-direction:column; }
      .hero-actions .btn { width:100%; } .mock-shell { width:calc(100% - 12px); }
      .values { grid-template-columns:1fr 1fr; } .value { justify-content:flex-start; padding-left:20px; }
      .problem-grid,.feature-grid { grid-template-columns:1fr; }
      .section { padding:72px 0; } .section-head h2,.score-copy h2 { font-size:34px; }
      .process { grid-template-columns:1fr; } .score-layout,.comparison-grid { grid-template-columns:1fr; }
      .dashboard-card { overflow:hidden; } .footer-main { min-height:180px; flex-direction:column; justify-content:center; gap:24px; }
      .footer-links { flex-wrap:wrap; justify-content:center; } .built-by { flex-direction:column; gap:6px; padding:16px 0; }
    }
    @media (max-width:400px) {
      .hero-headline { font-size:2rem; }
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="container nav-inner">
      <a class="brand" href="#home" aria-label="AI Interviewer home"><div class="logo-mark" aria-hidden="true"></div>AI Interviewer</a>
      <nav class="nav-links" id="navLinks" aria-label="Main navigation">
        <a href="#home">Home</a><a href="#how">How It Works</a><a href="#features">Features</a><a href="#why">Why AI Interviewer</a>
      </nav>
      <div class="nav-action">
        <button class="btn btn-secondary login-link">Log in</button>
        <button class="btn btn-secondary demo-link">Try Demo</button>
      </div>
      <button class="menu-button" id="menuButton" aria-label="Open navigation" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
      </button>
    </div>
  </header>
  <main>
    <section class="hero" id="home">
      <div class="container hero-inner">
        <div class="hero-content reveal">
          <div class="badge"><span class="badge-dot"></span> AI-POWERED MOCK INTERVIEWS</div>
          <h1 class="hero-headline">Your Next Opportunity Starts With <span>One Interview.</span></h1>
          <p class="hero-copy">Prepare with mock interviews based on your resume and target role. Choose video or text, answer when you are ready, and receive a scorecard after you submit.</p>
          <div class="hero-actions">
            <button class="btn btn-primary interview-link">Start when you're ready <span>→</span></button>
            <button class="btn btn-secondary how-link">See how it works</button>
          </div>
          <p class="support">Video mode has an optional up-to-3-minute session; text mode is at your own pace. Feedback is generated after submission.</p>
        </div>
        <div class="mock-shell reveal" aria-label="AI Interviewer product preview">
          <div class="browser">
            <div class="browser-bar">
              <div class="browser-title"><span class="window-dots"><i></i><i></i><i></i></span> AI Interview Session</div>
              <div class="preview-label">Preview · Take your time</div>
            </div>
            <div class="session">
                <div class="video-panel ai"><div class="character bot" aria-hidden="true"><div class="bot-antenna"></div><div class="character-head"><i></i><i></i><b></b></div><div class="character-body"></div></div><span class="video-label">AI Interviewer</span></div>
                <div class="video-panel candidate-view"><div class="character person" aria-hidden="true"><div class="character-head"></div><div class="character-body"></div></div><span class="video-label">Candidate</span></div>
            </div>
            <div class="question-card"><small>QUESTION 2 OF 3</small><p>Tell me about a challenging project you've worked on.</p></div>
            <div class="mode-row">
              <div class="live"><i></i> Ready to begin</div>
              <div class="mode-toggle"><span class="active">Video</span><span>Text</span></div>
            </div>
          </div>
          <div class="score-float"><small>Overall Score</small><strong>85/100</strong></div>
        </div>
      </div>
    </section>
    <div class="value-strip">
      <div class="container values">
        <div class="value"><span class="value-icon" aria-hidden="true">📄</span>Resume-Based Questions</div>
        <div class="value"><span class="value-icon" aria-hidden="true">🎥</span>Video &amp; Text Interviews</div>
        <div class="value"><span class="value-icon" aria-hidden="true">✅</span>Feedback After Submission</div>
        <div class="value"><span class="value-icon" aria-hidden="true">💡</span>One Project Recommendation</div>
      </div>
    </div>
    <section class="section" id="why">
      <div class="container">
        <div class="section-head reveal">
          <h2>Interview practice shouldn't feel like guesswork.</h2>
          <p>Knowing your skills isn't the same as knowing how to communicate them. Practice relevant questions and see what to improve.</p>
        </div>
        <div class="problem-grid">
          <article class="card reveal"><div class="icon-box" aria-hidden="true">🎙️</div><h3>Lack of Real Practice</h3><p>Reading questions isn't the same as answering them in a mock interview.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">🔎</div><h3>Unclear Skill Gaps</h3><p>Compare your resume and role to identify skills that need attention.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">💡</div><h3>No Clear Next Step</h3><p>Get a resume fit score, answer feedback, and one project idea.</p></article>
        </div>
      </div>
    </section>
    <section class="section section-alt" id="how">
      <div class="container">
        <div class="section-head reveal"><h2>Three steps, at your pace.</h2><p>Use one resume and one target role to prepare, answer, and review.</p></div>
        <div class="process">
          <article class="step reveal"><div class="step-visual"><div class="step-copy"><small>01 · UPLOAD</small><h3>Start With Your Resume</h3><p>Enter your name and target role, then upload a PDF resume.</p></div></div></article>
          <article class="step reveal"><div class="step-visual"><div class="step-copy"><small>02 · PRACTICE</small><h3>Choose Your Mode</h3><p>Video asks two fixed questions and can run up to 3 minutes. Text offers the three generated questions at your own pace.</p></div></div></article>
          <article class="step reveal"><div class="step-visual"><div class="step-copy"><small>03 · REVIEW</small><h3>Read Your Scorecard</h3><p>After submission, see three answer scores, missing skills, resume fit, and one recommended project.</p></div></div></article>
        </div>
      </div>
    </section>
    <section class="section" id="features">
      <div class="container">
        <div class="section-head reveal"><h2>A focused way to practice with confidence.</h2><p>A resume-based preparation experience, not a generic interview script.</p></div>
        <div class="feature-grid">
          <article class="card reveal"><div class="icon-box" aria-hidden="true">📄</div><h3>Resume-Based Personalization</h3><p>Three interview questions are generated from your resume and target role.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">🎥</div><h3>Video &amp; Text Modes</h3><p>Use an up-to-3-minute video session or answer text questions at your own pace.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">💬</div><h3>Feedback After Submission</h3><p>Text answers are scored immediately after submission. Video answers are scored after the transcript is collected.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">✅</div><h3>Answer-by-Answer Review</h3><p>The scorecard includes an answer summary and missing points for each generated question.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">🔍</div><h3>Missing Skills</h3><p>See skills identified from the gap between your resume and target role.</p></article>
          <article class="card reveal"><div class="icon-box" aria-hidden="true">✨</div><h3>One Project Recommendation</h3><p>The scorecard outputs one realistic project idea in its project_idea field.</p></article>
        </div>
      </div>
    </section>
    <section class="section score-section">
      <div class="container score-layout">
        <div class="score-copy reveal">
          <h2>Finish an interview. Understand your performance.</h2>
          <p>After submission, the AI-generated scorecard summarizes the answers and resume.</p>
          <ul class="check-list">
            <li><span class="check">✓</span> See feedback for every submitted answer</li>
            <li><span class="check">✓</span> Identify skills missing from your resume</li>
            <li><span class="check">✓</span> Review one recommended project</li>
          </ul>
          <button class="btn btn-secondary interview-link">Start when you're ready <span>→</span></button>
        </div>
        <div class="dashboard-card reveal">
          <span class="demo-label">SAMPLE SCORECARD · DEMO DATA</span>
          <div class="dashboard-head"><h3>Interview Performance</h3><div class="overall"><div class="overall-ring">85</div></div></div>
          <div class="metrics"><div class="metric"><span>Overall score</span><strong>85/100</strong></div><div class="metric"><span>Resume fit</span><strong>82%</strong></div><div class="metric"><span>Answers reviewed</span><strong>3</strong></div></div>
          <div class="answer-feedback"><h4>Answer Feedback</h4><p>Summary of what was clear and the points missing from the answer.</p></div>
          <div class="lower-grid"><div class="skills"><h4>Skills to Improve</h4><p>3–5 skills identified by the scorecard.</p></div><div class="recommendation"><h4>Recommended Next Project</h4><p>One realistic project idea for a student to build in 2–4 weeks.</p></div></div>
        </div>
      </div>
    </section>
    <section class="section section-alt" id="comparison">
      <div class="container">
        <div class="section-head reveal"><h2>A more focused way to prepare.</h2></div>
        <div class="comparison-grid">
          <article class="comparison traditional reveal"><h3>Traditional Preparation</h3><ul><li>Generic questions.</li><li>Limited role-specific practice.</li><li>Skill gaps can be unclear.</li><li>Feedback may be unavailable.</li></ul></article>
          <article class="comparison ai reveal"><h3>AI Interviewer</h3><ul><li>Resume and role-based questions.</li><li>Video or text practice.</li><li>Answer feedback after submission.</li><li>One project recommendation.</li></ul></article>
        </div>
      </div>
    </section>
    <section class="final-cta">
      <div class="container">
        <div class="cta-box reveal">
          <h2>Your Next Interview Could Be Your Best One Yet.</h2>
          <p>Choose the interview mode that works for you and review the scorecard after submission.</p>
          <button class="btn btn-secondary interview-link">Start when you're ready <span>→</span></button>
          <div class="cta-support">Upload a resume, choose a role, and choose video or text mode.</div>
        </div>
      </div>
    </section>
  </main>
  <footer>
    <div class="container footer-main">
      <div class="footer-brand"><a class="brand" href="#home"><div class="logo-mark" aria-hidden="true"></div>AI Interviewer</a><p>Practice. Review. Improve.</p></div>
      <nav class="footer-links" aria-label="Footer navigation"><a href="#home">Home</a><a href="#how">How It Works</a><a href="#features">Features</a><button class="login-link" style="border:0;background:none;padding:0;color:inherit;font:inherit;font-weight:600;cursor:pointer">Log in</button></nav>
    </div>
    <div class="container footer-bottom">© 2026 AI Interviewer. All rights reserved.</div>
  </footer>
  <script>
    const menuButton = document.getElementById('menuButton');
    const navLinks = document.getElementById('navLinks');
    menuButton.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', () => navLinks.classList.remove('open')));
    function navigateTo(view, demo) {
      const url = new URL(window.top.location.href);
      url.searchParams.set('view', view);
      if (demo) url.searchParams.set('demo','1'); else url.searchParams.delete('demo');
      window.open(url.toString(), '_blank', 'noopener,noreferrer');
    }
    document.querySelectorAll('.interview-link').forEach(button => button.addEventListener('click', () => navigateTo('signup', false)));
    document.querySelectorAll('.login-link').forEach(button => button.addEventListener('click', () => navigateTo('login', false)));
    document.querySelectorAll('.demo-link').forEach(button => button.addEventListener('click', () => navigateTo('interview', true)));
    document.querySelectorAll('.how-link').forEach(button => button.addEventListener('click', () => {
      document.getElementById('how').scrollIntoView({ behavior:'smooth' });
    }));
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.isIntersecting) { entry.target.classList.add('visible'); observer.unobserve(entry.target); } });
    }, { threshold:0.12 });
    document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
  </script>
</body>
</html>
"""


def render_landing():
    """Render the landing page without a fixed-height iframe."""
    st.html(LANDING_HTML, unsafe_allow_javascript=True)
