"""
trustos/api/pwa.py
==================
Installable Standalone PWA (Progressive Web App) Mobile Guardian
----------------------------------------------------------------
Features the Obsidian & Amber Luminous Orb UI with 3 interactive modes:
  1. Home Command Screen (Quick-action cards, Model selector, Input bar)
  2. 24/7 Active Glowing Orb Screen (Live Voice/Text Guardian & Cognitive Cool-Down)
  3. Dual-Agent Chat & Live Security Trace Screen (Q-LLM / P-LLM / IFC Lattice)
Plus a 24/7 Floating Corner Orb widget that stays docked on screen.
"""

APP_ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <defs>
    <radialGradient id="orb" cx="35%" cy="30%" r="65%">
      <stop offset="0%" stop-color="#FFF7ED"/>
      <stop offset="30%" stop-color="#FB923C"/>
      <stop offset="70%" stop-color="#EA580C"/>
      <stop offset="100%" stop-color="#431407"/>
    </radialGradient>
  </defs>
  <rect width="512" height="512" rx="115" fill="#050505"/>
  <circle cx="256" cy="256" r="155" fill="url(#orb)"/>
</svg>"""

MANIFEST_JSON = {
    "name": "TrustOS Guardian",
    "short_name": "TrustOS",
    "description": "24/7 On-Device AI Guardian for Psychological Scam Mitigation & UPI Protection",
    "start_url": "/mobile",
    "scope": "/",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#050505",
    "theme_color": "#EA580C",
    "icons": [
        {
            "src": "/icon.svg",
            "sizes": "any",
            "type": "image/svg+xml",
            "purpose": "any maskable"
        }
    ],
    "share_target": {
        "action": "/mobile",
        "method": "GET",
        "params": {
            "title": "title",
            "text": "text",
            "url": "url"
        }
    }
}

SERVICE_WORKER_JS = """
const CACHE_NAME = 'trustos-guardian-v2';
const ASSETS = ['/mobile', '/manifest.json', '/icon.svg'];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(self.clients.claim());
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  event.respondWith(fetch(event.request).catch(() => caches.match(event.request)));
});
"""

MOBILE_PWA_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <meta name="theme-color" content="#050505">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <link rel="manifest" href="/manifest.json">
  <link rel="icon" type="image/svg+xml" href="/icon.svg">
  <title>TrustOS Guardian</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-black: #0E1F32;
      --glow-orange: #A9501C;
      --glow-amber: #D4AF83;
      --glow-deep: #183451;
      --glass-card: rgba(24, 52, 81, 0.72);
      --glass-border: rgba(212, 175, 131, 0.28);
      --text-primary: #F3ECDE;
      --text-secondary: #D4AF83;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; }

    body {
      background: #0E1F32;
      color: var(--text-primary);
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      overflow-x: hidden;
    }

    .app-shell {
      width: 100%;
      max-width: 430px;
      height: 100vh;
      max-height: 900px;
      background:
        radial-gradient(circle at 50% -5%, rgba(169, 80, 28, 0.85) 0%, rgba(24, 52, 81, 0.75) 45%, rgba(14, 31, 50, 1) 80%),
        radial-gradient(circle at 50% 108%, rgba(212, 175, 131, 0.25) 0%, rgba(14, 31, 50, 0) 45%);
      background-color: #0E1F32;
      position: relative;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      box-shadow: 0 30px 90px rgba(0, 0, 0, 0.95);
    }

    @media (min-width: 500px) {
      .app-shell {
        height: 840px;
        border-radius: 44px;
        border: 4px solid #1C1917;
      }
    }

    .screen {
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      padding: 22px 20px 24px;
      opacity: 0;
      pointer-events: none;
      transform: translateY(12px);
      transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .screen.active {
      opacity: 1;
      pointer-events: auto;
      transform: translateY(0);
    }

    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 36px;
    }

    .user-pill { display: flex; align-items: center; gap: 10px; }

    .avatar-ring {
      width: 38px;
      height: 38px;
      border-radius: 50%;
      background: #0A0A0A;
      border: 1.5px solid rgba(255, 255, 255, 0.25);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      font-size: 14px;
      color: #FDBA74;
    }

    .greeting-name { font-size: 12px; color: rgba(255, 255, 255, 0.72); font-weight: 500; }
    .greeting-sub { font-size: 13px; color: #FFFFFF; font-weight: 700; }

    .icon-actions { display: flex; gap: 8px; align-items: center; }

    .circle-btn {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.14);
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 14px;
      position: relative;
      backdrop-filter: blur(8px);
    }

    .notif-dot {
      position: absolute;
      top: 6px;
      right: 7px;
      width: 7px;
      height: 7px;
      background: #22C55E;
      border-radius: 50%;
      box-shadow: 0 0 6px #22C55E;
    }

    .install-pill {
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #FFFFFF;
      padding: 6px 11px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      cursor: pointer;
      display: none;
    }

    .hero-title {
      font-size: 32px;
      line-height: 1.15;
      font-weight: 700;
      letter-spacing: -0.8px;
      margin-bottom: 24px;
      color: #FFFFFF;
    }

    .cards-row {
      display: flex;
      gap: 10px;
      overflow-x: auto;
      padding-bottom: 6px;
      margin-bottom: 20px;
      scrollbar-width: none;
    }
    .cards-row::-webkit-scrollbar { display: none; }

    .action-card {
      min-width: 132px;
      background: rgba(30, 12, 4, 0.55);
      border: 1px solid var(--glass-border);
      border-radius: 16px;
      padding: 14px 12px;
      cursor: pointer;
      backdrop-filter: blur(12px);
      transition: transform 0.15s, border-color 0.2s;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      min-height: 108px;
    }

    .action-card:hover {
      transform: translateY(-2px);
      border-color: rgba(251, 146, 60, 0.6);
    }

    .sparkle { color: #FB923C; font-size: 14px; margin-bottom: 12px; }
    .card-label { font-size: 12.5px; line-height: 1.35; font-weight: 600; color: rgba(255, 255, 255, 0.9); }

    .prompt-glass {
      flex: 1;
      background: linear-gradient(180deg, rgba(24, 12, 6, 0.72) 0%, rgba(10, 8, 7, 0.9) 100%);
      border: 1px solid rgba(251, 146, 60, 0.2);
      border-radius: 22px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      backdrop-filter: blur(16px);
    }

    .prompt-textarea {
      width: 100%;
      flex: 1;
      background: transparent;
      border: none;
      color: #FFFFFF;
      font-size: 14.5px;
      line-height: 1.5;
      resize: none;
    }
    .prompt-textarea::placeholder { color: rgba(255, 255, 255, 0.42); }
    .prompt-textarea:focus { outline: none; }

    .prompt-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 12px;
    }

    .footer-left { display: flex; align-items: center; gap: 8px; }

    .model-pill {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.14);
      color: rgba(255, 255, 255, 0.85);
      padding: 7px 12px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .orb-launch-btn {
      width: 46px;
      height: 46px;
      border-radius: 50%;
      border: none;
      background: radial-gradient(circle at 35% 30%, #FED7AA 0%, #F97316 45%, #9A3412 100%);
      box-shadow: 0 0 22px rgba(249, 115, 22, 0.65);
      color: #FFFFFF;
      font-size: 18px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.15s;
    }
    .orb-launch-btn:active { transform: scale(0.93); }

    .close-pill {
      align-self: center;
      background: rgba(255, 255, 255, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.18);
      color: #FFFFFF;
      padding: 8px 18px;
      border-radius: 999px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      backdrop-filter: blur(8px);
    }

    .orb-stage {
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 20px 10px;
    }

    .luminous-orb {
      width: 195px;
      height: 195px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 16px;
      position: relative;
      filter: drop-shadow(0 0 36px rgba(234, 88, 12, 0.55));
      transition: filter 0.3s ease;
    }

    .luminous-orb.scam-alert {
      filter: drop-shadow(0 0 48px rgba(239, 68, 68, 0.9));
    }

    .toto-svg {
      width: 100%;
      height: 100%;
      overflow: visible;
      animation: totoFloat 3.4s ease-in-out infinite;
    }

    .toto-body-group {
      transform-origin: 100px 145px;
      animation: totoBreathe 3.4s ease-in-out infinite;
    }

    .luminous-orb.scanning .toto-body-group {
      animation: totoScanBounce 0.65s ease-in-out infinite;
    }

    .luminous-orb.scam-alert .toto-body-group {
      animation: totoAlertShake 0.45s ease-in-out infinite;
    }

    .toto-eyes-blink {
      transform-origin: 100px 104px;
      animation: totoBlink 4.2s infinite;
    }

    .toto-visor { opacity: 0; transition: opacity 0.25s ease; }
    .luminous-orb.scanning .toto-visor { opacity: 1; }

    .toto-brows { opacity: 0; transition: opacity 0.2s ease; }
    .luminous-orb.scam-alert .toto-brows { opacity: 1; }

    .toto-shield-aura { opacity: 0; transition: opacity 0.3s ease; }
    .luminous-orb.scam-alert .toto-shield-aura { opacity: 1; }

    @keyframes totoFloat {
      0%, 100% { transform: translateY(0px); }
      50% { transform: translateY(-8px); }
    }
    @keyframes totoBreathe {
      0%, 100% { transform: scale(1, 1); }
      50% { transform: scale(1.03, 0.97); }
    }
    @keyframes totoScanBounce {
      0%, 100% { transform: scale(1, 1) translateY(0); }
      50% { transform: scale(1.06, 0.94) translateY(-6px); }
    }
    @keyframes totoAlertShake {
      0%, 100% { transform: rotate(0deg) scale(1.06); }
      25% { transform: rotate(-3deg) scale(1.08); }
      75% { transform: rotate(3deg) scale(1.08); }
    }
    @keyframes totoBlink {
      0%, 92%, 100% { transform: scaleY(1); }
      96% { transform: scaleY(0.08); }
    }

    @keyframes orbPulse {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.05); }
    }

    .orb-status { font-size: 12px; color: rgba(255, 255, 255, 0.55); margin-bottom: 18px; letter-spacing: 0.3px; }

    .orb-transcript {
      font-size: 19px;
      line-height: 1.4;
      font-weight: 600;
      color: #FFFFFF;
      max-width: 320px;
    }
    .orb-transcript span { color: rgba(255, 255, 255, 0.45); }

    .orb-controls {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 28px;
      padding-bottom: 14px;
    }

    .ctrl-round {
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.14);
      color: rgba(255, 255, 255, 0.8);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 15px;
    }

    .mic-hero {
      width: 68px;
      height: 68px;
      border-radius: 50%;
      border: 2px solid rgba(254, 215, 170, 0.5);
      background: radial-gradient(circle at 35% 30%, #FDBA74 0%, #EA580C 60%, #7C2D12 100%);
      box-shadow: 0 0 30px rgba(234, 88, 12, 0.75);
      color: white;
      font-size: 24px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .chat-stream {
      flex: 1;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 14px;
      padding: 18px 2px;
      scrollbar-width: none;
    }
    .chat-stream::-webkit-scrollbar { display: none; }

    .msg-user {
      align-self: flex-end;
      max-width: 82%;
      background: linear-gradient(135deg, rgba(234, 88, 12, 0.88), rgba(154, 52, 18, 0.85));
      border: 1px solid rgba(253, 186, 116, 0.3);
      padding: 12px 15px;
      border-radius: 18px 18px 4px 18px;
      font-size: 13.5px;
      line-height: 1.45;
      color: #FFFFFF;
    }

    .msg-agent-row {
      display: flex;
      gap: 10px;
      align-items: flex-start;
      max-width: 92%;
    }

    .mini-orb {
      width: 24px;
      height: 24px;
      min-width: 24px;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 30%, #FEF3C7 0%, #F97316 55%, #431407 100%);
      box-shadow: 0 0 10px rgba(249, 115, 22, 0.6);
      margin-top: 4px;
    }

    .msg-agent-bubble {
      background: rgba(15, 12, 10, 0.82);
      border: 1px solid rgba(255, 255, 255, 0.1);
      padding: 12px 14px;
      border-radius: 4px 18px 18px 18px;
      font-size: 13px;
      line-height: 1.5;
      color: rgba(255, 255, 255, 0.92);
    }

    .verdict-chip {
      display: inline-block;
      font-size: 10.5px;
      font-weight: 800;
      padding: 3px 8px;
      border-radius: 999px;
      margin-bottom: 6px;
    }
    .v-scam { background: rgba(239, 68, 68, 0.2); color: #FCA5A5; border: 1px solid rgba(239, 68, 68, 0.5); }
    .v-safe { background: rgba(34, 197, 94, 0.2); color: #86EFAC; border: 1px solid rgba(34, 197, 94, 0.5); }

    .chat-input-bar {
      background: rgba(18, 12, 8, 0.85);
      border: 1px solid rgba(251, 146, 60, 0.22);
      border-radius: 999px;
      padding: 8px 10px 8px 16px;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .chat-input {
      flex: 1;
      background: transparent;
      border: none;
      color: #FFFFFF;
      font-size: 13.5px;
    }
    .chat-input:focus { outline: none; }
    .chat-input::placeholder { color: rgba(255, 255, 255, 0.45); }

    .floating-corner-orb {
      position: fixed;
      bottom: 22px;
      right: 22px;
      width: 54px;
      height: 54px;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 30%, #FFFBEB 0%, #FB923C 35%, #EA580C 75%, #431407 100%);
      box-shadow: 0 0 25px rgba(234, 88, 12, 0.75), 0 8px 20px rgba(0, 0, 0, 0.6);
      border: 1.5px solid rgba(254, 215, 170, 0.55);
      cursor: pointer;
      z-index: 999;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: orbPulse 3s ease-in-out infinite;
    }

    .floating-status-ring {
      position: absolute;
      inset: -4px;
      border-radius: 50%;
      border: 2px solid rgba(34, 197, 94, 0.7);
      pointer-events: none;
    }
  </style>
</head>
<body>

  <div class="app-shell">

    <!-- SCREEN 1: HOME COMMAND CENTER -->
    <div id="screen-home" class="screen active">
      <div class="top-bar">
        <div class="user-pill">
          <div class="avatar-ring">T</div>
          <div>
            <div class="greeting-name">TrustOS Guardian,</div>
            <div class="greeting-sub">24/7 Shield Active</div>
          </div>
        </div>
        <div class="icon-actions">
          <button id="install-btn" class="install-pill">Install App</button>
          <button class="circle-btn" onclick="goToScreen('chat')" title="Recent Alerts">
            🔔<span class="notif-dot"></span>
          </button>
          <button class="circle-btn" onclick="goToScreen('orb')" title="24/7 Orb Mode">☰</button>
        </div>
      </div>

      <div class="hero-title">What are we<br>protecting today?</div>

      <div class="cards-row">
        <div class="action-card" onclick="triggerSample('URGENT: Your electricity power will be disconnected tonight at 9:30 PM. Pay Rs 120 immediately via upi://pay?pa=scammer@oksbi')">
          <div class="sparkle">✦</div>
          <div class="card-label">Scan power cutoff scam SMS</div>
        </div>
        <div class="action-card" onclick="triggerSample('Cyber Crime Police: Arrest warrant issued. You are under DIGITAL ARREST. Transfer Rs 25,000 bond immediately.')">
          <div class="sparkle">✦</div>
          <div class="card-label">Defuse Digital Arrest threat</div>
        </div>
        <div class="action-card" onclick="triggerSample('Your a/c XX1234 has been credited by Rs 5,000.00 via UPI. Available balance: Rs 42,850.75.')">
          <div class="sparkle">✦</div>
          <div class="card-label">Verify safe bank alert</div>
        </div>
      </div>

      <div class="prompt-glass">
        <textarea id="home-input" class="prompt-textarea" placeholder="Ask TrustOS or paste any suspicious SMS, WhatsApp alert, or upi://pay link..."></textarea>
        <div class="prompt-footer">
          <div class="footer-left">
            <button class="circle-btn" style="width: 34px; height: 34px;" onclick="triggerSample('489201 is your OTP for Rs 14,500. Forward to 9821098210 to cancel.')">📎</button>
            <div id="model-badge" class="model-pill" onclick="refreshModelStatus()">
              <span id="model-name">Groq • GPT-OSS 20B</span> ⌄
            </div>
          </div>
          <button class="orb-launch-btn" onclick="submitFromHome()" title="Analyze with TrustOS">🎙️</button>
        </div>
      </div>
    </div>

    <!-- SCREEN 2: 24/7 LIVE MASCOT GUARDIAN ("TOTO") -->
    <div id="screen-orb" class="screen">
      <button class="close-pill" onclick="goToScreen('home')">Close Toto</button>

      <div class="orb-stage">
        <div id="main-orb" class="luminous-orb">
          <svg class="toto-svg" viewBox="0 0 200 200">
            <defs>
              <radialGradient id="totoFur" cx="38%" cy="30%" r="68%">
                <stop offset="0%" stop-color="#FFEAD5"/>
                <stop offset="32%" stop-color="#FB923C"/>
                <stop offset="78%" stop-color="#EA580C"/>
                <stop offset="100%" stop-color="#7C2D12"/>
              </radialGradient>
              <radialGradient id="totoAlertFur" cx="38%" cy="30%" r="68%">
                <stop offset="0%" stop-color="#FECACA"/>
                <stop offset="35%" stop-color="#F87171"/>
                <stop offset="80%" stop-color="#DC2626"/>
                <stop offset="100%" stop-color="#7F1D1D"/>
              </radialGradient>
              <filter id="fuzzyEdge" x="-10%" y="-10%" width="120%" height="120%">
                <feTurbulence type="fractalNoise" baseFrequency="0.18" numOctaves="3" result="noise"/>
                <feDisplacementMap in="SourceGraphic" in2="noise" scale="3.5" xChannelSelector="R" yChannelSelector="G"/>
              </filter>
            </defs>

            <!-- Heroic Shield Aura (appears on scam alert) -->
            <circle class="toto-shield-aura" cx="100" cy="112" r="78" fill="none" stroke="#FCA5A5" stroke-width="3" stroke-dasharray="10 6"/>

            <g class="toto-body-group">
              <!-- Fluffy Plush Blob Body -->
              <path id="toto-body-shape" d="M 42,135 C 32,90 52,50 100,50 C 148,50 168,90 158,135 C 152,162 132,172 100,172 C 68,172 48,162 42,135 Z"
                    fill="url(#totoFur)" filter="url(#fuzzyEdge)"/>

              <!-- Cute Beret Cap (inspired by dots character) -->
              <g transform="translate(0, -4)">
                <ellipse cx="96" cy="52" rx="44" ry="15" transform="rotate(-10 96 52)" fill="#1C1917"/>
                <circle cx="94" cy="36" r="6" fill="#292524"/>
              </g>

              <!-- Expressive Eyes (blink + track cursor) -->
              <g class="toto-eyes-blink">
                <ellipse cx="80" cy="105" rx="11" ry="14" fill="#09090B"/>
                <ellipse cx="120" cy="105" rx="11" ry="14" fill="#09090B"/>
                <!-- Live tracking pupils -->
                <circle class="toto-pupil" data-cx="82" data-cy="101" cx="82" cy="101" r="4.2" fill="#FFFFFF"/>
                <circle class="toto-pupil" data-cx="122" data-cy="101" cx="122" cy="101" r="4.2" fill="#FFFFFF"/>
                <circle cx="77" cy="110" r="1.8" fill="rgba(255,255,255,0.5)"/>
                <circle cx="117" cy="110" r="1.8" fill="rgba(255,255,255,0.5)"/>
              </g>

              <!-- Cool Round Scanning Glasses (fade in during Q-LLM scan) -->
              <g class="toto-visor">
                <circle cx="80" cy="105" r="16" fill="rgba(6, 182, 212, 0.22)" stroke="#FDE68A" stroke-width="2.5"/>
                <circle cx="120" cy="105" r="16" fill="rgba(6, 182, 212, 0.22)" stroke="#FDE68A" stroke-width="2.5"/>
                <line x1="96" y1="105" x2="104" y2="105" stroke="#FDE68A" stroke-width="2.5"/>
              </g>

              <!-- Heroic Alert Eyebrows (appear on scam detection) -->
              <g class="toto-brows">
                <line x1="66" y1="84" x2="90" y2="92" stroke="#1C1917" stroke-width="4.5" stroke-linecap="round"/>
                <line x1="134" y1="84" x2="110" y2="92" stroke="#1C1917" stroke-width="4.5" stroke-linecap="round"/>
              </g>

              <!-- Cute Rosy Cheeks & Smile -->
              <ellipse cx="64" cy="120" rx="7" ry="4" fill="rgba(254, 202, 202, 0.45)"/>
              <ellipse cx="136" cy="120" rx="7" ry="4" fill="rgba(254, 202, 202, 0.45)"/>
              <path id="toto-mouth" d="M 92,123 Q 100,130 108,123" fill="none" stroke="#1C1917" stroke-width="3" stroke-linecap="round"/>
            </g>
          </svg>
        </div>
        <div id="orb-status-text" class="orb-status">Toto is guarding your phone 24/7...</div>
        <div id="orb-transcript" class="orb-transcript">
          Tap the mic or send any alert <span>to isolate threats in Q-LLM sandbox.</span>
        </div>
      </div>

      <div class="orb-controls">
        <button class="ctrl-round" onclick="goToScreen('home')" title="Pause">⏸</button>
        <button class="mic-hero" onclick="startVoiceOrScan()" title="Speak or Scan">🎙️</button>
        <button class="ctrl-round" onclick="goToScreen('chat')" title="View Trace">➤</button>
      </div>
    </div>

    <!-- SCREEN 3: DUAL-AGENT CHAT & LIVE SECURITY TRACE -->
    <div id="screen-chat" class="screen">
      <button class="close-pill" onclick="goToScreen('home')">Close Chat</button>

      <div id="chat-stream" class="chat-stream">
        <div class="msg-agent-row">
          <div class="mini-orb"></div>
          <div class="msg-agent-bubble">
            <span class="verdict-chip v-safe">TOTO • KERNEL SEALED</span><br>
            Hi, I'm <b>Toto</b>! Dual-Agent CaMeL kernel is active. Q-LLM quarantine sandbox & Denning IFC lattice are guarding incoming notifications and <code>upi://pay</code> intents.
          </div>
        </div>
      </div>

      <div class="chat-input-bar">
        <span style="opacity: 0.6; cursor: pointer;" onclick="goToScreen('orb')">📎</span>
        <input id="chat-input" class="chat-input" placeholder="Ask Toto or paste alert..." onkeydown="if(event.key==='Enter') submitFromChat()">
        <button class="circle-btn" style="width: 32px; height: 32px; background: #EA580C; border: none;" onclick="submitFromChat()">➤</button>
      </div>
    </div>

  </div>

  <!-- 24/7 Floating Corner Live Mascot ("Toto") -->
  <div class="floating-corner-orb" onclick="goToScreen('orb')" title="Toto — 24/7 Floating Guardian" style="background: #0A0A0A; overflow: visible;">
    <div class="floating-status-ring"></div>
    <svg viewBox="0 0 200 200" style="width: 48px; height: 48px; overflow: visible;">
      <g class="toto-body-group">
        <path d="M 42,135 C 32,90 52,50 100,50 C 148,50 168,90 158,135 C 152,162 132,172 100,172 C 68,172 48,162 42,135 Z" fill="url(#totoFur)"/>
        <ellipse cx="96" cy="48" rx="44" ry="14" transform="rotate(-10 96 48)" fill="#1C1917"/>
        <g class="toto-eyes-blink">
          <ellipse cx="80" cy="105" rx="11" ry="14" fill="#09090B"/>
          <ellipse cx="120" cy="105" rx="11" ry="14" fill="#09090B"/>
          <circle class="toto-pupil" data-cx="82" data-cy="101" cx="82" cy="101" r="4.2" fill="#FFFFFF"/>
          <circle class="toto-pupil" data-cx="122" data-cy="101" cx="122" cy="101" r="4.2" fill="#FFFFFF"/>
        </g>
        <path d="M 92,123 Q 100,130 108,123" fill="none" stroke="#1C1917" stroke-width="3.5" stroke-linecap="round"/>
      </g>
    </svg>
  </div>

  <script>
    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.register('/sw.js').catch(() => {});
    }

    let deferredPrompt = null;
    const installBtn = document.getElementById('install-btn');
    window.addEventListener('beforeinstallprompt', (e) => {
      e.preventDefault();
      deferredPrompt = e;
      installBtn.style.display = 'inline-block';
    });

    installBtn.addEventListener('click', async () => {
      if (!deferredPrompt) return;
      deferredPrompt.prompt();
      await deferredPrompt.userChoice;
      deferredPrompt = null;
      installBtn.style.display = 'none';
    });

    function goToScreen(name) {
      document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
      document.getElementById('screen-' + name).classList.add('active');
    }

    async function refreshModelStatus() {
      try {
        const res = await fetch('/api/settings/status');
        const data = await res.json();
        document.getElementById('model-name').innerText = data.primary_provider + ' Active';
      } catch (e) {}
    }
    refreshModelStatus();

    const params = new URLSearchParams(window.location.search);
    const sharedText = params.get('text') || params.get('url') || params.get('title');
    if (sharedText) {
      triggerSample(sharedText);
    }

    function triggerSample(text) {
      document.getElementById('home-input').value = text;
      analyzeText(text);
    }

    function submitFromHome() {
      const text = document.getElementById('home-input').value.trim();
      if (!text) {
        goToScreen('orb');
        return;
      }
      analyzeText(text);
    }

    function submitFromChat() {
      const input = document.getElementById('chat-input');
      const text = input.value.trim();
      if (!text) return;
      input.value = '';
      analyzeText(text);
    }

    function startVoiceOrScan() {
      const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (SpeechRec) {
        const rec = new SpeechRec();
        rec.lang = 'en-IN';
        document.getElementById('orb-status-text').innerText = 'Listening to voice command...';
        rec.onresult = (e) => {
          const spoken = e.results[0][0].transcript;
          document.getElementById('orb-transcript').innerText = spoken;
          analyzeText(spoken);
        };
        rec.start();
      } else {
        triggerSample('URGENT: Your electricity power will be disconnected tonight at 9:30 PM. Pay Rs 120 immediately via upi://pay?pa=scammer@oksbi');
      }
    }

    // Live cursor & touch eye-tracking for Toto
    function trackEyes(clientX, clientY) {
      const dx = Math.max(-4.5, Math.min(4.5, (clientX / window.innerWidth - 0.5) * 10));
      const dy = Math.max(-4.5, Math.min(4.5, (clientY / window.innerHeight - 0.5) * 10));
      document.querySelectorAll('.toto-pupil').forEach(p => {
        const baseX = parseFloat(p.getAttribute('data-cx'));
        const baseY = parseFloat(p.getAttribute('data-cy'));
        p.setAttribute('cx', (baseX + dx).toFixed(1));
        p.setAttribute('cy', (baseY + dy).toFixed(1));
      });
    }
    window.addEventListener('mousemove', e => trackEyes(e.clientX, e.clientY));
    window.addEventListener('touchmove', e => {
      if (e.touches[0]) trackEyes(e.touches[0].clientX, e.touches[0].clientY);
    });

    async function analyzeText(text) {
      goToScreen('orb');
      const orb = document.getElementById('main-orb');
      const bodyShape = document.getElementById('toto-body-shape');
      const mouth = document.getElementById('toto-mouth');
      orb.classList.remove('scam-alert');
      orb.classList.add('scanning');
      bodyShape.setAttribute('fill', 'url(#totoFur)');
      mouth.setAttribute('d', 'M 95,125 Q 100,127 105,125');
      document.getElementById('orb-status-text').innerText = 'Toto Q-LLM Quarantine scanning...';
      document.getElementById('orb-transcript').innerHTML = `"${text.slice(0, 95)}${text.length > 95 ? '...' : ''}"`;

      const stream = document.getElementById('chat-stream');
      const userDiv = document.createElement('div');
      userDiv.className = 'msg-user';
      userDiv.innerText = text;
      stream.appendChild(userDiv);

      try {
        const res = await fetch('/api/simulate/notification', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ app_source: 'MobileGuardian', sender: 'Incoming Alert', message: text })
        });
        const data = await res.json();
        orb.classList.remove('scanning');

        if (data.is_scam) {
          orb.classList.add('scam-alert');
          bodyShape.setAttribute('fill', 'url(#totoAlertFur)');
          mouth.setAttribute('d', 'M 90,128 Q 100,120 110,128');
          document.getElementById('orb-status-text').innerText = `⚠️ TOTO BLOCKED SCAM (${data.urgency_score}% Stress)`;
        } else {
          mouth.setAttribute('d', 'M 90,121 Q 100,132 110,121');
          document.getElementById('orb-status-text').innerText = '✅ Toto Verified Safe!';
        }
        } else {
          document.getElementById('orb-status-text').innerText = '✅ Verified Safe by TrustOS';
        }

        const agentRow = document.createElement('div');
        agentRow.className = 'msg-agent-row';
        agentRow.innerHTML = `
          <div class="mini-orb"></div>
          <div class="msg-agent-bubble">
            <span class="verdict-chip ${data.is_scam ? 'v-scam' : 'v-safe'}">
              ${data.is_scam ? '⚠️ SCAM DEFUSED • ' + data.urgency_score + '% URGENCY' : '✅ VERIFIED SAFE'}
            </span><br>
            ${data.cognitive_cool_down.calming_guidance}<br>
            <div style="margin-top:8px; font-size:11px; color:rgba(255,255,255,0.5);">
              Q-LLM Engine: ${data.llm_audit.model_used} (${data.processing_time_ms.toFixed(0)} ms)
            </div>
          </div>
        `;
        stream.appendChild(agentRow);
        stream.scrollTop = stream.scrollHeight;

        setTimeout(() => goToScreen('chat'), 1300);
      } catch (e) {
        goToScreen('chat');
      }
    }
  </script>
</body>
</html>
"""
