"""
build_female_trustos_audio.py
=============================
Generates the TrustOS voiceover using en-US-AvaNeural at normal, calm, natural pace.
Zero chipmunk or 1.35x speed-up. Every line fits comfortably with breathing room.
Mixes with clean ducked background music and muxes into TrustOS_Product_Demo.mp4.
"""

import math
import os
import subprocess
import time
import wave
import numpy as np

BASE = r"E:\Software testing assigmnets\trust_os"
KENDEL_DIR = os.path.join(BASE, "kendel_video_build")
FRAMES_DIR = os.path.join(KENDEL_DIR, "motion_frames")
OUT_MP4_1 = os.path.join(BASE, "TrustOS_Product_Demo.mp4")
OUT_MP4_ROOT = r"E:\Software testing assigmnets\TrustOS_Product_Demo.mp4"
BG_MUSIC_WAV = os.path.join(KENDEL_DIR, "clean_bg_music.wav")
FINAL_AUDIO_WAV = os.path.join(KENDEL_DIR, "trustos_final_audio.wav")
TEMP_VOICE_DIR = os.path.join(KENDEL_DIR, "calm_voice_clips")
os.makedirs(TEMP_VOICE_DIR, exist_ok=True)

SR = 44100
FPS = 60
TOTAL_FRAMES = 3030
DURATION = 50.50

# Perfectly timed script: concise, natural pacing, fits each scene with generous breathing room
SCRIPT = [
    (1, 0.40, 3.40, "Scams are tough. Notifications hit every single day."),
    (2, 3.75, 7.00, "We made on-device safety effortless."),
    (3, 7.40, 10.70, "Hi, I'm Toto. Your on-device cyber guardian."),
    (4, 11.10, 13.30, "Let me show you how it works."),
    (5, 13.70, 16.80, "Zero bank logins. Pure on-device protection."),
    (6, 17.30, 22.00, "Our linguistic X-ray detects artificial urgency and unverified links."),
    (7, 22.40, 25.20, "One tap defuses and seals malicious triggers."),
    (8, 25.70, 32.20, "From power-cut scams to OTP harvesting, a smart ten-second cool-down protects you."),
    (9, 32.70, 40.80, "Backed by formal mathematical lattices and hardware enclaves, untrusted data never touches your apps."),
    (10, 41.20, 50.00, "Zero permissions. Zero cloud dependency. Download TrustOS and meet Toto today, completely free.")
]

VOICE = "en-US-AvaNeural"


def generate_speech_clips():
    print(f"1. Generating natural, unhurried female voice clips using {VOICE}...")
    for idx, start_t, max_win, text in SCRIPT:
        out_mp3 = os.path.join(TEMP_VOICE_DIR, f"clip_{idx:02d}.mp3")
        out_wav = os.path.join(TEMP_VOICE_DIR, f"clip_{idx:02d}.wav")

        success = False
        for attempt in range(4):
            try:
                # rate=-3% creates an elegant, calm, premium Apple-keynote delivery
                cmd = ["edge-tts", "--voice", VOICE, "--rate=-3%", "--text", text, "--write-media", out_mp3]
                subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25)
                if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1000:
                    success = True
                    break
            except Exception as e:
                print(f"  Retry clip {idx} (attempt {attempt+1}): {e}")
                time.sleep(1.5)

        if not success:
            raise RuntimeError(f"Failed to generate clip {idx}")

        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", out_mp3, "-ar", str(SR), "-ac", "1", out_wav],
            check=True
        )
        with wave.open(out_wav, "rb") as w:
            dur = w.getnframes() / SR
        print(f"  Clip {idx:02d}: {dur:.2f}s natural audio -> \"{text}\"")


def build_audio_track():
    print("2. Assembling speech into timeline (NO artificial speedup)...")
    total_samples = int(math.ceil(DURATION * SR))
    voice_timeline = np.zeros(total_samples, dtype=np.float32)

    for idx, start_t, max_win, text in SCRIPT:
        out_wav = os.path.join(TEMP_VOICE_DIR, f"clip_{idx:02d}.wav")
        with wave.open(out_wav, "rb") as w:
            n = w.getnframes()
            data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0

        dur = len(data) / SR
        allowed = max_win - start_t
        print(f"  Clip {idx:02d}: starts @ {start_t:.2f}s, length {dur:.2f}s, window until {max_win:.2f}s (slack: {allowed - dur:.2f}s)")

        start_samp = int(start_t * SR)
        end_samp = min(total_samples, start_samp + len(data))
        voice_timeline[start_samp:end_samp] += data[:end_samp - start_samp]

    print("3. Loading clean background music & applying subtle ducking...")
    with wave.open(BG_MUSIC_WAV, "rb") as w:
        ch = w.getnchannels()
        sr = w.getframerate()
        n = w.getnframes()
        raw_music = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
        if ch == 2:
            raw_music = 0.5 * (raw_music[0::2] + raw_music[1::2])

    music_timeline = np.zeros(total_samples, dtype=np.float32)
    cur = 0
    while cur < total_samples:
        take = min(total_samples - cur, len(raw_music))
        music_timeline[cur:cur + take] = raw_music[:take]
        cur += take

    win_len = int(0.15 * SR)
    env = np.convolve(np.abs(voice_timeline), np.ones(win_len)/win_len, mode="same")
    is_speaking = np.clip(env * 10.0, 0.0, 1.0)
    ducking = 0.35 * (1.0 - is_speaking) + 0.12 * is_speaking

    music_timeline = music_timeline * ducking
    master = (voice_timeline * 0.98) + music_timeline

    fade_len = int(1.2 * SR)
    fade_curve = np.linspace(1.0, 0.0, fade_len)
    master[-fade_len:] *= fade_curve

    peak = np.max(np.abs(master))
    if peak > 0.94:
        master = master * (0.94 / peak)

    int_master = (master * 32767.0).astype(np.int16)
    with wave.open(FINAL_AUDIO_WAV, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(SR)
        out.writeframes(int_master.tobytes())
    print(f"4. Mixed audio saved to: {FINAL_AUDIO_WAV}")


def mux_video():
    print("5. Muxing 3030 motion frames (50.5s) + natural female voice into MP4...")
    silent_mp4 = os.path.join(KENDEL_DIR, "motion_silent.mp4")

    print(f"  Re-encoding all {TOTAL_FRAMES} frames @ 60fps for exact 50.5s sync...")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "f_%05d.jpg"),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        silent_mp4
    ], check=True)

    for dest in [OUT_MP4_1, OUT_MP4_ROOT]:
        print(f"  Writing: {dest}")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", silent_mp4,
            "-i", FINAL_AUDIO_WAV,
            "-map", "0:v", "-map", "1:a",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart",
            dest
        ], check=True)
    print("ALL DONE! Updated video generated with natural, unhurried voice.")


if __name__ == "__main__":
    generate_speech_clips()
    build_audio_track()
    mux_video()
