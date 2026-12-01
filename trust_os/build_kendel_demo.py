"""
build_kendel_demo.py
====================
Builds a 52.37s (1280x720 @ 30fps) Apple-Keynote / SaaS Product Launch Video
(`TrustOS_Product_Demo.mp4`) modeled directly on the uploaded reference video
(WhatsApp_Video_2026-11-18_at_1.57.45_PM.mp4), using its EXACT music & SFX track
(`ref5_audio.wav`) and exact impact timestamps:
  0.0s - 3.5s  : "Scams are tough." + floating chaotic notification cards
  3.5s - 7.2s  : "We just made safety easy." (glowing Solar Gold accent)
  7.2s - 10.9s : Bright Warm Ivory reveal -> Toto + "Hi, I'm Toto."
  10.9s - 13.5s: "Let me show you."
  13.5s - 17.0s: UI Card 1 ("Q-LLM Scanner" + "Scan SMS" button)
  17.0s - 22.2s: UI Card 2 ("Detected Threats" list + hand cursor selection)
  22.2s - 25.4s: Glowing Pill Button ("Defuse & Quarantine") + hand click at 22.8s
  25.4s - 32.5s: "SMS and UPI protection." + stacked notification pills
  32.5s - 41.0s: "Automatic" Denning IFC Lattice & 10s Cool-Down Grid
  41.0s - 52.37s: Live Defense Showcase + Toto Outro ("TrustOS • $0.00 On-Device")
"""

import math
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "kendel_video_build")
FRAMES_DIR = os.path.join(OUT_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

REF_AUDIO = r"C:\Users\ISHAQ\.gemini\antigravity\brain\c6eb7e00-a0c2-4d1b-b759-4bcfca274dac\scratch\ref5_audio.wav"
TOTO_PATH = os.path.join(BASE_DIR, "backend", "trustos", "api", "toto_mascot.jpg")

W, H = 1280, 720
FPS = 30
DURATION = 52.366667
TOTAL_FRAMES = int(round(FPS * DURATION))

COSMIC = (8, 9, 13)
MIDNIGHT = (22, 24, 34)
IVORY = (243, 239, 231)
GOLD = (233, 169, 79)
TERRACOTTA = (169, 80, 28)
DARK_TXT = (23, 23, 23)
MUTED = (145, 150, 165)
CRIMSON = (210, 58, 48)
EMERALD = (24, 158, 108)


def get_font(size, bold=True):
    for p in [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_HERO = get_font(64, True)
F_XL = get_font(50, True)
F_LG = get_font(34, True)
F_MD = get_font(24, True)
F_SM = get_font(19, False)
F_XS = get_font(15, True)


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def lerp(a, b, p):
    return a + (b - a) * max(0.0, min(1.0, p))


def make_toto(size):
    im = Image.open(TOTO_PATH).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    im.putalpha(mask)
    return im


TOTO_SM = make_toto(76)
TOTO_MD = make_toto(130)
TOTO_LG = make_toto(180)


def glow_bg(c1, c2, cx_frac=0.5, cy_frac=0.55, radius_frac=0.55):
    yy = np.linspace(0, 1, H // 4)[:, None]
    xx = np.linspace(0, 1, W // 4)[None, :]
    d = np.sqrt((xx - cx_frac) ** 2 + (yy - cy_frac) ** 2)
    w = np.clip(1.0 - d / radius_frac, 0.0, 1.0) ** 1.8
    arr = np.zeros((H // 4, W // 4, 3), dtype=np.uint8)
    for ch in range(3):
        arr[:, :, ch] = np.clip(c1[ch] * (1.0 - w) + c2[ch] * w, 0, 255).astype(np.uint8)
    return Image.fromarray(arr).resize((W, H), Image.Resampling.BILINEAR)


BG_WARM_DARK = glow_bg(COSMIC, (90, 48, 22), 0.5, 0.72, 0.65)
BG_IVORY_GLOW = glow_bg(IVORY, (220, 232, 242), 0.35, 0.45, 0.65)
BG_GOLD_DARK = glow_bg(COSMIC, (120, 76, 28), 0.5, 0.62, 0.55)


def draw_hand(draw, x, y, down=False):
    s = 0.88 if down else 1.0
    pts = [
        (x, y), (x, y + int(24 * s)), (x + int(7 * s), y + int(18 * s)),
        (x + int(13 * s), y + int(28 * s)), (x + int(17 * s), y + int(25 * s)),
        (x + int(11 * s), y + int(15 * s)), (x + int(19 * s), y + int(15 * s)),
    ]
    draw.polygon(pts, fill=IVORY, outline=COSMIC)


def draw_centered_words(draw, text, y, font, color, highlight_word=None, hl_color=GOLD):
    bb = draw.textbbox((0, 0), text, font=font)
    tw = bb[2] - bb[0]
    x = (W - tw) // 2
    if not highlight_word or highlight_word not in text:
        draw.text((x, y), text, font=font, fill=color)
        return
    pre, post = text.split(highlight_word, 1)
    draw.text((x, y), pre, font=font, fill=color)
    pw = draw.textbbox((0, 0), pre, font=font)[2]
    draw.text((x + pw, y), highlight_word, font=font, fill=hl_color)
    hw = draw.textbbox((0, 0), highlight_word, font=font)[2]
    draw.text((x + pw + hw, y), post, font=font, fill=color)


def seek(t):
    # 1. 0.0s - 3.5s: "Scams are tough." + floating chaotic notification cards
    if t < 3.5:
        img = Image.new("RGB", (W, H), COSMIC)
        draw = ImageDraw.Draw(img)
        drift = t * 14
        chaos = [
            ("VK-POWER-DEPT", "Power cut tonight 9:30 PM!", 80, 90 - drift, CRIMSON),
            ("FedEx Customs", "Parcel held, pay Rs 480", 880, 70 + drift, TERRACOTTA),
            ("Cyber Cell", "Digital Arrest Warrant", 110, 510 + drift * 0.6, CRIMSON),
            ("HDFC Alert", "Forward OTP 489201 now", 850, 500 - drift * 0.8, MIDNIGHT),
        ]
        for sender, msg, cx, cy, col in chaos:
            draw.rounded_rectangle([cx, int(cy), cx + 310, int(cy) + 86], radius=16, fill=MIDNIGHT, outline=col, width=2)
            draw.text((cx + 18, int(cy) + 16), sender, font=F_XS, fill=GOLD)
            draw.text((cx + 18, int(cy) + 44), msg, font=F_SM, fill=IVORY)

        p = ease_out(t / 0.5)
        draw_centered_words(draw, "Scams are tough.", H // 2 - 42 + int((1 - p) * 20), F_HERO, IVORY)
        return img

    # 2. 3.5s - 7.2s: "We just made safety easy."
    elif t < 7.2:
        img = BG_WARM_DARK.copy()
        draw = ImageDraw.Draw(img)
        p = ease_out((t - 3.5) / 0.55)
        draw_centered_words(draw, "We just made safety easy.", H // 2 - 38 + int((1 - p) * 24), F_HERO, IVORY, "easy.", GOLD)
        return img

    # 3. 7.2s - 10.9s: Bright Warm Ivory reveal -> "Hi, I'm Toto."
    elif t < 10.9:
        img = BG_IVORY_GLOW.copy()
        draw = ImageDraw.Draw(img)
        p = ease_out((t - 7.2) / 0.5)
        img.paste(TOTO_MD, (W // 2 - 220, H // 2 - 65), TOTO_MD)
        draw.text((W // 2 - 65, H // 2 - 36 + int((1 - p) * 18)), "Hi, I'm Toto.", font=F_HERO, fill=DARK_TXT)
        return img

    # 4. 10.9s - 13.5s: "Let me show you."
    elif t < 13.5:
        img = BG_WARM_DARK.copy()
        draw = ImageDraw.Draw(img)
        p = ease_out((t - 10.9) / 0.45)
        draw_centered_words(draw, "Let me show you.", H // 2 - 36 + int((1 - p) * 20), F_XL, MUTED, "show you.", IVORY)
        return img

    # 5. 13.5s - 17.0s: UI Card 1 ("TrustOS Guardian" + Q-LLM Scan button)
    elif t < 17.0:
        img = BG_GOLD_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 13.5
        p = ease_out(lt / 0.45)
        cx, cy = 200, int(130 + (1 - p) * 40)
        draw.rounded_rectangle([cx, cy, cx + 880, cy + 440], radius=24, fill=MIDNIGHT, outline=GOLD, width=2)
        draw.text((cx + 42, cy + 36), "TrustOS Guardian • Zero-API Shield", font=F_LG, fill=IVORY)
        draw.text((cx + 42, cy + 84), "Passive NotificationListenerService • No Bank Logins", font=F_SM, fill=MUTED)
        draw.rounded_rectangle([cx + 42, cy + 145, cx + 838, cy + 250], radius=14, fill=COSMIC, outline=TERRACOTTA, width=1)
        draw.text((cx + 64, cy + 165), "INCOMING SMS • VK-POWER-DEPT", font=F_XS, fill=GOLD)
        draw.text((cx + 64, cy + 198), '"URGENT: Power cut tonight 9:30 PM. Pay Rs 120 via UPI."', font=F_SM, fill=IVORY)

        # AI Scan Pill
        draw.rounded_rectangle([cx + 42, cy + 295, cx + 280, cy + 355], radius=14, fill=TERRACOTTA)
        draw.text((cx + 72, cy + 312), "✨ Q-LLM Scan", font=F_MD, fill=IVORY)
        draw_hand(draw, int(lerp(cx + 650, cx + 180, ease_out(lt / 2.2))), int(lerp(cy + 390, cy + 325, ease_out(lt / 2.2))), down=(lt > 2.5))
        return img

    # 6. 17.0s - 22.2s: UI Card 2 (Threat Analysis List + Hand Click)
    elif t < 22.2:
        img = BG_GOLD_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 17.0
        cx, cy = 260, 88
        draw.rounded_rectangle([cx, cy, cx + 760, cy + 540], radius=24, fill=MIDNIGHT, outline=GOLD, width=2)
        draw.text((cx + 36, cy + 28), "✨ Linguistic X-Ray Threats", font=F_LG, fill=IVORY)
        draw.rounded_rectangle([cx + 520, cy + 26, cx + 720, cy + 72], radius=12, fill=TERRACOTTA)
        draw.text((cx + 548, cy + 37), "Q-LLM Active", font=F_SM, fill=IVORY)

        items = [
            ("Artificial Urgency (95% Stress)", True),
            ("Fake Authority (Electricity Dept)", lt > 1.8),
            ("Unverified upi://pay Deep-Link", lt > 2.6),
            ("Exposed OTP Harvesting Trap", lt > 3.4),
            ("Indirect Prompt Injection Payload", False),
        ]
        for i, (label, active) in enumerate(items):
            iy = cy + 104 + i * 74
            col = TERRACOTTA if active else COSMIC
            draw.rounded_rectangle([cx + 36, iy, cx + 724, iy + 58], radius=12, fill=col, outline=(255, 255, 255, 40), width=1)
            draw.text((cx + 58, iy + 17), label, font=F_SM, fill=IVORY)

        hx = int(lerp(cx + 620, cx + 380, ease_out(lt / 2.0)))
        hy = int(lerp(cy + 460, cy + 210, ease_out(lt / 2.0)))
        draw_hand(draw, hx, hy, down=(1.7 <= lt <= 2.1 or 2.5 <= lt <= 2.9))
        return img

    # 7. 22.2s - 25.4s: Glowing Pill Button ("Defuse & Quarantine")
    elif t < 25.4:
        img = BG_GOLD_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 22.2
        clicked = lt >= 0.65
        bw, bh = 460, 96
        bx, by = (W - bw) // 2, (H - bh) // 2
        draw.rounded_rectangle([bx - 16, by - 16, bx + bw + 16, by + bh + 16], radius=64, fill=MIDNIGHT, outline=GOLD, width=2)
        draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=48, fill=EMERALD if clicked else TERRACOTTA)
        lbl = "✓ Defused & Sealed" if clicked else "Defuse & Quarantine"
        bb = draw.textbbox((0, 0), lbl, font=F_LG)
        draw.text((W // 2 - (bb[2] - bb[0]) // 2, H // 2 - 20), lbl, font=F_LG, fill=IVORY)
        draw_hand(draw, int(lerp(W // 2 + 160, W // 2 + 40, ease_out(lt / 0.6))), int(lerp(H // 2 + 120, H // 2 + 15, ease_out(lt / 0.6))), down=(0.55 <= lt <= 0.85))
        return img

    # 8. 25.4s - 32.5s: "SMS and UPI protection." + stacked notification pills
    elif t < 32.5:
        img = BG_WARM_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 25.4
        draw.text((90, H // 2 - 60), "SMS and", font=F_HERO, fill=IVORY)
        draw.text((90, H // 2 + 12), "UPI protection.", font=F_HERO, fill=GOLD)

        rows = [
            ("VK-POWER-DEPT", "10s Cool-Down Active", TERRACOTTA),
            ("FedEx Customs", "upi://pay Blocked", CRIMSON),
            ("HDFC OTP Alert", "Masked •••••• (60s)", EMERALD),
            ("Cyber Cell Scam", "Quarantined (6ms)", MIDNIGHT),
        ]
        for i, (name, status, col) in enumerate(rows):
            p = ease_out((lt - i * 0.35) / 0.5)
            rx = int(lerp(1280, 560, p))
            ry = 140 + i * 114
            draw.rounded_rectangle([rx, ry, rx + 620, ry + 88], radius=44, fill=MIDNIGHT, outline=GOLD, width=2)
            draw.ellipse([rx + 18, ry + 18, rx + 70, ry + 70], fill=col)
            draw.text((rx + 92, ry + 20), name, font=F_MD, fill=IVORY)
            draw.text((rx + 92, ry + 50), status, font=F_XS, fill=GOLD)
        return img

    # 9. 32.5s - 41.0s: "Automatic" Denning IFC Lattice Grid
    elif t < 41.0:
        img = BG_WARM_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 32.5
        draw.text((90, 95), "Automatic.", font=F_HERO, fill=IVORY)
        draw.text((90, 175), "Denning IFC Lattice & Hardware Enclave", font=F_MD, fill=GOLD)

        cols = [
            ("Q-LLM", "Zero Tool Access", 0.3),
            ("P-LLM", "Sanitized Plan", 0.7),
            ("IFC LATTICE", "Untrusted Blocked", 1.1),
            ("SHA-256", "Enclave Sealed", 1.5),
        ]
        for i, (ct, cs, bt) in enumerate(cols):
            if lt >= bt:
                p = ease_out((lt - bt) / 0.45)
                cx = 90 + i * 280
                cy = int(lerp(340, 270, p))
                draw.rounded_rectangle([cx, cy, cx + 255, cy + 270], radius=22, fill=MIDNIGHT, outline=GOLD, width=2)
                draw.text((cx + 24, cy + 32), ct, font=F_MD, fill=GOLD)
                draw.text((cx + 24, cy + 82), cs, font=F_SM, fill=IVORY)
                draw.rounded_rectangle([cx + 24, cy + 190, cx + 190, cy + 232], radius=12, fill=EMERALD)
                draw.text((cx + 44, cy + 200), "✓ Verified", font=F_XS, fill=IVORY)
        return img

    # 10. 41.0s - 52.37s: Live Defense Showcase + Toto Finale
    else:
        img = BG_GOLD_DARK.copy()
        draw = ImageDraw.Draw(img)
        lt = t - 41.0

        # Left Live Card + Toto
        draw.rounded_rectangle([90, 120, 620, 590], radius=26, fill=MIDNIGHT, outline=GOLD, width=2)
        img.paste(TOTO_LG, (265, 165), TOTO_LG)
        draw.text((195, 375), "TrustOS  •  Toto", font=F_LG, fill=IVORY)
        draw.text((160, 425), "Zero-Permission AI Guardian", font=F_SM, fill=GOLD)
        draw.rounded_rectangle([165, 485, 545, 545], radius=30, fill=TERRACOTTA)
        draw.text((225, 502), "Download Agent ($0.00)", font=F_MD, fill=IVORY)

        # Right Live Telemetry Feed
        draw.rounded_rectangle([660, 120, 1190, 590], radius=26, fill=COSMIC, outline=TERRACOTTA, width=2)
        draw.text((700, 160), "LIVE ENCLAVE TELEMETRY", font=F_MD, fill=GOLD)
        logs = [
            "✓ NotificationListenerService Active",
            "✓ Q-LLM Isolated Scam Payload (6ms)",
            "✓ 10s Cognitive Cool-Down Triggered",
            "✓ upi://pay Deep-Link Quarantined",
            "✓ 7/7 CaMeL IFC Tests Passing",
        ]
        for i, line in enumerate(logs):
            if lt >= i * 0.65:
                draw.text((700, 225 + i * 62), line, font=F_SM, fill=IVORY)
        return img


def main():
    print(f"[*] Rendering {TOTAL_FRAMES} frames (52.37s @ {FPS}fps)...")
    for idx in range(TOTAL_FRAMES):
        out_p = os.path.join(FRAMES_DIR, f"f_{idx:04d}.png")
        if not os.path.exists(out_p):
            seek(idx / FPS).save(out_p, compress_level=1)
        if idx % 300 == 0:
            print(f"    rendered {idx}/{TOTAL_FRAMES}...")

    final_mp4 = os.path.join(BASE_DIR, "TrustOS_Product_Demo.mp4")
    print(f"[*] Combining 1,571 frames + exact reference audio -> {final_mp4}")
    subprocess.run([
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.png"),
        "-i", REF_AUDIO,
        "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        final_mp4
    ], check=True)
    print(f"[+] SUCCESS! Video ready at: {final_mp4}")


if __name__ == "__main__":
    main()

