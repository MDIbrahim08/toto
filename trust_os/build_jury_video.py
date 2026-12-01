"""
build_jury_video.py
===================
Generates a crisp, 30-second (1280x720 @ 30fps) Apple / Higgsfield-style Motion Graphics
Jury Demo Video (`TrustOS_Jury_Demo.mp4`) modeled directly on the reference reels:
  - Persistent 4-stage bottom progress bar: [ Problem | Use case | Benefits | Outro ]
  - Exact Riviera Blue (#183451), Terracotta (#A9501C), Soft Ivory (#F3ECDE), Sand Linen (#D4AF83)
  - Kinetic dot-to-headline intro -> rapid scam card collage -> UI cursor click -> dotted globe -> Toto Outro
  - Synced edge-tts voiceover + synthesized UI click/whoosh/chime SFX + ffmpeg H.264 encode
"""

import asyncio
import math
import os
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "jury_video_build")
FRAMES_DIR = os.path.join(OUT_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

W, H = 1280, 720
FPS = 30
DURATION = 30.0
TOTAL_FRAMES = int(FPS * DURATION)

# Exact Riviera & Terracotta Palette
RIVIERA = (24, 52, 81)       # #183451
TERRACOTTA = (169, 80, 28)   # #A9501C
IVORY = (243, 236, 222)      # #F3ECDE
SAND = (212, 175, 131)       # #D4AF83
DARK_NAVY = (14, 31, 50)     # #0E1F32
CRIMSON = (200, 55, 45)
EMERALD = (24, 150, 105)

# Load Toto mascot image
TOTO_PATH = os.path.join(BASE_DIR, "backend", "trustos", "api", "toto_mascot.jpg")


def get_font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


FONT_XL = get_font(56, True)
FONT_LG = get_font(40, True)
FONT_MD = get_font(26, True)
FONT_SM = get_font(20, False)
FONT_XS = get_font(16, True)


def ease_out_cubic(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def ease_in_out(x):
    x = max(0.0, min(1.0, x))
    return 3 * x * x - 2 * x * x * x


def lerp(a, b, t):
    return a + (b - a) * t


def draw_rounded_rect(draw, box, radius, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_progress_bar(draw, t):
    """Bottom 4-stage progress bar: [ Problem | Use case | Benefits | Outro ]"""
    stages = [
        ("Problem", 0.0, 7.5),
        ("Use case", 7.5, 16.5),
        ("Benefits", 16.5, 24.5),
        ("Outro", 24.5, 30.0),
    ]
    bar_w = 880
    bar_h = 44
    start_x = (W - bar_w) // 2
    y = H - 68
    pill_w = (bar_w - 24) // 4

    for idx, (label, t0, t1) in enumerate(stages):
        px = start_x + idx * (pill_w + 8)
        # Base dark pill
        draw_rounded_rect(draw, [px, y, px + pill_w, y + bar_h], 10, fill=DARK_NAVY, outline=SAND, width=1)
        # Progress fill
        if t >= t0:
            frac = min(1.0, (t - t0) / (t1 - t0))
            fill_w = max(12, int(pill_w * frac))
            draw_rounded_rect(draw, [px, y, px + fill_w, y + bar_h], 10, fill=TERRACOTTA)
        # Label centered
        bbox = draw.textbbox((0, 0), label, font=FONT_XS)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((px + (pill_w - tw) // 2, y + (bar_h - th) // 2 - 2), label, font=FONT_XS, fill=IVORY)


def draw_cursor(draw, x, y, clicking=False):
    s = 0.85 if clicking else 1.0
    pts = [
        (x, y),
        (x, y + int(24 * s)),
        (x + int(7 * s), y + int(18 * s)),
        (x + int(14 * s), y + int(28 * s)),
        (x + int(18 * s), y + int(25 * s)),
        (x + int(11 * s), y + int(15 * s)),
        (x + int(19 * s), y + int(15 * s)),
    ]
    draw.polygon(pts, fill=IVORY, outline=DARK_NAVY)


def make_circular_toto(size):
    im = Image.open(TOTO_PATH).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    im.putalpha(mask)
    return im


TOTO_MD = make_circular_toto(130)
TOTO_LG = make_circular_toto(220)


# Collage cards for Act 1
COLLAGE_CARDS = [
    ("POWER CUT TONIGHT", "Pay Rs 120 via UPI now", -360, -140, CRIMSON),
    ("FEDEX CUSTOMS HOLD", "Parcel seized in 2 hours", 260, -150, TERRACOTTA),
    ("DIGITAL ARREST", "Aadhaar warrant issued", -320, 120, CRIMSON),
    ("OTP FORWARD TRAP", "Share 489201 to cancel", 240, 110, RIVIERA),
    ("FAKE REFUND LINK", "upi://pay?pa=scam@oksbi", -10, -185, TERRACOTTA),
]


def render_frame(idx):
    t = idx / FPS

    # ---------------- ACT 1: PROBLEM (0.0s - 7.5s) ----------------
    if t < 7.5:
        img = Image.new("RGB", (W, H), IVORY)
        draw = ImageDraw.Draw(img)

        if t < 1.3:
            # Single expanding dot -> text
            r = int(lerp(8, 22, ease_out_cubic(t / 0.8)))
            draw.ellipse([W // 2 - r, H // 2 - 40 - r, W // 2 + r, H // 2 - 40 + r], fill=RIVIERA)
        elif t < 3.4:
            # Editorial headline reveal
            p = ease_out_cubic((t - 1.3) / 0.7)
            dy = int(lerp(28, 0, p))
            msg = "Every scam starts with one tap."
            bbox = draw.textbbox((0, 0), msg, font=FONT_XL)
            tw = bbox[2] - bbox[0]
            draw.text(((W - tw) // 2, H // 2 - 70 + dy), msg, font=FONT_XL, fill=RIVIERA)
            sub = "Panic SMS. Fake UPI links. Exposed OTPs."
            sb = draw.textbbox((0, 0), sub, font=FONT_MD)
            draw.text(((W - (sb[2] - sb[0])) // 2, H // 2 + 10 + dy), sub, font=FONT_MD, fill=TERRACOTTA)
        else:
            # Rapid Multi-Card Image Collage Burst!
            hdr = "Real-world panic attacks targeting your phone"
            hb = draw.textbbox((0, 0), hdr, font=FONT_LG)
            draw.text(((W - (hb[2] - hb[0])) // 2, 58), hdr, font=FONT_LG, fill=RIVIERA)

            for i, (title, body, ox, oy, col) in enumerate(COLLAGE_CARDS):
                appear_t = 3.4 + i * 0.42
                if t >= appear_t:
                    p = ease_out_cubic((t - appear_t) / 0.45)
                    cx = int(lerp(W // 2, W // 2 + ox, p))
                    cy = int(lerp(H // 2, H // 2 - 20 + oy, p))
                    cw, ch = 290, 118
                    draw_rounded_rect(draw, [cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2], 16, fill=col, outline=SAND, width=2)
                    draw.text((cx - cw // 2 + 18, cy - ch // 2 + 20), title, font=FONT_XS, fill=SAND)
                    draw.text((cx - cw // 2 + 18, cy - ch // 2 + 54), body, font=FONT_SM, fill=IVORY)

        draw_progress_bar(draw, t)
        return img

    # ---------------- ACT 2: USE CASE (7.5s - 16.5s) ----------------
    elif t < 16.5:
        img = Image.new("RGB", (W, H), RIVIERA)
        draw = ImageDraw.Draw(img)
        lt = t - 7.5

        # Sleek Central UI Card
        card_x, card_y, card_w, card_h = 190, 90, 900, 490
        draw_rounded_rect(draw, [card_x, card_y, card_x + card_w, card_y + card_h], 26, fill=DARK_NAVY, outline=SAND, width=2)

        # Paste Toto Avatar inside UI card
        img.paste(TOTO_MD, (card_x + 38, card_y + 34), TOTO_MD)
        draw.text((card_x + 190, card_y + 46), "TrustOS  •  Toto Q-LLM Quarantine", font=FONT_MD, fill=IVORY)
        draw.text((card_x + 190, card_y + 84), "Zero-API NotificationListenerService Active", font=FONT_SM, fill=SAND)

        # Incoming Scam Banner Box
        draw_rounded_rect(draw, [card_x + 40, card_y + 185, card_x + card_w - 40, card_y + 295], 16, fill=RIVIERA, outline=CRIMSON, width=2)
        draw.text((card_x + 64, card_y + 204), "INTERCEPTED SMS • VK-POWER-DEPT", font=FONT_XS, fill=SAND)
        draw.text((card_x + 64, card_y + 236), '"URGENT: Power cut tonight 9:30 PM. Pay Rs 120 on upi://pay"', font=FONT_SM, fill=IVORY)

        # Defuse Button + Cursor Click Animation
        btn_x, btn_y, btn_w, btn_h = card_x + 40, card_y + 335, 310, 62
        clicked = lt >= 4.8
        btn_col = EMERALD if clicked else TERRACOTTA
        btn_lbl = "✓ SCAM DEFUSED & SEALED" if clicked else "Defuse & Quarantine"
        draw_rounded_rect(draw, [btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], 14, fill=btn_col)
        draw.text((btn_x + 28, btn_y + 19), btn_lbl, font=FONT_SM, fill=IVORY)

        # 10s Cognitive Cool-Down Badge appears after click
        if clicked:
            p = ease_out_cubic((lt - 4.8) / 0.5)
            bx = card_x + 380
            draw_rounded_rect(draw, [bx, btn_y, card_x + card_w - 40, btn_y + btn_h], 14, fill=RIVIERA, outline=SAND, width=1)
            draw.text((bx + 20, btn_y + 18), "10s Cognitive Cool-Down Triggered (0.006s)", font=FONT_SM, fill=SAND)

        # Animated Cursor
        if lt < 5.5:
            cp = ease_in_out((lt - 1.8) / 2.8)
            cx = int(lerp(card_x + 700, btn_x + 150, cp))
            cy = int(lerp(card_y + 430, btn_y + 30, cp))
            draw_cursor(draw, cx, cy, clicking=(4.7 <= lt <= 5.0))

        draw_progress_bar(draw, t)
        return img

    # ---------------- ACT 3: BENEFITS (16.5s - 24.5s) ----------------
    elif t < 24.5:
        img = Image.new("RGB", (W, H), IVORY)
        draw = ImageDraw.Draw(img)
        lt = t - 16.5

        # Dotted Halftone Rotating Globe in Center (exact reference style!)
        gx, gy, gr = W // 2, H // 2 - 35, 165
        rot = lt * 0.45
        for lat in range(-75, 80, 15):
            for lon in range(-180, 180, 18):
                la = math.radians(lat)
                lo = math.radians(lon) + rot
                x3 = math.cos(la) * math.sin(lo)
                y3 = math.sin(la)
                z3 = math.cos(la) * math.cos(lo)
                if z3 > 0:
                    px = int(gx + x3 * gr)
                    py = int(gy - y3 * gr)
                    dot_r = int(2 + z3 * 3.5)
                    draw.ellipse([px - dot_r, py - dot_r, px + dot_r, py + dot_r], fill=RIVIERA)

        draw.text((W // 2 - 210, 48), "On-Device Security. Zero Cost.", font=FONT_LG, fill=RIVIERA)

        # 4 Orbiting Benefit Cards
        benefits = [
            ("ZERO BANK APIS", "No passwords or OAuth", 110, 175),
            ("6MS LATENCY", "Offline CaMeL Kernel", 910, 175),
            ("DENNING LATTICE", "Formal IFC Isolation", 110, 390),
            ("$0.00 FOREVER", "Groq + OpenRouter + Local", 910, 390),
        ]
        for i, (bt, bs, bx, by) in enumerate(benefits):
            if lt >= i * 0.5:
                p = ease_out_cubic((lt - i * 0.5) / 0.45)
                yy = int(lerp(by + 30, by, p))
                draw_rounded_rect(draw, [bx, yy, bx + 260, yy + 106], 16, fill=RIVIERA, outline=TERRACOTTA, width=2)
                draw.text((bx + 20, yy + 22), bt, font=FONT_XS, fill=SAND)
                draw.text((bx + 20, yy + 52), bs, font=FONT_SM, fill=IVORY)

        draw_progress_bar(draw, t)
        return img

    # ---------------- ACT 4: OUTRO (24.5s - 30.0s) ----------------
    else:
        img = Image.new("RGB", (W, H), IVORY)
        draw = ImageDraw.Draw(img)
        lt = t - 24.5
        p = ease_out_cubic(lt / 0.7)

        # Toto Hero Reveal
        ty = int(lerp(H // 2 - 140, H // 2 - 175, p))
        img.paste(TOTO_LG, (W // 2 - 110, ty), TOTO_LG)

        title = "TrustOS  •  Toto"
        tb = draw.textbbox((0, 0), title, font=FONT_XL)
        draw.text(((W - (tb[2] - tb[0])) // 2, H // 2 + 65), title, font=FONT_XL, fill=RIVIERA)

        sub = "Download Android Agent & Mobile PWA Today  •  $0.00"
        sb = draw.textbbox((0, 0), sub, font=FONT_MD)
        draw.text(((W - (sb[2] - sb[0])) // 2, H // 2 + 135), sub, font=FONT_MD, fill=TERRACOTTA)

        draw_progress_bar(draw, t)
        return img


async def generate_voiceover(out_wav):
    import edge_tts
    script = (
        "Every scam starts with a single tap. Fake power cutoffs, courier traps, and digital arrest threats "
        "all try to panic your thumb. "
        "Meet Toto by TrustOS. With zero bank passwords and zero Gmail APIs, Toto isolates dangerous alerts "
        "inside a quarantined sandbox, and pauses impulsive payments with a ten-second Cognitive Cool-Down. "
        "Zero bank APIs, six-millisecond offline latency, and Denning's formal security lattice—for zero dollars. "
        "Download TrustOS and Toto today."
    )
    mp3_path = out_wav.replace(".wav", ".mp3")
    await edge_tts.Communicate(script, "en-US-GuyNeural", rate="+10%").save(mp3_path)
    subprocess.run(["ffmpeg", "-y", "-i", mp3_path, "-ar", "44100", "-ac", "1", out_wav], check=True)


def generate_sfx_mix(total_sec, out_sfx_wav):
    sr = 44100
    buf = np.zeros(int(sr * total_sec), dtype=np.float32)

    def add_tone(t_sec, freq0, freq1, dur, gain=0.25):
        i0 = int(t_sec * sr)
        n = int(dur * sr)
        if i0 + n >= len(buf):
            return
        tt = np.linspace(0, dur, n, False)
        freqs = np.linspace(freq0, freq1, n)
        env = np.exp(-tt * (8.0 / dur))
        sig = np.sin(2 * np.pi * freqs * tt) * env * gain
        buf[i0:i0 + n] += sig

    # Whooshes for collage cards
    for i in range(5):
        add_tone(3.4 + i * 0.42, 220, 620, 0.14, 0.14)
    # UI Click & Shield Lock
    add_tone(12.3, 900, 320, 0.06, 0.35)
    add_tone(12.45, 523, 784, 0.25, 0.22)
    # Benefit chimes
    for i in range(4):
        add_tone(16.5 + i * 0.5, 660 + i * 80, 660 + i * 80, 0.12, 0.15)
    # Outro chord chime
    add_tone(24.6, 523, 523, 0.6, 0.2)
    add_tone(24.6, 659, 659, 0.6, 0.16)

    pcm = np.clip(buf * 32767, -32767, 32767).astype(np.int16)
    with wave.open(out_sfx_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def main():
    print(f"[*] Rendering {TOTAL_FRAMES} frames (1280x720 @ {FPS}fps)...")
    for idx in range(TOTAL_FRAMES):
        out_path = os.path.join(FRAMES_DIR, f"f_{idx:04d}.png")
        if not os.path.exists(out_path):
            frame = render_frame(idx)
            frame.save(out_path, compress_level=1)
        if idx % 150 == 0:
            print(f"    rendered {idx}/{TOTAL_FRAMES}...")

    voice_wav = os.path.join(OUT_DIR, "voice.wav")
    sfx_wav = os.path.join(OUT_DIR, "sfx.wav")
    print("[*] Generating edge-tts voiceover & UI SFX...")
    asyncio.run(generate_voiceover(voice_wav))
    generate_sfx_mix(DURATION, sfx_wav)

    final_mp4 = os.path.join(BASE_DIR, "TrustOS_Jury_Demo.mp4")
    print(f"[*] Encoding final MP4 -> {final_mp4}")
    subprocess.run([
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.png"),
        "-i", voice_wav,
        "-i", sfx_wav,
        "-filter_complex", "[1:a]volume=1.3[v];[2:a]volume=0.8[s];[v][s]amix=inputs=2:duration=longest[a]",
        "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-t", str(DURATION),
        final_mp4
    ], check=True)
    print(f"[+] SUCCESS! Video saved at: {final_mp4}")


if __name__ == "__main__":
    main()

