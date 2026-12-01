"""
trustos/api/landing.py
======================
Toto — Apple Liquid Frosted Glass 358-Frame Scrollable Experience
-----------------------------------------------------------------
Features:
  - Brand: Toto (with Toto mascot avatar logo)
  - 358-Frame Canvas Scrubber (frame_0001.webp -> frame_0358.webp)
  - Frosted Glass Story Beat Cards with Instant Visual Rendering
  - Direct 1-Click 'Meet TOTO' Frosted Glass Access Button
  - 100% Apple Liquid Frosted Glass Buttons and Cards
  - 21st.dev 3D Frosted Glass Folder Cards & Linear Expandable Cards
"""

LANDING_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Toto — Cosmic Luxury × Apple Liquid Glass</title>
  <meta name="description" content="Meet Toto — your personal on-device AI security guardian. Zero bank logins, zero Gmail APIs, formal CaMeL dual-agent protection.">
  <link rel="icon" type="image/svg+xml" href="/icon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
  <style>
    :root {
      --cosmic-black: #08090D;
      --midnight: #171923;
      --warm-ivory: #F3EFE7;
      --solar-gold: #E9A94F;
      --moonlight-blue: #DCE8F2;
      --soft-rose: #D8A69B;
      --text-dark: #171717;
      --text-muted-dark: #5A5A64;
      --text-light: #F3EFE7;
      --text-muted-light: #9BA1B0;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html {
      scroll-behavior: auto;
      scrollbar-width: thin;
      scrollbar-color: rgba(233, 169, 79, 0.45) #08090D;
    }
    ::-webkit-scrollbar {
      width: 9px;
    }
    ::-webkit-scrollbar-track {
      background: #08090D;
    }
    ::-webkit-scrollbar-thumb {
      background: linear-gradient(180deg, rgba(233, 169, 79, 0.7), rgba(216, 166, 155, 0.5));
      border-radius: 99px;
      border: 2px solid #08090D;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(233, 169, 79, 0.95);
    }
    body {
      background: var(--cosmic-black);
      color: var(--text-light);
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      line-height: 1.6;
    }

    h1, h2, .serif { font-family: 'Playfair Display', Georgia, serif; }

    /* Apple Liquid Frosted Glass Utilities */
    .liquid-glass-dark {
      background: rgba(18, 20, 28, 0.65);
      backdrop-filter: blur(26px) saturate(190%);
      -webkit-backdrop-filter: blur(26px) saturate(190%);
      border: 1.5px solid rgba(255, 255, 255, 0.22);
      box-shadow:
        inset 0 1px 1.5px rgba(255, 255, 255, 0.45),
        inset 0 -1px 1px rgba(233, 169, 79, 0.15),
        0 24px 60px rgba(0, 0, 0, 0.55);
    }

    .liquid-glass-light {
      background: rgba(255, 255, 255, 0.6);
      backdrop-filter: blur(24px) saturate(180%);
      -webkit-backdrop-filter: blur(24px) saturate(180%);
      border: 1.5px solid rgba(255, 255, 255, 0.85);
      box-shadow:
        inset 0 1.5px 1.5px rgba(255, 255, 255, 0.95),
        inset 0 -1px 1px rgba(23, 25, 35, 0.06),
        0 24px 50px rgba(23, 25, 35, 0.1);
    }

    /* Floating Liquid Frosted Glass Navbar */
    nav {
      position: fixed;
      top: 16px;
      left: 50%;
      transform: translateX(-50%);
      width: calc(100% - 40px);
      max-width: 1220px;
      z-index: 100;
      border-radius: 999px;
      padding: 10px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: background 0.3s, border-color 0.3s;
    }

    .nav-brand {
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: var(--warm-ivory);
    }
    .brand-avatar-img {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      object-fit: cover;
      border: 1.5px solid rgba(233, 169, 79, 0.8);
      box-shadow: 0 0 12px rgba(233, 169, 79, 0.45);
    }
    .brand-name {
      font-size: 19px;
      font-weight: 800;
      letter-spacing: -0.3px;
      font-family: 'Playfair Display', serif;
      color: #FFFFFF;
    }

    .nav-links {
      display: flex;
      gap: 24px;
      font-size: 13.5px;
      font-weight: 600;
      color: rgba(243, 239, 231, 0.8);
    }
    .nav-links a { color: inherit; text-decoration: none; transition: color 0.2s; }
    .nav-links a:hover { color: var(--solar-gold); }

    .nav-ctas { display: flex; gap: 10px; align-items: center; }

    /* ============================================================
       APPLE / MODERN DASHBOARD GLOBAL BUTTON SYSTEM
       ============================================================ */
    .btn {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
      font-weight: 600 !important;
      font-size: 13.5px !important;
      line-height: 1 !important;
      letter-spacing: -0.01em !important;
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      gap: 8px !important;
      padding: 11px 22px !important;
      border-radius: 8px !important;
      text-decoration: none !important;
      cursor: pointer !important;
      user-select: none !important;
      white-space: nowrap !important;
      transition: background 0.18s ease, border-color 0.18s ease, color 0.18s ease, transform 0.15s ease, box-shadow 0.18s ease !important;
      outline: none !important;
    }
    .btn:active {
      transform: scale(0.98) !important;
    }

    /* Primary buttons — Solid background, high-contrast text, subtle border, refined rounded corners */
    .btn-primary, .btn-gold {
      background: #FFFFFF !important;
      color: #0A0A0A !important;
      border: 1px solid rgba(255, 255, 255, 0.9) !important;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2), 0 4px 14px rgba(0, 0, 0, 0.15) !important;
    }
    .btn-primary:hover, .btn-gold:hover {
      background: #EAEAEA !important;
      color: #000000 !important;
      border-color: #FFFFFF !important;
      transform: translateY(-1px) !important;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.28) !important;
    }
    .btn-primary:active, .btn-gold:active {
      transform: scale(0.98) !important;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2) !important;
    }

    /* Secondary buttons — Dark translucent background, thin subtle grey border, neutral text */
    .btn-secondary, .btn-glass-light {
      background: rgba(255, 255, 255, 0.08) !important;
      color: #F3EFE7 !important;
      border: 1px solid rgba(255, 255, 255, 0.18) !important;
      backdrop-filter: blur(14px) !important;
      -webkit-backdrop-filter: blur(14px) !important;
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2) !important;
    }
    .btn-secondary:hover, .btn-glass-light:hover {
      background: rgba(255, 255, 255, 0.16) !important;
      color: #FFFFFF !important;
      border-color: rgba(255, 255, 255, 0.35) !important;
      transform: translateY(-1px) !important;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.28) !important;
    }
    .btn-secondary:active, .btn-glass-light:active {
      transform: scale(0.98) !important;
    }

    /* Danger / Warning buttons — Restrained red */
    .btn-danger {
      background: rgba(239, 68, 68, 0.12) !important;
      color: #EF4444 !important;
      border: 1px solid rgba(239, 68, 68, 0.28) !important;
      backdrop-filter: blur(14px) !important;
    }
    .btn-danger:hover {
      background: rgba(239, 68, 68, 0.22) !important;
      color: #F87171 !important;
      border-color: rgba(239, 68, 68, 0.45) !important;
      transform: translateY(-1px) !important;
    }
    .btn-danger:active {
      transform: scale(0.98) !important;
    }

    /* Small modifier */
    .btn-sm {
      padding: 8px 16px !important;
      font-size: 12.5px !important;
      border-radius: 6px !important;
    }

    /* ============================================================
       SECTION 1: HERO (COSMIC BLACK #08090D + 358-FRAME SCRUBBER)
       ============================================================ */
    .hero-scroll-track {
      position: relative;
      height: 420vh;
      width: 100%;
    }

    .sequence-section {
      position: sticky;
      top: 0;
      left: 0;
      width: 100%;
      height: 100vh;
      overflow: hidden;
      background: #08090D;
      z-index: 5;
    }

    #hero-canvas {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      display: block;
      background: #08090D;
    }

    .canvas-vignette {
      position: absolute;
      inset: 0;
      pointer-events: none;
      background: radial-gradient(circle at 50% 50%, rgba(8, 9, 13, 0.02) 0%, rgba(8, 9, 13, 0.68) 85%);
    }

    .hero-overlay-card {
      position: absolute;
      bottom: 56px;
      left: 50%;
      transform: translateX(-50%);
      width: calc(100% - 32px);
      max-width: 680px;
      background: transparent !important;
      backdrop-filter: none !important;
      -webkit-backdrop-filter: none !important;
      border: none !important;
      border-radius: 0 !important;
      padding: 0 !important;
      text-align: center;
      z-index: 20;
      pointer-events: none;
      box-shadow: none !important;
      transition: opacity 0.26s ease-out, transform 0.26s ease-out, filter 0.26s ease-out;
    }

    .hero-tag {
      display: inline-block;
      font-family: 'Inter', sans-serif;
      font-size: 11.5px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--solar-gold);
      margin-bottom: 10px;
      text-shadow: 0 2px 14px rgba(0, 0, 0, 0.95), 0 0 30px rgba(0, 0, 0, 0.8);
    }

    .hero-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: clamp(2rem, 4.4vw, 3.4rem);
      font-weight: 700;
      color: var(--warm-ivory);
      line-height: 1.12;
      margin-bottom: 12px;
      letter-spacing: -0.02em;
      text-shadow: 0 4px 28px rgba(0, 0, 0, 0.95), 0 2px 8px rgba(0, 0, 0, 0.95);
    }

    .hero-desc {
      font-family: 'Inter', sans-serif;
      font-size: 15.5px;
      color: rgba(243, 239, 231, 0.88);
      line-height: 1.55;
      max-width: 520px;
      margin: 0 auto;
      text-shadow: 0 2px 16px rgba(0, 0, 0, 0.95), 0 1px 4px rgba(0, 0, 0, 0.95);
    }

    .hero-cta-group {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 22px;
      pointer-events: auto;
    }

    .scroll-prompt {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      margin-top: 16px;
      font-family: 'Inter', sans-serif;
      font-size: 12px;
      font-weight: 500;
      color: rgba(243, 239, 231, 0.7);
      letter-spacing: 0.04em;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.9);
    }

    .scroll-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--solar-gold);
      animation: pulseDot 2s infinite ease-in-out;
    }

    @keyframes pulseDot {
      0%, 100% { opacity: 0.3; transform: scale(0.8); }
      50% { opacity: 1; transform: scale(1.2); }
    }

    /* ============================================================
       SECTION 2: STORY (WARM IVORY #F3EFE7)
       ============================================================ */
    .story-section {
      background: var(--warm-ivory);
      color: var(--text-dark);
      padding: 110px 24px;
      position: relative;
      border-radius: 36px 36px 0 0;
      margin-top: -28px;
      z-index: 25;
    }
    .section-inner { max-width: 1140px; margin: 0 auto; }

    .eyebrow-dark {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11.5px;
      font-weight: 700;
      letter-spacing: 1.8px;
      text-transform: uppercase;
      color: #B47824;
      margin-bottom: 12px;
      display: inline-block;
    }

    .story-grid {
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 56px;
      align-items: center;
    }
    @media (max-width: 860px) { .story-grid { grid-template-columns: 1fr; } }

    .story-grid h2 {
      font-size: clamp(2.2rem, 4vw, 3.2rem);
      line-height: 1.08;
      margin-bottom: 18px;
      color: var(--text-dark);
    }
    .story-grid p {
      font-size: 16.5px;
      color: var(--text-muted-dark);
      margin-bottom: 28px;
    }

    
    /* Product SaaS Demo Video Mockup in Story Section */
    .product-video-mockup {
      width: 100%;
      max-width: 560px;
      border-radius: 22px;
      overflow: hidden;
      background: #0C0D12;
      border: 1.5px solid rgba(23, 25, 35, 0.18);
      box-shadow: 0 28px 65px rgba(23, 25, 35, 0.28), 0 6px 20px rgba(0, 0, 0, 0.12);
      transition: transform 0.25s ease, box-shadow 0.25s ease;
      line-height: 0;
    }
    .product-video-mockup:hover {
      transform: translateY(-2px);
      box-shadow: 0 34px 80px rgba(23, 25, 35, 0.35), 0 10px 28px rgba(0, 0, 0, 0.16);
    }
    .saas-video-player {
      width: 100%;
      height: auto;
      max-height: 400px;
      display: block;
      object-fit: cover;
      background: #000000;
      border-radius: 20px;
    }

    /* High-contrast buttons in light sections */
    .story-section .btn-secondary,
    .features-section .btn-secondary,
    .final-cta-section .btn-secondary {
      background: rgba(23, 23, 23, 0.06) !important;
      color: #171717 !important;
      border: 1px solid rgba(23, 23, 23, 0.24) !important;
    }
    .story-section .btn-secondary:hover,
    .features-section .btn-secondary:hover,
    .final-cta-section .btn-secondary:hover {
      background: rgba(23, 23, 23, 0.12) !important;
      color: #000000 !important;
      border-color: rgba(23, 23, 23, 0.45) !important;
    }

    .toto-glass-frame {
      position: relative;
      border-radius: 36px;
      padding: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .toto-orbital-ring {
      position: absolute;
      inset: 14px;
      border-radius: 50%;
      border: 1.5px solid rgba(233, 169, 79, 0.55);
      transform: rotate(-12deg);
      pointer-events: none;
    }
    .toto-glass-frame img {
      width: 290px;
      height: 290px;
      border-radius: 28px;
      object-fit: cover;
      box-shadow: 0 24px 50px rgba(23, 25, 35, 0.22);
      animation: floatGentle 4s ease-in-out infinite;
    }
    @keyframes floatGentle {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(-10px); }
    }

    /* ============================================================
       SECTION 3: FEATURES (MOONLIGHT BLUE #DCE8F2 + LINEAR CARDS)
       ============================================================ */
    .features-section {
      background: linear-gradient(180deg, #DCE8F2 0%, #CFDFF0 100%);
      color: var(--text-dark);
      padding: 108px 24px;
      position: relative;
    }
    .sec-center-head {
      text-align: center;
      max-width: 680px;
      margin: 0 auto 56px;
    }
    .sec-center-head h2 {
      font-size: clamp(2.1rem, 4vw, 3rem);
      margin-bottom: 12px;
      line-height: 1.1;
    }
    .sec-center-head p { font-size: 16px; color: var(--text-muted-dark); }

    /* Linear Expandable Dialog Cards */
    .linear-cards-row {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 18px;
      width: 100%;
    }
    .linear-card-trigger {
      position: relative;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      border-radius: 18px;
      border: 1.5px solid rgba(255, 255, 255, 0.7);
      background: rgba(255, 255, 255, 0.65);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      cursor: pointer;
      box-shadow: 0 16px 36px rgba(23, 25, 35, 0.08), inset 0 1px 1px #fff;
      transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .linear-card-trigger:hover {
      background: rgba(255, 255, 255, 0.9);
      transform: translateY(-4px);
      box-shadow: 0 24px 50px rgba(15, 23, 42, 0.16);
    }
    .linear-card-img {
      height: 256px;
      width: 100%;
      object-fit: cover;
      display: block;
    }
    .linear-card-foot {
      position: relative;
      display: flex;
      flex-grow: 1;
      align-items: flex-end;
      justify-content: space-between;
      padding: 16px 18px;
      min-height: 64px;
    }
    .linear-card-title {
      color: #09090B;
      font-size: 18px;
      font-weight: 700;
      letter-spacing: -0.02em;
      padding-right: 44px;
    }
    .linear-card-plus {
      position: absolute;
      bottom: 14px;
      right: 14px;
      width: 38px;
      height: 38px;
      border-radius: 999px;
      border: none;
      background: #111111;
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: background 0.2s, transform 0.25s;
    }
    .linear-card-trigger:hover .linear-card-plus {
      background: #27272A;
      transform: rotate(90deg);
    }

    .linear-dialog-backdrop {
      position: fixed;
      inset: 0;
      z-index: 300;
      background: rgba(0, 0, 0, 0.72);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 40px 20px;
      opacity: 0;
      transition: opacity 0.28s ease;
    }
    .linear-dialog-backdrop.open { display: flex; opacity: 1; }
    .linear-dialog-content {
      position: relative;
      display: flex;
      flex-direction: column;
      overflow-y: auto;
      border-radius: 28px;
      border: 1.5px solid rgba(255, 255, 255, 0.25);
      background: rgba(18, 20, 28, 0.95);
      backdrop-filter: blur(32px);
      color: #FAFAFA;
      width: min(880px, 90vw);
      max-height: 86vh;
      box-shadow: 0 36px 90px rgba(0, 0, 0, 0.75), inset 0 1.5px 1px rgba(255,255,255,0.4);
    }
    .linear-dialog-hero {
      width: 65%;
      max-height: 340px;
      object-fit: contain;
      margin: 28px auto 0;
      border-radius: 16px;
    }
    .linear-dialog-body { padding: 28px 36px 34px; }
    .linear-dialog-title {
      font-family: 'Playfair Display', serif;
      font-size: clamp(2rem, 3.8vw, 3rem);
      color: #FAFAFA;
      margin-bottom: 12px;
      line-height: 1.08;
    }
    .linear-dialog-desc {
      color: #A1A1AA;
      font-size: 16px;
      line-height: 1.65;
      margin-bottom: 18px;
    }
    .linear-dialog-tags { display: flex; flex-wrap: wrap; gap: 8px; }
    .linear-dialog-tag {
      padding: 5px 14px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.18);
      font-family: 'JetBrains Mono', monospace;
      font-size: 11.5px;
      color: #FAFAFA;
    }
    .linear-dialog-close {
      position: absolute;
      top: 22px;
      right: 22px;
      width: 44px;
      height: 44px;
      border-radius: 999px;
      border: 1.5px solid rgba(255, 255, 255, 0.25);
      background: rgba(255, 255, 255, 0.1);
      color: #FAFAFA;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      backdrop-filter: blur(10px);
    }

    /* ============================================================
       SECTION 4: HARDWARE ENCLAVE VAULTS (OBSIDIAN #0C0D12 + 3D FROSTED GLASS)
       ============================================================ */
    .vaults-section {
      background: radial-gradient(circle at 50% 20%, #151824 0%, #08090D 70%);
      color: var(--warm-ivory);
      padding: 110px 24px;
      position: relative;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* ============================================================
       SECTION 5: GALLERY (MIDNIGHT CHARCOAL #171923 -> COSMIC #08090D)
       ============================================================ */
    .gallery-section {
      background: linear-gradient(180deg, var(--midnight) 0%, var(--cosmic-black) 100%);
      color: var(--warm-ivory);
      padding: 110px 24px;
    }
    .gallery-layout {
      display: grid;
      grid-template-columns: 0.9fr 1.1fr;
      gap: 44px;
      align-items: center;
    }
    @media (max-width: 900px) { .gallery-layout { grid-template-columns: 1fr; } }
    .gallery-mosaic {
      display: grid;
      grid-template-columns: 1.15fr 0.85fr;
      gap: 14px;
    }
    .mosaic-card {
      border-radius: 22px;
      overflow: hidden;
      border: 1.5px solid rgba(255, 255, 255, 0.22);
      position: relative;
      background: #08090D;
      backdrop-filter: blur(14px);
    }
    .mosaic-card img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }
    .mosaic-stack { display: flex; flex-direction: column; gap: 14px; }

    /* ============================================================
       SECTION 6: FINAL CTA (WARM IVORY #F3EFE7 + SOLAR GOLD)
       ============================================================ */
    .final-cta-section {
      background: var(--warm-ivory);
      color: var(--text-dark);
      padding: 120px 24px;
      text-align: center;
      position: relative;
    }
    .final-cta-section h2 {
      font-size: clamp(2.4rem, 5vw, 4rem);
      line-height: 1.05;
      margin-bottom: 20px;
    }

    /* Footer */
    footer {
      background: var(--cosmic-black);
      color: var(--text-muted-light);
      padding: 48px 24px;
      text-align: center;
      font-size: 13px;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }
    footer a { color: var(--warm-ivory); text-decoration: none; margin: 0 12px; }
    footer a:hover { color: var(--solar-gold); }
  </style>
</head>
<body>

  <!-- Floating Liquid Frosted Glass Navbar with Toto Avatar & Clean Brand -->
  <nav class="liquid-glass-dark">
    <a href="#sequence-stage" class="nav-brand">
      <img src="/toto-mascot.jpg" alt="Toto Logo" class="brand-avatar-img">
      <span class="brand-name">Toto</span>
    </a>
    <div class="nav-links">
      <a href="#sequence-stage">Home</a>
      <a href="#story">Story</a>
      <a href="#features">Features</a>
      <a href="#vaults">Vaults</a>
      <a href="#gallery">Gallery</a>
      <a href="/soc">Live SOC</a>
    </div>
    <div class="nav-ctas">
      <a href="/toto" target="_blank" class="btn btn-primary btn-sm">Meet Toto</a>
      <a href="/mobile" class="btn btn-secondary btn-sm">PWA App</a>
      <a href="/api/download/android-agent" class="btn btn-secondary btn-sm">Download Agent</a>
    </div>
  </nav>

  <!-- HERO SCROLL TRACK (FOR SMOOTH 358-FRAME SCRUBBING) -->
  <div id="hero-scroll-track" class="hero-scroll-track">
    <section id="sequence-stage" class="sequence-section">
      <canvas id="hero-canvas"></canvas>
      <div class="canvas-vignette"></div>

      <!-- Apple-style Progressive Narrative Overlays (Fade in/out across the 358 frames) -->
      <div id="hero-overlay-1" class="hero-overlay-card" style="opacity: 1; transform: translate(-50%, 0);">
        <span class="hero-tag">On-Device AI Cyber Guardian</span>
        <h1 class="hero-title">Meet Toto</h1>
        <p class="hero-desc">Your calm, vigilant companion living entirely inside your phone hardware.</p>
        <div class="scroll-prompt">
          <span class="scroll-dot"></span>
          <span>Scroll down to scrub animation</span>
        </div>
      </div>

      <div id="hero-overlay-2" class="hero-overlay-card" style="opacity: 0; transform: translate(-50%, 14px);">
        <span class="hero-tag">Zero-Permission Architecture</span>
        <h2 class="hero-title">Zero Bank Logins. Zero Cloud APIs.</h2>
        <p class="hero-desc">Operates 100% on-device. Never asks for your passwords, bank credentials, or private email tokens.</p>
      </div>

      <div id="hero-overlay-3" class="hero-overlay-card" style="opacity: 0; transform: translate(-50%, 14px);">
        <span class="hero-tag">Formally Verified Defense</span>
        <h2 class="hero-title">CaMeL Dual-Agent Security</h2>
        <p class="hero-desc">Dorothy Denning lattice mathematics defusing prompt injections and panic scams in real-time.</p>
      </div>

      <div id="hero-overlay-4" class="hero-overlay-card" style="opacity: 0; transform: translate(-50%, 14px); pointer-events: auto;">
        <span class="hero-tag">A Little Magic, A Safer Phone</span>
        <h2 class="hero-title">Ready for Your Phone</h2>
        <p class="hero-desc">Talk directly with Toto through live voice AI, run the live SOC simulator, or install the native agent.</p>
        <div class="hero-cta-group">
          <a href="/toto" target="_blank" class="btn btn-primary">Meet Toto</a>
          <a href="/api/download/android-agent" class="btn btn-secondary">Download Agent</a>
          <a href="/soc" class="btn btn-secondary">Live SOC</a>
        </div>
      </div>
    </section>
  </div>

  <!-- SECTION 2: STORY (WARM IVORY #F3EFE7) -->
  <section id="story" class="story-section">
    <div class="section-inner story-grid">
      <div class="reveal-block">
        <span class="eyebrow-dark">Our Story</span>
        <h2>Meet <span style="color:#B47824;">Toto</span></h2>
        <p>
          Everyday smartphone users don't lose savings to complex exploits—they lose them to psychological panic scams: fake power cutoffs, courier threats, and impulsive UPI transfers.
        </p>
        <p>
          Because banks forbid third-party APIs and users refuse to hand over passwords, Toto operates as a <strong>Zero-Permission Guardian</strong>—passively protecting your notification bar and deep-links on-device.
        </p>
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
          <a href="/toto" target="_blank" class="btn btn-primary">Meet Toto</a>
          <a href="/soc" class="btn btn-secondary">Explore Architecture</a>
        </div>
      </div>

      <div class="product-video-mockup reveal-block">
        <video
          id="saas-demo-video"
          src="/product-demo.mp4"
          autoplay
          loop
          muted
          playsinline
          controls
          preload="metadata"
          class="saas-video-player"
        ></video>
      </div>
    </div>
  </section>

  <!-- SECTION 3: FEATURES (MOONLIGHT BLUE #DCE8F2 + LINEAR CARDS) -->
  <section id="features" class="features-section">
    <div class="section-inner">
      <div class="sec-center-head reveal-block">
        <span class="eyebrow-dark">What Toto Does</span>
        <h2>Four Layers of Liquid Defense</h2>
        <p>Built on the CaMeL Dual-Agent research paper and Denning's formal Information Flow Control lattice.</p>
      </div>

      <!-- Linear Expandable Dialog Cards from 21st.dev -->
      <div id="linear-cards-mount" class="linear-cards-row reveal-block"></div>
      <div id="linear-dialog-portal" class="linear-dialog-backdrop" role="dialog" aria-modal="true"></div>
    </div>
  </section>

  <!-- SECTION 4: HARDWARE ENCLAVE VAULTS (OBSIDIAN #0C0D12 + 3D FROSTED GLASS FOLDERS) -->
  <section id="vaults" class="vaults-section">
    <div class="section-inner">
      <div class="sec-center-head reveal-block">
        <span class="eyebrow-dark" style="color:var(--solar-gold);">Liquid Hardware Enclaves</span>
        <h2 style="font-family:'Playfair Display',serif; font-size: clamp(2.1rem, 4vw, 3rem); color: var(--warm-ivory); margin-bottom: 12px;">Zero-Knowledge Vaults</h2>
        <p style="color: var(--text-muted-light); max-width: 640px; margin: 0 auto 36px; font-size: 15px;">
          Interactive on-device quarantine vaults. Hover to lean the frosted glass, click to fan out sealed enclave files, or press <strong>+</strong> to drop a live quarantined payload.
        </p>
      </div>

      <!-- 3D Frosted Glass Folder Cards from 21st.dev -->
      <div id="glass-folders-mount" class="reveal-block" style="display:flex; flex-wrap:wrap; justify-content:center; align-items:flex-end; gap:38px; padding: 18px 0 28px;"></div>
    </div>
  </section>

  <!-- SECTION 5: GALLERY (MIDNIGHT CHARCOAL #171923 -> COSMIC #08090D) -->
  <section id="gallery" class="gallery-section">
    <div class="section-inner gallery-layout">
      <div class="reveal-block">
        <span class="eyebrow-dark" style="color: var(--solar-gold);">Gallery</span>
        <h2 style="font-size: clamp(2.1rem, 4vw, 3.1rem); line-height: 1.08; margin-bottom: 16px;">
          Moments Across the <span class="gold-accent">Universe</span>
        </h2>
        <p style="color: var(--text-muted-light); margin-bottom: 26px;">
          Captured directly from Toto's 358-frame Martian sentinel journey—where calm cosmic design meets rigorous formal verification.
        </p>
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
          <a href="/toto" target="_blank" class="btn btn-primary">Meet Toto</a>
          <a href="/soc" class="btn btn-secondary">Defense Benchmarks</a>
        </div>
      </div>

      <div class="gallery-mosaic reveal-block">
        <div class="mosaic-card" style="height: 390px;">
          <img src="/frames/frame_0090.webp" alt="Toto Martian Orbit" loading="lazy">
        </div>
        <div class="mosaic-stack" style="height: 390px;">
          <div class="mosaic-card">
            <img src="/frames/frame_0210.webp" alt="Toto Asteroid Drift" loading="lazy">
          </div>
          <div class="mosaic-card">
            <img src="/frames/frame_0340.webp" alt="Toto Hero Watch" loading="lazy">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 6: FINAL CTA (WARM IVORY #F3EFE7 + SOLAR GOLD) -->
  <section class="final-cta-section">
    <div class="section-inner reveal-block">
      <span class="eyebrow-dark">Ready for Your Phone</span>
      <h2>Your Next Chapter <span style="color:#B47824;">Starts Safe.</span></h2>
      <p style="color: var(--text-muted-dark); max-width: 580px; margin: 0 auto 32px; font-size: 16.5px;">
        Talk directly with Toto through live voice AI, download the native Kotlin Android Agent, install the standalone PWA, or explore the live SOC simulator.
      </p>
      <div style="display: flex; flex-wrap: wrap; gap: 12px; justify-content: center;">
        <a href="/toto" target="_blank" class="btn btn-primary" style="padding: 13px 28px;">Meet Toto</a>
        <a href="/api/download/android-agent" class="btn btn-secondary" style="padding: 13px 28px;">Download Android Agent</a>
        <a href="/mobile" class="btn btn-secondary" style="padding: 13px 28px;">Install PWA</a>
      </div>
    </div>
  </section>

  <!-- FOOTER -->
  <footer>
    <div style="margin-bottom: 12px; color: var(--warm-ivory); font-family: 'Playfair Display', serif; font-size: 17px;">
      Toto <span class="gold-accent">Sentinel</span>
    </div>
    <div style="margin-bottom: 14px;">
      <a href="#sequence-stage">Home</a>
      <a href="/toto" target="_blank">Meet Toto</a>
      <a href="#story">Story</a>
      <a href="#features">Features</a>
      <a href="#vaults">Vaults</a>
      <a href="/soc">Live SOC</a>
      <a href="/mobile">Mobile PWA</a>
    </div>
    <div style="opacity: 0.72;">
      Made by <strong>Md Ibrahim</strong> (CU23BCA0035A) &bull; Verified CaMeL &amp; Dorothy Denning IFC Architecture &bull; &copy; 2026 Toto Security
    </div>
  </footer>

  <script>
    // 1. High-Performance Frame-Sequence Renderer (358 WebP Frames from /frames)
    const canvas = document.getElementById('hero-canvas');
    const ctx = canvas ? canvas.getContext('2d') : null;
    const frameCount = 358;
    const images = new Array(frameCount);
    let currentFrame = 0;
    let lastDrawnImg = null;

    function resizeCanvas() {
      if (!canvas) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(window.innerWidth * dpr);
      canvas.height = Math.round(window.innerHeight * dpr);
      canvas.style.width = window.innerWidth + 'px';
      canvas.style.height = window.innerHeight + 'px';
      renderFrame(currentFrame);
    }
    window.addEventListener('resize', resizeCanvas);

    function drawCover(img) {
      if (!img || !img.complete || !img.naturalWidth || !ctx) return;
      lastDrawnImg = img;
      const cw = canvas.width, ch = canvas.height;
      const iw = img.naturalWidth, ih = img.naturalHeight;
      const scale = Math.max(cw / iw, ch / ih);
      const nw = iw * scale, nh = ih * scale;
      const x = (cw - nw) / 2, y = (ch - nh) / 2;
      ctx.clearRect(0, 0, cw, ch);
      ctx.drawImage(img, x, y, nw, nh);
    }

    function renderFrame(index) {
      const idx = Math.max(0, Math.min(frameCount - 1, Math.round(index)));
      currentFrame = idx;
      const img = images[idx];
      if (img && img.complete && img.naturalWidth > 0) {
        drawCover(img);
        return;
      }
      
      // If exact frame not loaded yet, search outward for nearest loaded frame
      for (let offset = 1; offset < frameCount; offset++) {
        const prev = images[idx - offset];
        if (prev && prev.complete && prev.naturalWidth > 0) {
          drawCover(prev);
          return;
        }
        const next = images[idx + offset];
        if (next && next.complete && next.naturalWidth > 0) {
          drawCover(next);
          return;
        }
      }

      // If nothing found in search, maintain last rendered frame
      if (lastDrawnImg) {
        drawCover(lastDrawnImg);
      }
    }

    // Step 1: Immediately fetch Frame 1 and draw it
    const frameOne = new Image();
    frameOne.src = '/frames/frame_0001.webp';
    frameOne.onload = () => {
      images[0] = frameOne;
      drawCover(frameOne);
    };

    // Step 2: Preload initial 24 frames immediately in parallel for instant response
    for (let i = 1; i <= Math.min(24, frameCount); i++) {
      if (i === 1) continue;
      const img = new Image();
      img.src = `/frames/frame_${String(i).padStart(4, '0')}.webp`;
      img.onload = () => {
        images[i - 1] = img;
        if (currentFrame === (i - 1)) {
          renderFrame(currentFrame);
        }
      };
      images[i - 1] = img;
    }

    // Step 3: Preload keyframes every 6th frame across the entire 358 frames
    for (let i = 25; i <= frameCount; i += 6) {
      const img = new Image();
      img.src = `/frames/frame_${String(i).padStart(4, '0')}.webp`;
      img.onload = () => {
        images[i - 1] = img;
      };
      images[i - 1] = img;
    }

    // Step 4: Stream in all remaining frames progressively in chunks
    let streamIdx = 1;
    function streamNextChunk() {
      let loadedInChunk = 0;
      while (streamIdx <= frameCount && loadedInChunk < 10) {
        if (!images[streamIdx - 1]) {
          const idx = streamIdx;
          const img = new Image();
          img.src = `/frames/frame_${String(idx).padStart(4, '0')}.webp`;
          img.onload = () => {
            images[idx - 1] = img;
            if (currentFrame === (idx - 1)) {
              renderFrame(currentFrame);
            }
          };
          images[idx - 1] = img;
          loadedInChunk++;
        }
        streamIdx++;
      }
      if (streamIdx <= frameCount) {
        setTimeout(streamNextChunk, 25);
      }
    }
    setTimeout(streamNextChunk, 80);

    // Step 5: Apple-style Progressive Narrative Overlays
    function updateOverlays(progress) {
      const card1 = document.getElementById('hero-overlay-1');
      const card2 = document.getElementById('hero-overlay-2');
      const card3 = document.getElementById('hero-overlay-3');
      const card4 = document.getElementById('hero-overlay-4');

      function getOpacity(p, start, end, fadeInLen = 0.05, fadeOutLen = 0.05) {
        if (p < start || p > end) return 0;
        if (p < start + fadeInLen) return (p - start) / fadeInLen;
        if (p > end - fadeOutLen) return (end - p) / fadeOutLen;
        return 1;
      }

      function setCardState(el, opacity) {
        if (!el) return;
        el.style.opacity = opacity.toFixed(3);
        // Cinematic text animation: vertical slide + subtle blur focus
        const ty = (1 - opacity) * 22;
        const blur = (1 - opacity) * 5;
        el.style.transform = `translate(-50%, ${ty.toFixed(1)}px)`;
        el.style.filter = blur > 0.1 ? `blur(${blur.toFixed(1)}px)` : 'none';
        el.style.pointerEvents = opacity > 0.6 ? 'auto' : 'none';
      }

      setCardState(card1, getOpacity(progress, -0.05, 0.22, 0.04, 0.05));
      setCardState(card2, getOpacity(progress, 0.26, 0.49, 0.05, 0.05));
      setCardState(card3, getOpacity(progress, 0.53, 0.76, 0.05, 0.05));
      setCardState(card4, getOpacity(progress, 0.80, 1.05, 0.05, 0.04));
    }

    // Step 6: Silky Smooth Native Scroll Scrubbing
    let isTicking = false;
    function updateHeroScroll() {
      const track = document.getElementById('hero-scroll-track');
      if (!track) return;
      const rect = track.getBoundingClientRect();
      const scrollableDist = track.offsetHeight - window.innerHeight;
      if (scrollableDist <= 0) return;
      const scrolled = -rect.top;
      const progress = Math.max(0, Math.min(1, scrolled / scrollableDist));
      const targetFrame = Math.min(frameCount - 1, Math.floor(progress * frameCount));
      
      renderFrame(targetFrame);
      updateOverlays(progress);
    }

    window.addEventListener('scroll', () => {
      if (!isTicking) {
        requestAnimationFrame(() => {
          updateHeroScroll();
          isTicking = false;
        });
        isTicking = true;
      }
    }, { passive: true });

    resizeCanvas();
    updateHeroScroll();

    // 4. Reveal Animations
    gsap.utils.toArray('.reveal-block').forEach(el => {
      gsap.from(el, {
        scrollTrigger: { trigger: el, start: 'top 84%' },
        y: 36,
        opacity: 0,
        duration: 0.75,
        ease: 'power3.out'
      });
    });

    // 5. Interactive 3D Glass Folder Cards
    (function mountGlassFolders() {
      const mount = document.getElementById('glass-folders-mount');
      if (!mount) return;
      const GF_CSS = `
.gf-root {
  --gf-px: 0; --gf-py: 0;
  --gf-ease: cubic-bezier(.2, .8, .2, 1);
  --gf-spring: cubic-bezier(.34, 1.36, .5, 1);
  --gf-hinge: 0deg; --gf-lift: 42px; --gf-spread: 0px; --gf-fan: 0deg; --gf-stack: 15px;
  --gf-ink: #f5f5f7; --gf-ink-soft: rgba(245, 245, 247, .58);
  position: relative; display: inline-block; flex: none; vertical-align: top;
  isolation: isolate;
}
.gf-root[data-tone="dark"] { --gf-ink: #f5f5f7; --gf-ink-soft: rgba(245, 245, 247, .58); }
.gf-root:hover, .gf-root:focus-within { --gf-hinge: -11deg; --gf-lift: -34px; --gf-spread: 8px; --gf-fan: 1.4deg; --gf-stack: 10px; }
.gf-root[data-open] { --gf-hinge: -24deg; --gf-lift: -96px; --gf-spread: 40px; --gf-fan: 5deg; --gf-stack: 30px; }
.gf-stage { position: absolute; left: 0; top: 0; width: 340px; height: 272px; transform-origin: 0 0; }
.gf-tilt { position: absolute; inset: 0; transform: perspective(1400px) rotateX(calc(var(--gf-py) * -4deg)) rotateY(calc(var(--gf-px) * 5deg)); transition: transform .9s var(--gf-ease); }
.gf-shadow { position: absolute; left: 18px; right: 18px; bottom: -6px; height: 60px; border-radius: 40px; background: rgba(0, 0, 0, .65); filter: blur(24px); transform: translateX(calc(var(--gf-px) * -8px)); transition: transform .9s var(--gf-ease), opacity .9s var(--gf-ease); }
.gf-back { position: absolute; inset: 0; overflow: hidden; background: linear-gradient(180deg, #2a2a2e 0%, #121214 100%); }
.gf-art { position: absolute; left: -12px; top: -12px; max-width: none; object-fit: cover; transform: translate(calc(var(--gf-px) * -7px), calc(var(--gf-py) * -6px)) scale(1.02); transition: transform 1.1s var(--gf-ease), opacity 1.2s var(--gf-ease); }
.gf-back-sheen { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(255,255,255,.22) 0%, rgba(255,255,255,0) 22%), radial-gradient(120% 80% at 80% 0%, rgba(255,255,255,.16), rgba(255,255,255,0) 60%); pointer-events: none; }
.gf-rim { position: absolute; left: 0; top: 0; overflow: visible; pointer-events: none; fill: none; }
.gf-back-rim { width: 340px; height: 272px; }
.gf-back-rim path { stroke: rgba(255, 255, 255, .35); stroke-width: 1; }
.gf-files { position: absolute; inset: 0; z-index: 5; pointer-events: none; clip-path: inset(-400px -400px 10px -400px); }
.gf-sheet { all: unset; box-sizing: border-box; position: absolute; left: 34px; top: 96px; width: 272px; height: 184px; border-radius: 16px; overflow: hidden; cursor: pointer; pointer-events: auto; background: linear-gradient(180deg, #2c2c30 0%, #1c1c1f 100%); box-shadow: inset 0 1px 0 rgba(255,255,255,.14), 0 0 0 .5px rgba(255,255,255,.08), 0 12px 28px -8px rgba(0,0,0,.7); transform-origin: 50% 100%; transform: translate(calc(var(--gf-jx) + var(--gf-slot) * var(--gf-spread)), calc(var(--gf-lift) + var(--gf-depth) * var(--gf-stack) * -1)) rotate(calc(var(--gf-jr) + var(--gf-slot) * var(--gf-fan))); transition: transform .75s var(--gf-spring) calc(var(--gf-depth) * 40ms), box-shadow .4s var(--gf-ease); }
.gf-sheet-head { position: absolute; left: 14px; right: 14px; top: 11px; z-index: 1; display: flex; align-items: baseline; justify-content: space-between; gap: 10px; white-space: nowrap; }
.gf-sheet-name { font-size: 12.5px; font-weight: 600; color: #fafafa; }
.gf-sheet-meta { font-family: 'JetBrains Mono', monospace; font-size: 10px; color: rgba(250,250,250,.66); }
.gf-lines { position: absolute; left: 14px; right: 14px; top: 40px; display: flex; flex-direction: column; gap: 9px; }
.gf-lines i { display: block; height: 5px; border-radius: 3px; background: rgba(255,255,255,.1); }
.gf-lines i:first-child { height: 9px; margin-bottom: 4px; background: rgba(255,255,255,.18); }
.gf-front { position: absolute; left: 0; top: 74px; width: 340px; height: 198px; z-index: 10; -webkit-backdrop-filter: blur(24px) saturate(1.6); backdrop-filter: blur(24px) saturate(1.6); transform-origin: 50% 100%; transform: perspective(760px) rotateX(var(--gf-hinge)); transition: transform .8s var(--gf-spring); }
.gf-tint { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(25,26,34,.35) 0%, rgba(14,15,20,.72) 46%, rgba(8,8,12,.96) 100%); }
.gf-spec { position: absolute; inset: 0; background: radial-gradient(260px 200px at calc(50% + var(--gf-px) * 46%) calc(30% + var(--gf-py) * 40%), rgba(255,255,255,.35), rgba(255,255,255,0) 70%); pointer-events: none; }
.gf-front-rim { width: 340px; height: 198px; }
.gf-front-rim path { stroke: rgba(255,255,255,.45); stroke-width: 1.8; }
.gf-hit { all: unset; position: absolute; inset: 0; z-index: 1; cursor: pointer; }
.gf-label { position: absolute; left: 28px; bottom: 32px; z-index: 2; display: flex; flex-direction: column; gap: 4px; pointer-events: none; color: var(--gf-ink); }
.gf-title { font-size: 18px; font-weight: 600; letter-spacing: -.012em; color: #fff; }
.gf-meta { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: var(--gf-ink-soft); }
.gf-key { all: unset; box-sizing: border-box; position: absolute; right: 22px; bottom: 22px; z-index: 12; width: 54px; height: 54px; border-radius: 17px; display: grid; place-items: center; cursor: pointer; color: #111113; background: radial-gradient(120% 90% at 50% 0%, #ffffff 0%, #ececee 55%, #d2d2d6 100%); box-shadow: inset 0 1px 0 rgba(255,255,255,.8), 0 12px 22px -6px rgba(0,0,0,.6); transition: transform .35s var(--gf-spring); }
.gf-key:hover { transform: translateY(-2px) scale(1.05); }
`;
      const st = document.createElement('style');
      st.textContent = GF_CSS;
      document.head.appendChild(st);

      const BACK_PATH = "M0 56A22 22 0 0 1 22 34L146 34C170 34 172 0 198 0L318 0A22 22 0 0 1 340 22L340 250A22 22 0 0 1 318 272L22 272A22 22 0 0 1 0 250Z";
      const FRONT_PATH = "M0 22A22 22 0 0 1 22 0L118 0C144 0 146 32 172 32L318 32A22 22 0 0 1 340 54L340 176A22 22 0 0 1 318 198L22 198A22 22 0 0 1 0 176Z";

      const configs = [
        {
          label: "Q-LLM Quarantine",
          tone: "dark",
          grad: "linear-gradient(135deg, #1f1418 0%, #3e1e24 28%, #8a2528 54%, #182844 82%, #426992 100%)",
          files: [
            { name: "VK-POWER-DEPT.sms", meta: "95% Stress · 6ms" },
            { name: "Linguistic X-Ray", meta: "Q-LLM Isolated" },
            { name: "upi_pay_filter.json", meta: "Blocked Intent" }
          ]
        },
        {
          label: "Denning IFC Proofs",
          tone: "dark",
          grad: "linear-gradient(135deg, #120c18 0%, #3e2850 32%, #8f6c9c 62%, #eab08a 100%)",
          files: [
            { name: "CaMeL Lattice Proof", meta: "7/7 Verified" },
            { name: "SHA-256 Enclave Log", meta: "Tamper-Evident" },
            { name: "Abstract_Ibrahim.pdf", meta: "CU23BCA0035A" }
          ]
        },
        {
          label: "Toto Shield Vault",
          tone: "dark",
          grad: "linear-gradient(135deg, #07090c 0%, #16252c 34%, #a3201a 68%, #ff8a5c 100%)",
          files: [
            { name: "10s Cool-Down UI", meta: "Overlay Active" },
            { name: "OTP Mask Rules", meta: "Kotlin · 4 KB" },
            { name: "Zero_API_Manifest", meta: "$0.00 On-Device" }
          ]
        }
      ];

      configs.forEach(cfg => {
        const root = document.createElement('div');
        root.className = 'gf-root';
        root.dataset.tone = cfg.tone;
        root.style.width = '340px';
        root.style.height = '326px';

        const renderFolder = () => {
          const vis = cfg.files.slice(-4);
          const sheetsHtml = vis.map((f, idx) => {
            const slot = vis.length <= 1 ? 0 : (idx / (vis.length - 1)) * 2 - 1;
            const depth = vis.length - 1 - idx;
            const jx = ((idx % 2 === 0 ? 1 : -1) * 3.5).toFixed(1) + 'px';
            const jr = ((idx % 2 === 0 ? -1 : 1) * 1.4).toFixed(1) + 'deg';
            return `<button type="button" class="gf-sheet" style="--gf-slot:${slot};--gf-depth:${depth};--gf-jx:${jx};--gf-jr:${jr};z-index:${idx+1}">
              <span class="gf-lines"><i style="width:86%"></i><i style="width:92%"></i><i style="width:64%"></i><i style="width:84%"></i></span>
              <span class="gf-sheet-head"><span class="gf-sheet-name">${f.name}</span><span class="gf-sheet-meta">${f.meta}</span></span>
            </button>`;
          }).join('');

          root.innerHTML = `
            <div class="gf-stage" style="transform:translateY(54px)">
              <div class="gf-tilt">
                <div class="gf-shadow"></div>
                <div class="gf-back" style="clip-path:path('${BACK_PATH}')">
                  <div class="gf-art" style="width:364px;height:296px;background:${cfg.grad}"></div>
                  <div class="gf-back-sheen"></div>
                </div>
                <svg class="gf-rim gf-back-rim" viewBox="0 0 340 272"><path d="${BACK_PATH}"/></svg>
                <div class="gf-files">${sheetsHtml}</div>
                <div class="gf-front" style="clip-path:path('${FRONT_PATH}')">
                  <div class="gf-tint"></div>
                  <div class="gf-spec"></div>
                  <svg class="gf-rim gf-front-rim" viewBox="0 0 340 198"><path d="${FRONT_PATH}"/></svg>
                  <button type="button" class="gf-hit" aria-label="Toggle ${cfg.label}"></button>
                  <div class="gf-label">
                    <span class="gf-title">${cfg.label}</span>
                    <span class="gf-meta">${cfg.files.length} items · Click to fan</span>
                  </div>
                </div>
                <button type="button" class="gf-key" aria-label="Add quarantined file">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>
                </button>
              </div>
            </div>`;

          root.querySelector('.gf-hit').addEventListener('click', () => {
            if (root.hasAttribute('data-open')) root.removeAttribute('data-open');
            else root.setAttribute('data-open', 'true');
          });
          root.querySelector('.gf-key').addEventListener('click', (e) => {
            e.stopPropagation();
            cfg.files.push({ name: "Payload_" + (cfg.files.length + 1) + ".log", meta: "Sealed · 6ms" });
            renderFolder();
          });
        };

        renderFolder();
        root.addEventListener('pointermove', e => {
          const r = root.getBoundingClientRect();
          root.style.setProperty('--gf-px', (((e.clientX - r.left) / r.width) * 2 - 1).toFixed(3));
          root.style.setProperty('--gf-py', (((e.clientY - r.top) / r.height) * 2 - 1).toFixed(3));
        });
        root.addEventListener('pointerleave', () => {
          root.style.setProperty('--gf-px', '0');
          root.style.setProperty('--gf-py', '0');
        });
        mount.appendChild(root);
      });
    })();

    // 6. Linear Expandable Dialog Cards
    (function mountLinearCards() {
      const mount = document.getElementById('linear-cards-mount');
      const portal = document.getElementById('linear-dialog-portal');
      if (!mount || !portal) return;

      const items = [
        {
          id: 1,
          src: '/frames/frame_0055.webp',
          title: 'Q-LLM Quarantine',
          description: 'Ingests raw SMS, WhatsApp notification banners, and PDFs inside an isolated TrustLevel.QUARANTINED sandbox with zero tool or payment permissions—preventing indirect prompt injection before P-LLM ever plans an action.',
          tags: ['TrustLevel.QUARANTINED', 'Zero Tool Access', '0.006s Latency', 'Passive Hook']
        },
        {
          id: 2,
          src: '/frames/frame_0145.webp',
          title: '10s Cognitive Cool-Down',
          description: 'Interrupts artificial urgency, fake power-cut notices, and digital arrest threats with a floating 10-second Cognitive Cool-Down overlay and Linguistic Manipulation X-Ray Heatmap before impulsive taps occur.',
          tags: ['95% Stress Detected', '10s Overlay', 'Linguistic X-Ray', 'Groq + OpenRouter']
        },
        {
          id: 3,
          src: '/frames/frame_0235.webp',
          title: 'UPI Deep-Link Guard',
          description: 'Intercepts unverified upi://pay intents and merchant payment links before PhonePe, Google Pay, or Paytm can launch, neutralizing call-pressure money transfers in real time.',
          tags: ['upi://pay Filter', 'Intent Firewall', 'Zero Bank Logins', 'On-Device']
        },
        {
          id: 4,
          src: '/frames/frame_0330.webp',
          title: 'SHA-256 & Denning Lattice',
          description: 'Masks sensitive 6-digit OTPs from notification previews for 60 seconds and mathematically enforces Dorothy Denning Information Flow Control lattice, sealing every audit event in a SHA-256 hash chain.',
          tags: ['Denning IFC Lattice', 'SHA-256 Enclave', '7/7 CaMeL Verified', '$0.00 Cost']
        }
      ];

      function openDialog(item) {
        portal.innerHTML = `
          <div class="linear-dialog-content">
            <img src="${item.src}" alt="${item.title}" class="linear-dialog-hero" />
            <div class="linear-dialog-body">
              <div class="linear-dialog-title">${item.title}</div>
              <p class="linear-dialog-desc">${item.description}</p>
              <div class="linear-dialog-tags">
                ${item.tags.map(t => `<span class="linear-dialog-tag">${t}</span>`).join('')}
              </div>
            </div>
            <button type="button" class="linear-dialog-close" aria-label="Close dialog">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6L6 18M6 6l12 12"/></svg>
            </button>
          </div>`;
        portal.classList.add('open');
        document.body.style.overflow = 'hidden';
        portal.querySelector('.linear-dialog-close').addEventListener('click', closeDialog);
      }

      function closeDialog() {
        portal.classList.remove('open');
        document.body.style.overflow = '';
      }

      portal.addEventListener('click', (e) => {
        if (e.target === portal) closeDialog();
      });
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && portal.classList.contains('open')) closeDialog();
      });

      items.forEach(item => {
        const card = document.createElement('div');
        card.className = 'linear-card-trigger';
        card.setAttribute('role', 'button');
        card.setAttribute('tabindex', '0');
        card.innerHTML = `
          <img src="${item.src}" alt="${item.title}" class="linear-card-img" loading="lazy" />
          <div class="linear-card-foot">
            <div class="linear-card-title">${item.title}</div>
            <button type="button" class="linear-card-plus" aria-label="Expand ${item.title}">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>
            </button>
          </div>`;
        card.addEventListener('click', () => openDialog(item));
        card.addEventListener('keydown', (e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            openDialog(item);
          }
        });
        mount.appendChild(card);
      });
    })();
  </script>
</body>
</html>
"""
