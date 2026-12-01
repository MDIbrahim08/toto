"""
build_cartoon_explainer.py
==========================
Builds `TrustOS_Cartoon_Explainer.mp4` (36.0s, 1280x720 @ 30fps) in the
Lemo-Opuscar `midcentury-toon` / `scifi-toon` cartoon style:
  - Off-register cel fills (jittering on 12fps twos) + thick ink outlines
  - Atomic-age palette (Oatmeal Cream #F6EFE2, Coral #E25B45, Mustard #E9A94F,
    Turquoise #2B9EB3, Emerald #23966F, Warm Ink #1B1917)
  - Numbered Medallions, Round Call-outs with diagonal leader lines, Starbursts,
    Cartoon Characters (Captain Phish-Hook, Bob's Panic Thumb, Officer Toto)
  - ElevenLabs studio comedic narration + walking pizzicato bass + cartoon SFX
    (boings, slide-whistles, rubber stamps, iris shhk).
"""

import asyncio
import json
import math
import os
import subprocess
import urllib.request
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import edge_tts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "kendel_video_build", "cartoon_build")
FRAMES_DIR = os.path.join(OUT_DIR, "frames")
VOICE_DIR = os.path.join(OUT_DIR, "voice")
os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(VOICE_DIR, exist_ok=True)

TOTO_PATH = os.path.join(BASE_DIR, "backend", "trustos", "api", "toto_mascot.jpg")
FINAL_MP4 = os.path.join(BASE_DIR, "TrustOS_Cartoon_Explainer.mp4")
QA_JPG = os.path.join(BASE_DIR, "kendel_video_build", "cartoon_qa.jpg")

W, H = 1280, 720
FPS = 30
DURATION = 36.0
TOTAL_FRAMES = int(FPS * DURATION)
SR = 44100

# Lemo-Opuscar Mid-century Cartoon Palette
CREAM = (246, 239, 226)
OATMEAL = (232, 221, 203)
INK = (27, 25, 23)
CORAL = (226, 91, 69)
MUSTARD = (233, 169, 79)
TURQ = (43, 158, 179)
EMERALD = (35, 150, 111)
PLUM = (92, 62, 112)
WHITE = (253, 250, 245)


def load_env_key(name):
    val = os.environ.get(name, "").strip()
    if val:
        return val
    env_path = os.path.join(BASE_DIR, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as fh:
            for line in fh:
                if line.strip().startswith(name + "="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


ELEVEN_KEY = load_env_key("ELEVENLABS_API_KEY")
ELEVEN_VOICE = "JBFqnCBsd6RMkjVDRZzb"  # "George" warm expressive storyteller (falls back to Brian if needed)


def get_font(size, bold=True, italic=False):
    candidates = []
    if italic:
        candidates = [r"C:\Windows\Fonts\georgiai.ttf", r"C:\Windows\Fonts\timesi.ttf"]
    elif bold:
        candidates = [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
    else:
        candidates = [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_TITLE = get_font(54, bold=True)
F_SUB = get_font(32, bold=True)
F_BODY = get_font(24, bold=True)
F_CAPTION = get_font(25, bold=False)
F_ITALIC = get_font(26, italic=True)
F_SM = get_font(18, bold=True)


def make_toto(size):
    im = Image.open(TOTO_PATH).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    im.putalpha(mask)
    return im


TOTO_150 = make_toto(150)
TOTO_190 = make_toto(190)

SCRIPT = [
    (1, 0.25, 5.4, "Meet Bob at two A.M. One fake power-cut text, and Bob's panicked thumb is ready to wire his life savings!"),
    (2, 6.20, 5.4, "Other apps say: just give us your bank password and cloud access! Yeah, nice try."),
    (3, 12.20, 5.4, "Enter Toto! TrustOS traps shady messages inside an on-device Quarantine sandbox with zero tools."),
    (4, 18.20, 5.4, "When panic strikes, Toto drops a ten-second cognitive cool-down and X-rays the scammer's tricks."),
    (5, 24.20, 5.4, "And Denning's Information Flow lattice boots untrusted text before it ever touches your money."),
    (6, 30.20, 5.4, "Smart thumb. Happy wallet. Zero cloud cost. TrustOS and Toto: safety made ridiculously easy."),
]


def synth_narration():
    for idx, _st, _md, text in SCRIPT:
        mp3_path = os.path.join(VOICE_DIR, f"c_{idx:02d}.mp3")
        if os.path.exists(mp3_path) and os.path.getsize(mp3_path) > 1000:
            continue
        used_eleven = False
        if ELEVEN_KEY:
            try:
                req = urllib.request.Request(
                    f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVEN_VOICE}?output_format=mp3_44100_128",
                    data=json.dumps({
                        "text": text,
                        "model_id": "eleven_turbo_v2_5",
                        "voice_settings": {"stability": 0.40, "similarity_boost": 0.80, "style": 0.45, "use_speaker_boost": True},
                    }).encode("utf-8"),
                    headers={"xi-api-key": ELEVEN_KEY, "Content-Type": "application/json", "Accept": "audio/mpeg"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=45) as resp:
                    with open(mp3_path, "wb") as fh:
                        fh.write(resp.read())
                used_eleven = True
            except Exception as e:
                print("ElevenLabs fallback to edge-tts:", e)
        if not used_eleven:
            asyncio.run(edge_tts.Communicate(text, "en-US-GuyNeural").save(mp3_path))


def back_out(x):
    x = max(0.0, min(1.0, x))
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((x - 1.0) ** 3) + c1 * ((x - 1.0) ** 2)


def cel_jitter(t):
    """12fps on-twos cel registration offset (Lemo-Opuscar midcentury-toon §2)."""
    step = int(t * 12)
    ox = 5 + ((step * 7) % 3 - 1)
    oy = 5 + ((step * 13) % 3 - 1)
    return ox, oy


def draw_cel_box(draw, box, radius, fill_col, ox, oy, width=4):
    x0, y0, x1, y1 = box
    # Shadow plate
    draw.rounded_rectangle([x0 + ox + 4, y0 + oy + 4, x1 + ox + 4, y1 + oy + 4], radius=radius, fill=OATMEAL)
    # Off-register colour cel
    draw.rounded_rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], radius=radius, fill=fill_col)
    # Ink line
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, outline=INK, width=width)


def draw_starburst(draw, cx, cy, r_outer, r_inner, points, col, t):
    pts = []
    rot = int(t * 12) * 0.04
    for i in range(points * 2):
        ang = rot + i * math.pi / points
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    draw.polygon(pts, fill=col, outline=INK)


def draw_callout_pointer(draw, dot_x, dot_y, dx, dy, label, sublabel, p):
    """Editorial call-out dot + diagonal pointer line + italic caption (matching user's image)."""
    if p <= 0:
        return
    p = min(1.0, p)
    draw.ellipse([dot_x - 11, dot_y - 11, dot_x + 11, dot_y + 11], fill=MUSTARD, outline=INK, width=2)
    draw.ellipse([dot_x - 5, dot_y - 5, dot_x + 5, dot_y + 5], fill=WHITE)
    ex = int(dot_x + dx * p)
    ey = int(dot_y + dy * p)
    draw.line([(dot_x, dot_y), (ex, ey)], fill=INK, width=3)
    if p > 0.35:
        tx = ex + (10 if dx >= 0 else -240)
        ty = ey - 32
        draw.rounded_rectangle([tx - 8, ty - 4, tx + 295, ty + 54], radius=10, fill=WHITE, outline=INK, width=2)
        draw.text((tx + 4, ty), label, font=F_ITALIC, fill=INK)
        draw.text((tx + 6, ty + 28), sublabel, font=F_SM, fill=CORAL)


def draw_scammer_toon(draw, cx, cy, t, trapped=False):
    """Draws comic villain 'Captain Phish-Hook' with wobbly eyes & open mouth."""
    ox, oy = cel_jitter(t)
    bob = int(math.sin(t * 10) * (3 if trapped else 8))
    cy += bob
    # Hat & antenna
    draw.polygon([(cx - 55, cy - 65), (cx + 55, cy - 65), (cx + 35, cy - 115), (cx - 35, cy - 115)], fill=PLUM, outline=INK)
    draw.line([(cx, cy - 115), (cx, cy - 145)], fill=INK, width=4)
    draw.ellipse([cx - 9, cy - 160, cx + 9, cy - 142], fill=CORAL, outline=INK, width=3)
    # Bean head (off-register fill + ink)
    draw.ellipse([cx - 52 + ox, cy - 70 + oy, cx + 52 + ox, cy + 45 + oy], fill=MUSTARD)
    draw.ellipse([cx - 52, cy - 70, cx + 52, cy + 45], outline=INK, width=4)
    # Mask / goggles
    draw.rounded_rectangle([cx - 44, cy - 42, cx + 44, cy - 12], radius=10, fill=INK)
    px = int(math.sin(t * 14) * 5)
    draw.ellipse([cx - 30 + px, cy - 36, cx - 12 + px, cy - 18], fill=WHITE)
    draw.ellipse([cx + 12 + px, cy - 36, cx + 30 + px, cy - 18], fill=WHITE)
    draw.ellipse([cx - 23 + px, cy - 30, cx - 17 + px, cy - 24], fill=INK)
    draw.ellipse([cx + 19 + px, cy - 30, cx + 25 + px, cy - 24], fill=INK)
    # Animated talking mouth
    mh = 10 + int(abs(math.sin(t * 15)) * 18)
    draw.rounded_rectangle([cx - 22, cy + 4, cx + 22, cy + 4 + mh], radius=6, fill=CORAL, outline=INK, width=3)


def draw_step_header(draw, num, title, subtitle, ox, oy):
    # Medallion disc
    draw.ellipse([54 + ox, 34 + oy, 118 + ox, 98 + oy], fill=CORAL)
    draw.ellipse([54, 34, 118, 98], outline=INK, width=4)
    draw.text((74, 40), str(num), font=F_TITLE, fill=WHITE)
    # Header slab
    draw_cel_box(draw, [134, 36, 780, 98], 16, WHITE, ox, oy, width=4)
    draw.text((156, 42), title, font=F_SUB, fill=INK)
    draw.text((805, 52), subtitle, font=F_SM, fill=CORAL)


def draw_caption_bar(draw, text, ox, oy):
    draw_cel_box(draw, [140, 622, 1140, 686], 22, WHITE, ox, oy, width=4)
    bb = draw.textbbox((0, 0), text, font=F_CAPTION)
    tw = bb[2] - bb[0]
    draw.text(((W - tw) // 2, 637), text, font=F_CAPTION, fill=INK)


def seek(t):
    ox, oy = cel_jitter(t)
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)

    # Atomic floor band & horizon line
    draw.rectangle([0, 540, W, H], fill=OATMEAL)
    draw.line([(0, 540), (W, 540)], fill=INK, width=4)

    # ACT 1 (0.0 - 6.0s): THE 2 AM PANIC
    if t < 6.0:
        lt = t
        draw_step_header(draw, 1, "THE 2:00 A.M. PANIC TRAP", "ACT I • SCAM BAIT", ox, oy)
        draw_scammer_toon(draw, 250, 340, t)
        # Speech bubble from scammer
        p = back_out(lt / 0.45)
        bx = int(340 * p)
        draw_cel_box(draw, [340, 145, 340 + int(430 * p), 275], 22, CORAL, ox, oy)
        if p > 0.6:
            draw.text((365, 165), '"PAY Rs 50,000 IN 5 SECONDS', font=F_BODY, fill=WHITE)
            draw.text((365, 202), 'OR YOUR TOASTER IS ARRESTED!"', font=F_BODY, fill=MUSTARD)
            draw.text((365, 238), "upi://pay?pa=scammer@fakebank", font=F_SM, fill=WHITE)

        # Bob's Sweating Cartoon Phone & Shaking Thumb
        shake = int(math.sin(t * 35) * 6)
        draw_cel_box(draw, [830 + shake, 150, 1130 + shake, 505], 28, TURQ, ox, oy)
        draw_cel_box(draw, [855 + shake, 370, 1105 + shake, 455], 20, CORAL, ox, oy)
        draw.text((885 + shake, 398), "PANIC TAP NOW!", font=F_BODY, fill=WHITE)
        draw_callout_pointer(
            draw, 980, 370, -140, -70,
            "the thumb, 2mm from disaster",
            "95% ARTIFICIAL URGENCY",
            (lt - 1.2) / 0.6,
        )
        draw_caption_bar(draw, "2:00 AM: One fake power-cut SMS, and Bob's thumb is ready to wire his savings!", ox, oy)

    # ACT 2 (6.0 - 12.0s): WHY CLOUD APPS FAIL (SPLIT SCREEN DO / DON'T)
    elif t < 12.0:
        lt = t - 6.0
        draw.rectangle([0, 0, W // 2, 540], fill=(242, 215, 205))
        draw.rectangle([W // 2, 0, W, 540], fill=(212, 236, 226))
        draw.line([(W // 2, 0), (W // 2, 540)], fill=INK, width=5)
        draw_step_header(draw, 2, "CLOUD APPS VS. ON-DEVICE TOTO", "DO & DON'T", ox, oy)

        # Left: Shady Cloud App
        draw_cel_box(draw, [90, 150, 560, 470], 24, WHITE, ox, oy)
        draw.text((130, 175), "OTHER SECURITY APPS", font=F_SUB, fill=CORAL)
        draw.text((130, 235), "X  'Give us your Bank Password'", font=F_BODY, fill=INK)
        draw.text((130, 285), "X  'Grant Full Gmail Cloud API'", font=F_BODY, fill=INK)
        draw.text((130, 335), "X  '$19.99/mo Subscription'", font=F_BODY, fill=INK)
        if lt > 1.2:
            draw_starburst(draw, 470, 410, 68, 42, 12, CORAL, t)
            draw.text((432, 395), "NOPE!", font=F_BODY, fill=WHITE)

        # Right: TrustOS Zero-API
        draw_cel_box(draw, [710, 150, 1180, 470], 24, WHITE, ox, oy)
        draw.text((750, 175), "TRUSTOS + TOTO", font=F_SUB, fill=EMERALD)
        draw.text((750, 235), "+  Zero Bank Logins Ever", font=F_BODY, fill=INK)
        draw.text((750, 285), "+  Passive Notification Shield", font=F_BODY, fill=INK)
        draw.text((750, 335), "+  $0.00 Forever On-Device", font=F_BODY, fill=INK)
        img.paste(TOTO_150, (995, 335), TOTO_150)
        draw_caption_bar(draw, "Other apps demand your bank logins and cloud access. Toto asks for zero.", ox, oy)

    # ACT 3 (12.0 - 18.0s): ENTER TOTO & THE Q-LLM GLASS JAR
    elif t < 18.0:
        lt = t - 12.0
        draw_step_header(draw, 3, "STEP 1: THE Q-LLM QUARANTINE JAR", "ISOLATED SANDBOX", ox, oy)
        # Giant Bell Jar trapping the Scammer
        draw_cel_box(draw, [440, 140, 840, 510], 90, (218, 238, 245), ox, oy)
        draw_scammer_toon(draw, 640, 360, t, trapped=True)
        draw_cel_box(draw, [385, 480, 915, 530], 14, MUSTARD, ox, oy)
        draw.text((435, 492), "Q-LLM SANDBOX • ZERO TOOL ACCESS", font=F_BODY, fill=INK)

        # Officer Toto on Left holding the key
        ty = int(240 + math.sin(t * 6) * 8)
        draw_starburst(draw, 220, ty + 75, 115, 85, 16, MUSTARD, t)
        img.paste(TOTO_150, (145, ty), TOTO_150)

        draw_callout_pointer(
            draw, 790, 250, 110, -55,
            "the bell jar, soundproofed",
            "TrustLevel.QUARANTINED",
            (lt - 0.9) / 0.6,
        )
        draw_caption_bar(draw, "Toto traps untrusted texts inside a Quarantined LLM jar with zero tools!", ox, oy)

    # ACT 4 (18.0 - 24.0s): 10-SECOND COGNITIVE COOL-DOWN & X-RAY
    elif t < 24.0:
        lt = t - 18.0
        draw_step_header(draw, 4, "STEP 2: 10s COOL-DOWN & X-RAY", "BRAIN SHIELD", ox, oy)
        # Left: X-Ray Frame turning scam into comedy truth
        draw_cel_box(draw, [100, 145, 670, 495], 24, TURQ, ox, oy)
        draw.text((135, 172), "LINGUISTIC X-RAY VISION:", font=F_SUB, fill=WHITE)
        draw_cel_box(draw, [135, 230, 635, 310], 14, WHITE, ox, oy)
        draw.text((155, 255), 'Scammer says: "URGENT POWER CUT!"', font=F_BODY, fill=INK)
        draw_cel_box(draw, [135, 335, 635, 455], 14, MUSTARD, ox, oy)
        draw.text((155, 355), 'Toto translates: "FAKE PANIC BAIT!"', font=F_BODY, fill=INK)
        draw.text((155, 398), "Stress Score: 95% • Link Defused", font=F_SM, fill=CORAL)

        # Right: Giant 10s Cool-Down Clock
        countdown = max(1, 10 - int(lt * 1.8))
        draw_starburst(draw, 950, 320, 165, 125, 18, EMERALD, t)
        draw.ellipse([835, 205, 1065, 435], fill=WHITE, outline=INK, width=5)
        draw.text((895, 255), f"{countdown}s", font=get_font(78, True), fill=INK)
        draw.text((875, 355), "BREATHE FIRST", font=F_SM, fill=EMERALD)
        draw_callout_pointer(
            draw, 845, 240, -140, -65,
            "ten seconds to breathe",
            "COGNITIVE COOL-DOWN",
            (lt - 0.8) / 0.6,
        )
        draw_caption_bar(draw, "A 10-second cool-down freezes panic taps while X-ray exposes the trick.", ox, oy)

    # ACT 5 (24.0 - 30.0s): DENNING'S BOUNCER LATTICE BOOTS THE SCAMMER
    elif t < 30.0:
        lt = t - 24.0
        draw_step_header(draw, 5, "STEP 3: DENNING'S LATTICE BOUNCER", "FORMAL IFC PROOF", ox, oy)
        # Flow gates: Untrusted -> Lattice Wall -> P-LLM Vault
        draw_cel_box(draw, [110, 190, 410, 460], 22, CORAL, ox, oy)
        draw.text((145, 225), "UNTRUSTED SMS", font=F_SUB, fill=WHITE)
        draw.text((145, 280), "Level: QUARANTINED", font=F_BODY, fill=MUSTARD)
        draw.text((145, 330), "upi://pay Blocked!", font=F_BODY, fill=WHITE)

        # Center Bouncer Gate
        draw_cel_box(draw, [490, 150, 790, 490], 22, MUSTARD, ox, oy)
        draw.text((525, 180), "DENNING IFC", font=F_SUB, fill=INK)
        draw.text((525, 225), "LATTICE WALL", font=F_SUB, fill=CORAL)
        img.paste(TOTO_150, (565, 275), TOTO_150)
        draw.text((525, 440), "7/7 CaMeL Verified", font=F_SM, fill=INK)

        # Right Vault
        draw_cel_box(draw, [870, 190, 1170, 460], 22, EMERALD, ox, oy)
        draw.text((910, 225), "YOUR WALLET", font=F_SUB, fill=WHITE)
        draw.text((910, 285), "SHA-256 Enclave", font=F_BODY, fill=WHITE)
        draw.text((910, 335), "100% Untouched", font=F_BODY, fill=MUSTARD)
        draw_callout_pointer(
            draw, 640, 165, 120, -45,
            "the lattice, mathematically sealed",
            "NO FLOW DOWN TO TOOLS",
            (lt - 0.7) / 0.6,
        )
        draw_caption_bar(draw, "Denning's Information Flow lattice mathematically blocks untrusted actions!", ox, oy)

    # ACT 6 (30.0 - 36.0s): GRAND PAYOFF STARBURST
    else:
        lt = t - 30.0
        draw_starburst(draw, W // 2, 295, 250, 195, 24, MUSTARD, t)
        draw_cel_box(draw, [210, 115, 1110, 485], 32, WHITE, ox, oy)
        img.paste(TOTO_190, (260, 165), TOTO_190)
        draw.text((490, 165), "TrustOS  •  Toto", font=F_TITLE, fill=INK)
        draw.text((490, 238), "Your 24/7 On-Device AI Guardian", font=F_BODY, fill=CORAL)
        draw_cel_box(draw, [490, 295, 1040, 365], 18, EMERALD, ox, oy)
        draw.text((520, 315), "+ Zero Logins   + 6ms Speed   + $0.00", font=F_BODY, fill=WHITE)
        draw_cel_box(draw, [490, 385, 960, 448], 18, CORAL, ox, oy)
        draw.text((545, 402), "Download Free Android Agent", font=F_BODY, fill=WHITE)
        draw_callout_pointer(
            draw, 355, 185, -115, -55,
            "your new best friend, Toto",
            "100% ON-DEVICE • $0.00",
            (lt - 0.5) / 0.6,
        )
        draw_caption_bar(draw, "Smart thumb. Happy wallet. Zero cloud cost. TrustOS & Toto!", ox, oy)

    return img


def build_audio():
    synth_narration()
    total_samples = int(DURATION * SR)
    voice = np.zeros(total_samples, dtype=np.float32)

    for idx, start_sec, max_dur, _txt in SCRIPT:
        mp3_p = os.path.join(VOICE_DIR, f"c_{idx:02d}.mp3")
        wav_p = os.path.join(VOICE_DIR, f"c_{idx:02d}.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-i", mp3_p, "-ar", str(SR), "-ac", "1", wav_p],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        with wave.open(wav_p, "rb") as w:
            raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        dur = len(raw) / SR
        if dur > max_dur:
            tempo = min(1.28, dur / max_dur)
            fast_p = os.path.join(VOICE_DIR, f"c_{idx:02d}_f.wav")
            subprocess.run(
                ["ffmpeg", "-y", "-i", wav_p, "-filter:a", f"atempo={tempo:.4f}", "-ar", str(SR), "-ac", "1", fast_p],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            with wave.open(fast_p, "rb") as w:
                raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        s0 = int(start_sec * SR)
        s1 = min(total_samples, s0 + len(raw))
        voice[s0:s1] += raw[: s1 - s0]

    v_peak = np.max(np.abs(voice)) or 1.0
    voice = voice * (0.86 / v_peak)

    # Cool-jazz pizzicato walking bass + vibraphone chords (midcentury-toon §7)
    t_arr = np.linspace(0, DURATION, total_samples, endpoint=False, dtype=np.float32)
    bass_notes = [110.0, 130.81, 146.83, 164.81, 146.83, 130.81, 123.47, 98.0]
    music = np.zeros(total_samples, dtype=np.float32)
    beat_dur = 0.5  # 120 BPM
    for b in range(int(DURATION / beat_dur)):
        b0 = int(b * beat_dur * SR)
        bn = min(int(beat_dur * SR), total_samples - b0)
        if bn <= 0:
            break
        bt = np.linspace(0, bn / SR, bn, endpoint=False, dtype=np.float32)
        freq = bass_notes[b % len(bass_notes)]
        pluck = np.exp(-bt * 9.0) * (np.sin(2 * math.pi * freq * bt) * 0.6 + np.sin(4 * math.pi * freq * bt) * 0.25)
        music[b0:b0 + bn] += pluck * 0.22

    # Cartoon SFX (boing / slide-whistle / stamp at act boundaries)
    sfx = np.zeros(total_samples, dtype=np.float32)
    for act_t in [0.08, 6.0, 12.0, 18.0, 24.0, 30.0]:
        i0 = int(act_t * SR)
        n = min(int(0.38 * SR), total_samples - i0)
        if n > 0:
            st = np.linspace(0, n / SR, n, endpoint=False, dtype=np.float32)
            # Cartoon boing frequency wobble
            f_boing = 260 + 180 * np.sin(2 * math.pi * 16 * st) * np.exp(-st * 5)
            sfx[i0:i0 + n] += np.sin(2 * math.pi * f_boing * st) * np.exp(-st * 7.5) * 0.28

    mix = voice + music * 0.45 + sfx * 0.75
    peak = np.max(np.abs(mix)) or 1.0
    mix = (mix * (0.92 / peak) * 32767.0).astype(np.int16)
    inter = np.empty(len(mix) * 2, dtype=np.int16)
    inter[0::2] = mix
    inter[1::2] = mix
    wav_out = os.path.join(OUT_DIR, "cartoon_audio.wav")
    with wave.open(wav_out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(inter.tobytes())
    return wav_out


def main():
    print("1. Building ElevenLabs cartoon narration + cool-jazz & boing SFX...")
    wav_out = build_audio()
    print("2. Rendering 1,080 off-register midcentury-toon frames...")
    for idx in range(TOTAL_FRAMES):
        p = os.path.join(FRAMES_DIR, f"f_{idx:04d}.jpg")
        seek(idx / FPS).save(p, quality=93)

    print("3. Encoding TrustOS_Cartoon_Explainer.mp4...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", wav_out,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        FINAL_MP4,
    ], check=True)

    # 3x2 QA sheet across the 6 acts
    qa_frames = [int(t * FPS) for t in [2.5, 8.5, 14.5, 20.5, 26.5, 32.5]]
    sheet = Image.new("RGB", (W, int(H * 2 / 3)),INK)
    cw, ch = W // 3, H // 3
    for i, fi in enumerate(qa_frames):
        im = Image.open(os.path.join(FRAMES_DIR, f"f_{fi:04d}.jpg")).resize((cw, ch), Image.Resampling.LANCZOS)
        sheet.paste(im, ((i % 3) * cw, (i // 3) * ch))
    sheet.save(QA_JPG, quality=92)
    print("DONE:", FINAL_MP4, QA_JPG)


if __name__ == "__main__":
    main()

