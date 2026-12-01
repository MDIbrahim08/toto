"""
build_59s_showcase.py
=====================
59-Second, 120.0 BPM Beat-Synced Showcase Video (`TrustOS_59s_Showcase.mp4`)
Fuses:
  - 120 BPM background music extracted from reference video (39734633.mp4)
  - Closed-form spring physics inside pure seek(t) (Dribbble UI morphing)
  - Silk liquid gradients + bold editorial cards + 4-stage bottom progress bar
  - Zero robotic voiceover: crisp beat-synced UI clicks, whooshes, & chimes
"""

import math
import os
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "jury_59s")
FRAMES_DIR = os.path.join(OUT_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)

W, H = 1280, 720
FPS = 30
DURATION = 59.0
TOTAL_FRAMES = int(FPS * DURATION)  # 1770 frames

# Cosmic Luxury + Warm Editorial Palette
COSMIC = (8, 9, 13)          # #08090D
MIDNIGHT = (23, 25, 35)      # #171923
IVORY = (243, 239, 231)      # #F3EFE7
GOLD = (233, 169, 79)        # #E9A94F
TERRACOTTA = (169, 80, 28)   # #A9501C
MOONLIGHT = (220, 232, 242)  # #DCE8F2
DARK_TXT = (23, 23, 23)      # #171717
MUTED_TXT = (133, 133, 142)  # #85858E
CRIMSON = (210, 58, 48)
EMERALD = (24, 158, 108)

TOTO_PATH = os.path.join(BASE_DIR, "backend", "trustos", "api", "toto_mascot.jpg")


def get_font(size, bold=True):
    for p in [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_HERO = get_font(68, True)
F_XL = get_font(50, True)
F_LG = get_font(36, True)
F_MD = get_font(24, True)
F_SM = get_font(19, False)
F_XS = get_font(15, True)


def spring_step(t, t0, omega=18.0, zeta=0.72):
    """Closed-form underdamped second-order spring step response (pure function of t)."""
    dt = t - t0
    if dt <= 0.0:
        return 0.0
    wd = omega * math.sqrt(max(1e-6, 1.0 - zeta * zeta))
    env = math.exp(-zeta * omega * dt)
    return 1.0 - env * (math.cos(wd * dt) + (zeta / math.sqrt(1.0 - zeta * zeta)) * math.sin(wd * dt))


def spring_val(t, keyframes):
    """Sum of closed-form springs across (time, target_value) keyframes."""
    if not keyframes:
        return 0.0
    val = keyframes[0][1]
    for i in range(1, len(keyframes)):
        ti, vi = keyframes[i]
        v_prev = keyframes[i - 1][1]
        val += (vi - v_prev) * spring_step(t, ti)
    return val


def lerp(a, b, p):
    return a + (b - a) * max(0.0, min(1.0, p))


def lerp_rgb(c1, c2, p):
    p = max(0.0, min(1.0, p))
    return tuple(int(c1[i] + (c2[i] - c1[i]) * p) for i in range(3))


def make_circular_toto(size):
    im = Image.open(TOTO_PATH).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    im.putalpha(mask)
    return im


TOTO_SM = make_circular_toto(54)
TOTO_LG = make_circular_toto(210)


def draw_silk_bg(t, c_base, c_wave):
    """Fast NumPy silk flowing gradient backdrop (inspired by 39734633.mp4)."""
    yy = np.linspace(0, 1, H // 4)[:, None]
    xx = np.linspace(0, 1, W // 4)[None, :]
    wave = 0.5 + 0.5 * np.sin(xx * 4.5 + t * 1.4 + np.sin(yy * 3.5 - t * 0.9))
    arr = np.zeros((H // 4, W // 4, 3), dtype=np.uint8)
    for ch in range(3):
        arr[:, :, ch] = np.clip(c_base[ch] * (1.0 - 0.35 * wave) + c_wave[ch] * (0.35 * wave), 0, 255).astype(np.uint8)
    return Image.fromarray(arr).resize((W, H), Image.Resampling.BILINEAR)


def draw_bottom_bar(draw, t):
    """4-Stage Progress Bar [ Problem | Use case | Benefits | Outro ]"""
    stages = [("Problem", 0.0, 11.0), ("Use case", 11.0, 31.0), ("Benefits", 31.0, 47.0), ("Outro", 47.0, 59.0)]
    bw, bh = 860, 40
    sx, sy = (W - bw) // 2, H - 58
    pw = (bw - 24) // 4
    for i, (lbl, t0, t1) in enumerate(stages):
        px = sx + i * (pw + 8)
        draw.rounded_rectangle([px, sy, px + pw, sy + bh], radius=10, fill=MIDNIGHT, outline=(255, 255, 255, 40), width=1)
        if t >= t0:
            frac = min(1.0, (t - t0) / (t1 - t0))
            fw = max(12, int(pw * frac))
            draw.rounded_rectangle([px, sy, px + fw, sy + bh], radius=10, fill=TERRACOTTA)
        bb = draw.textbbox((0, 0), lbl, font=F_XS)
        draw.text((px + (pw - (bb[2] - bb[0])) // 2, sy + (bh - (bb[3] - bb[1])) // 2 - 2), lbl, font=F_XS, fill=IVORY)


def draw_cursor(draw, x, y, down=False):
    s = 0.85 if down else 1.0
    pts = [(x, y), (x, y + int(22 * s)), (x + int(6 * s), y + int(17 * s)), (x + int(12 * s), y + int(26 * s)),
           (x + int(16 * s), y + int(23 * s)), (x + int(10 * s), y + int(14 * s)), (x + int(18 * s), y + int(14 * s))]
    draw.polygon(pts, fill=IVORY, outline=COSMIC)


def seek(t):
    # ==============================================================
    # PART 1: PROBLEM (0.0s - 11.0s) — Editorial Title Blocks + Collage
    # ==============================================================
    if t < 11.0:
        img = Image.new("RGB", (W, H), IVORY)
        draw = ImageDraw.Draw(img)

        if t < 2.6:
            # Beat-synced expanding dot -> bold kinetic title
            s = spring_val(t, [(0.0, 10), (0.6, 26), (1.6, 26)])
            if t < 1.1:
                r = int(s)
                draw.ellipse([W // 2 - r, H // 2 - 30 - r, W // 2 + r, H // 2 - 30 + r], fill=COSMIC)
            else:
                p = spring_step(t, 1.1)
                dy = int(lerp(40, 0, p))
                txt = "SIMPLE. MINIMAL. SAFE."
                bb = draw.textbbox((0, 0), txt, font=F_HERO)
                draw.text(((W - (bb[2] - bb[0])) // 2, H // 2 - 60 + dy), txt, font=F_HERO, fill=DARK_TXT)
        elif t < 5.6:
            # Bold split editorial blocks (ref4_sheet.jpg style)
            blocks = [
                ("EVERY SCAM STARTS", COSMIC, IVORY, -40, 2.6),
                ("WITH ONE WRONG TAP", TERRACOTTA, IVORY, 40, 3.1),
                ("NO BANK APIS -> NO RISK", GOLD, DARK_TXT, 120, 3.6),
            ]
            for label, bg, fg, oy, bt in blocks:
                if t >= bt:
                    p = spring_step(t, bt)
                    yy = H // 2 + oy - int((1.0 - p) * 35)
                    bb = draw.textbbox((0, 0), label, font=F_LG)
                    tw, th = bb[2] - bb[0], bb[3] - bb[1]
                    draw.rounded_rectangle([W // 2 - tw // 2 - 24, yy - 14, W // 2 + tw // 2 + 24, yy + th + 18], radius=8, fill=bg)
                    draw.text((W // 2 - tw // 2, yy), label, font=F_LG, fill=fg)
        else:
            # Rapid Multi-Card Scam Collage
            hdr = "Panic traps targeting everyday phones"
            hb = draw.textbbox((0, 0), hdr, font=F_LG)
            draw.text(((W - (hb[2] - hb[0])) // 2, 54), hdr, font=F_LG, fill=DARK_TXT)
            cards = [
                ("POWER CUT 9:30 PM", "Pay Rs 120 via UPI", -340, -130, CRIMSON, 5.6),
                ("FEDEX CUSTOMS", "Parcel seized in 2h", 280, -140, TERRACOTTA, 6.1),
                ("DIGITAL ARREST", "Aadhaar warrant", -310, 115, COSMIC, 6.6),
                ("OTP FORWARD", "Share 489201 now", 250, 105, TERRACOTTA, 7.1),
                ("FAKE REFUND", "upi://pay?pa=scam", 0, -170, CRIMSON, 7.6),
            ]
            for title, sub, ox, oy, col, bt in cards:
                if t >= bt:
                    p = spring_step(t, bt)
                    cx = int(lerp(W // 2, W // 2 + ox, p))
                    cy = int(lerp(H // 2, H // 2 - 20 + oy, p))
                    draw.rounded_rectangle([cx - 145, cy - 55, cx + 145, cy + 55], radius=14, fill=col)
                    draw.text((cx - 125, cy - 35), title, font=F_XS, fill=GOLD)
                    draw.text((cx - 125, cy), sub, font=F_SM, fill=IVORY)

        draw_bottom_bar(draw, t)
        return img

    # ==============================================================
    # PART 2: USE CASE (11.0s - 31.0s) — SINGLE-SHAPE DRIBBBLE MORPH
    # ==============================================================
    elif t < 31.0:
        img = Image.new("RGB", (W, H), IVORY)
        draw = ImageDraw.Draw(img)
        lt = t - 11.0  # 0..20s inside Use Case

        # Closed-form springs for ONE morphing shape (width, height, radius)
        # States:
        # 0s: Button (240x68, r=34) -> 2s: Loader (72x72, r=36) -> 4s: Check (72x72, r=36)
        # 6s: Dynamic Island (380x76, r=38) -> 8.5s: Audio Player (460x160, r=28)
        # 11s: Slider (480x88, r=24) -> 13s: Toggle (140x74, r=37)
        # 15s: Liquid Tabs (480x72, r=22) -> 17s: Threat Chart (560x320, r=26) -> 19s: Toast (420x74, r=37)
        w = spring_val(lt, [(0, 240), (2.0, 72), (6.0, 380), (8.5, 460), (11.0, 480), (13.0, 150), (15.0, 480), (17.0, 580), (19.0, 420)])
        h = spring_val(lt, [(0, 68), (2.0, 72), (6.0, 76), (8.5, 165), (11.0, 88), (13.0, 74), (15.0, 72), (17.0, 320), (19.0, 74)])
        r = spring_val(lt, [(0, 34), (2.0, 36), (8.5, 28), (11.0, 24), (13.0, 37), (15.0, 22), (17.0, 26), (19.0, 37)])

        # Slider stretch past max at lt ~ 12.0s
        if 11.4 <= lt <= 12.7:
            w += 36 * math.sin((lt - 11.4) / 1.3 * math.pi)

        cx, cy = W // 2, H // 2 - 20
        x0, y0, x1, y1 = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)

        # Shape Fill
        fill_col = EMERALD if (4.0 <= lt < 6.0 or lt >= 19.0) else COSMIC
        draw.rounded_rectangle([x0, y0, x1, y1], radius=int(r), fill=fill_col)

        # Inner state content
        if lt < 2.0:
            lbl = "Scan Alert"
            bb = draw.textbbox((0, 0), lbl, font=F_MD)
            draw.text((cx - (bb[2] - bb[0]) // 2, cy - 14), lbl, font=F_MD, fill=IVORY)
        elif lt < 4.0:
            ang = int((lt - 2.0) * 360)
            draw.arc([cx - 18, cy - 18, cx + 18, cy + 18], start=ang, end=ang + 240, fill=GOLD, width=5)
        elif lt < 6.0:
            draw.line([(cx - 14, cy), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill=IVORY, width=6)
        elif lt < 8.5:
            img.paste(TOTO_SM, (x0 + 14, cy - 27), TOTO_SM)
            draw.text((x0 + 82, cy - 12), "Toto • Guarding Live", font=F_SM, fill=IVORY)
        elif lt < 11.0:
            img.paste(TOTO_SM, (x0 + 22, y0 + 22), TOTO_SM)
            draw.text((x0 + 92, y0 + 26), "Q-LLM Audio Scanner", font=F_MD, fill=IVORY)
            draw.text((x0 + 92, y0 + 56), "0:04 / 0:10  •  Analyzing", font=F_XS, fill=GOLD)
            # Progress scrub bar
            prog = min(1.0, (lt - 8.5) / 2.2)
            draw.rounded_rectangle([x0 + 24, y1 - 36, x1 - 24, y1 - 24], radius=6, fill=MIDNIGHT)
            draw.rounded_rectangle([x0 + 24, y1 - 36, x0 + 24 + int((w - 48) * prog), y1 - 24], radius=6, fill=TERRACOTTA)
        elif lt < 13.0:
            draw.text((x0 + 24, y0 + 14), "RISK SENSITIVITY", font=F_XS, fill=GOLD)
            p_drag = min(1.0, max(0.0, (lt - 11.2) / 1.2))
            fill_w = int((w - 48) * p_drag)
            draw.rounded_rectangle([x0 + 24, y0 + 44, x1 - 24, y0 + 62], radius=9, fill=MIDNIGHT)
            draw.rounded_rectangle([x0 + 24, y0 + 44, x0 + 24 + max(18, fill_w), y0 + 62], radius=9, fill=TERRACOTTA)
        elif lt < 15.0:
            # Flipping Toggle
            flipped = lt >= 13.6
            kx = x1 - 37 if flipped else x0 + 37
            draw.ellipse([kx - 26, cy - 26, kx + 26, cy + 26], fill=GOLD if flipped else IVORY)
        elif lt < 17.0:
            # Liquid Tab Indicator (two edges on different springs!)
            tab_idx = 0 if lt < 15.6 else (1 if lt < 16.3 else 2)
            tw = (w - 24) / 3
            tx_lead = x0 + 12 + tab_idx * tw
            draw.rounded_rectangle([int(tx_lead), y0 + 10, int(tx_lead + tw), y1 - 10], radius=14, fill=TERRACOTTA)
            for ti, tname in enumerate(["Q-LLM", "P-LLM", "IFC"]):
                draw.text((x0 + 48 + ti * int(tw), cy - 12), tname, font=F_SM, fill=IVORY)
        elif lt < 19.0:
            # Self-Drawing Threat Chart + Tooltip
            draw.text((x0 + 28, y0 + 22), "LATENCY & INTERCEPTION (6ms)", font=F_XS, fill=GOLD)
            pts = [(x0 + 40 + i * 70, y1 - 50 - int(40 + 90 * math.sin(i * 0.9) ** 2)) for i in range(8)]
            n_pts = max(2, min(len(pts), int(((lt - 17.0) / 1.4) * len(pts)) + 1))
            draw.line(pts[:n_pts], fill=TERRACOTTA, width=5)
            for px, py in pts[:n_pts]:
                draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=GOLD)
            if lt >= 18.0:
                tx, ty = pts[-2]
                draw.rounded_rectangle([tx - 65, ty - 48, tx + 65, ty - 14], radius=8, fill=IVORY)
                draw.text((tx - 50, ty - 40), "6ms • Blocked", font=F_XS, fill=DARK_TXT)
        else:
            draw.text((x0 + 36, cy - 12), "✓ Scam Blocked • Enclave Sealed", font=F_MD, fill=IVORY)

        # Animated Cursor driving clicks & drags
        cur_x = spring_val(lt, [(0, cx + 180), (1.4, cx), (8.5, cx + 120), (11.5, x1 - 20), (13.3, cx), (15.6, cx + 120), (18.0, cx + 140)])
        cur_y = spring_val(lt, [(0, cy + 160), (1.4, cy + 10), (8.5, cy + 50), (11.5, cy + 10), (13.3, cy), (18.0, cy - 40)])
        draw_cursor(draw, int(cur_x), int(cur_y), down=(1.7 <= lt <= 2.0 or 13.4 <= lt <= 13.7))

        draw_bottom_bar(draw, t)
        return img

    # ==============================================================
    # PART 3: BENEFITS (31.0s - 47.0s) — Dotted Globe + Moonlight Glass
    # ==============================================================
    elif t < 47.0:
        img = Image.new("RGB", (W, H), MOONLIGHT)
        draw = ImageDraw.Draw(img)
        lt = t - 31.0

        # Dotted Halftone Rotating Globe
        gx, gy, gr = W // 2, H // 2 - 20, 175
        rot = lt * 0.55
        for lat in range(-75, 80, 15):
            for lon in range(-180, 180, 18):
                la, lo = math.radians(lat), math.radians(lon) + rot
                x3, y3, z3 = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
                if z3 > 0:
                    px, py = int(gx + x3 * gr), int(gy - y3 * gr)
                    dr = int(2 + z3 * 3.8)
                    draw.ellipse([px - dr, py - dr, px + dr, py + dr], fill=COSMIC)

        hdr = "Zero Bank APIs. Formal Security."
        hb = draw.textbbox((0, 0), hdr, font=F_LG)
        draw.text(((W - (hb[2] - hb[0])) // 2, 48), hdr, font=F_LG, fill=DARK_TXT)

        cards = [
            ("ZERO PASSWORDS", "Passive NotificationListener", 95, 180, 0.5),
            ("6MS OFFLINE", "Runs Locally ($0.00)", 915, 180, 1.5),
            ("10S COOL-DOWN", "Stops Impulsive UPI", 95, 395, 2.5),
            ("DENNING LATTICE", "SHA-256 Enclave Sealed", 915, 395, 3.5),
        ]
        for title, sub, bx, by, bt in cards:
            if lt >= bt:
                p = spring_step(lt, bt)
                yy = int(lerp(by + 36, by, p))
                draw.rounded_rectangle([bx, yy, bx + 270, yy + 108], radius=18, fill=IVORY, outline=GOLD, width=2)
                draw.text((bx + 20, yy + 22), title, font=F_XS, fill=TERRACOTTA)
                draw.text((bx + 20, yy + 52), sub, font=F_SM, fill=DARK_TXT)

        draw_bottom_bar(draw, t)
        return img

    # ==============================================================
    # PART 4: OUTRO (47.0s - 59.0s) — Silk Gradient + Toto Finale
    # ==============================================================
    else:
        img = draw_silk_bg(t, COSMIC, TERRACOTTA)
        draw = ImageDraw.Draw(img)
        lt = t - 47.0
        p = spring_step(lt, 0.2)

        ty = int(lerp(H // 2 - 120, H // 2 - 170, p))
        img.paste(TOTO_LG, (W // 2 - 105, ty), TOTO_LG)

        title = "TrustOS  •  Toto"
        tb = draw.textbbox((0, 0), title, font=F_XL)
        draw.text(((W - (tb[2] - tb[0])) // 2, H // 2 + 65), title, font=F_XL, fill=IVORY)

        sub = "On-Device AI Security Guardian  •  Download Today ($0.00)"
        sb = draw.textbbox((0, 0), sub, font=F_MD)
        draw.text(((W - (sb[2] - sb[0])) // 2, H // 2 + 132), sub, font=F_MD, fill=GOLD)

        draw_bottom_bar(draw, t)
        return img


def generate_beat_sfx(total_sec, out_sfx_wav):
    """Places crisp UI clicks, pops, and chimes on the measured 120 BPM beat grid (0.6s + k*0.5s)."""
    sr = 44100
    buf = np.zeros(int(sr * total_sec), dtype=np.float32)

    def add_tone(t_sec, f0, f1, dur, gain=0.22):
        i0, n = int(t_sec * sr), int(dur * sr)
        if i0 < 0 or i0 + n >= len(buf):
            return
        tt = np.linspace(0, dur, n, False)
        sig = np.sin(2 * np.pi * np.linspace(f0, f1, n) * tt) * np.exp(-tt * (7.0 / dur)) * gain
        buf[i0:i0 + n] += sig

    # Beat-synced hits across 59s (first peak 0.6s, beat 0.5s)
    cues = [0.6, 1.1, 2.6, 3.1, 3.6, 5.6, 6.1, 6.6, 7.1, 7.6,
            12.4, 13.0, 15.0, 17.0, 19.5, 22.0, 24.4, 26.0, 28.0, 30.0,
            31.5, 32.5, 33.5, 34.5, 47.2]
    for i, ct in enumerate(cues):
        add_tone(ct, 780 if i % 2 == 0 else 520, 340 if i % 2 == 0 else 780, 0.08, 0.20)

    pcm = np.clip(buf * 32767, -32767, 32767).astype(np.int16)
    with wave.open(out_sfx_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def main():
    print(f"[*] Rendering {TOTAL_FRAMES} frames (59.0s @ {FPS}fps)...")
    for idx in range(TOTAL_FRAMES):
        out_p = os.path.join(FRAMES_DIR, f"f_{idx:04d}.png")
        if not os.path.exists(out_p):
            seek(idx / FPS).save(out_p, compress_level=1)
        if idx % 300 == 0:
            print(f"    frame {idx}/{TOTAL_FRAMES}...")

    sfx_wav = os.path.join(OUT_DIR, "sfx.wav")
    bg_wav = os.path.join(OUT_DIR, "bg_music.wav")
    generate_beat_sfx(DURATION, sfx_wav)

    final_mp4 = os.path.join(BASE_DIR, "TrustOS_59s_Showcase.mp4")
    print(f"[*] Mixing 120 BPM BG music + SFX -> {final_mp4}")
    subprocess.run([
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%04d.png"),
        "-i", bg_wav,
        "-i", sfx_wav,
        "-filter_complex", "[1:a]volume=0.85[m];[2:a]volume=0.75[s];[m][s]amix=inputs=2:duration=shortest[a]",
        "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-t", str(DURATION),
        final_mp4
    ], check=True)
    print(f"[+] SUCCESS! Saved: {final_mp4}")


if __name__ == "__main__":
    main()

