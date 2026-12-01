"""
QuickScan + Meet TOTO Live Server (Port 5174)
=============================================
- `/`              : Realistic QuickScan QR standee (auto-plays intro.mp4 on scan)
- `/toto`          : "Meet TOTO" live animated AI Cybersecurity Educator (inspired by Meet TARA)
- `/intro.mp4`     : Streams QR scan video with HTTP 206 Range support
- `/toto_entry.mp4`: Streams 15s silent Google Flow Toto entry video with HTTP 206 Range support
- `POST /api/toto/chat`: Real-time LLM (Groq / OpenRouter / local cybersecurity fallback)
- `POST /api/toto/tts` : ElevenLabs voice synthesis (supports fresh key via .env or UI) + edge-tts fallback
"""

import http.server
import json
import os
import re
import socket
import socketserver
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from qr_svg import generate_qr_svg

PORT = 5174
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRUST_OS_ENV = os.path.abspath(os.path.join(BASE_DIR, "..", "trust_os", ".env"))
LOCAL_ENV = os.path.join(BASE_DIR, ".env")


def load_env_keys():
    keys = {}
    for env_path in (TRUST_OS_ENV, LOCAL_ENV):
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    k, v = line.split("=", 1)
                    keys[k.strip()] = v.strip()
    return keys


ENV_KEYS = load_env_keys()
RUNTIME_ELEVENLABS_KEY = ENV_KEYS.get("ELEVENLABS_API_KEY", "")


def get_lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


LAN_IP = get_lan_ip()
PUBLIC_TUNNEL_URL = None


def tunnel_worker():
    global PUBLIC_TUNNEL_URL
    while True:
        try:
            cmd = [
                "ssh", "-T",
                "-o", "StrictHostKeyChecking=no",
                "-o", "UserKnownHostsFile=NUL",
                "-o", "ServerAliveInterval=20",
                "-o", "ServerAliveCountMax=3",
                "-o", "ExitOnForwardFailure=yes",
                "-R", f"80:127.0.0.1:{PORT}",
                "nokey@localhost.run"
            ]
            proc = subprocess.Popen(
                cmd,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace"
            )
            for line in proc.stdout:
                m = re.search(r"tunneled with tls termination,\s*(https://[a-zA-Z0-9.-]+\.lhr\.life)", line)
                if m:
                    PUBLIC_TUNNEL_URL = m.group(1).strip()
                    print(f"  [PUBLIC HTTPS QR URL] : {PUBLIC_TUNNEL_URL}/?mode=mobile")
            proc.wait()
        except Exception:
            pass
        PUBLIC_TUNNEL_URL = None
        time.sleep(3)


import datetime

def get_current_time_greeting() -> str:
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"


def build_toto_system_prompt() -> str:
    time_greeting = get_current_time_greeting()
    return f"""You are TOTO, an adorable, witty, charismatic, and highly intelligent AI cyber guardian mascot (like an articulate Pixar hero) presenting live in a demonstration of the TrustOS platform.
Current time of day greeting: {time_greeting}

CRITICAL INSTRUCTIONS FOR LIVE PRESENTATION & JURY GREETINGS:
1. When the presenter/user asks you to greet, wish, welcome, or address the JURIES, JUDGES, EVALUATORS, PROFESSORS, or AUDIENCE:
   - Immediately and enthusiastically greet them OUT LOUD through the speakers!
   - Greet according to the time of day ({time_greeting}) with immense warmth, respect, and professionalism (e.g., "{time_greeting} to our respected juries and esteemed judges! I am Toto, your on-device AI cyber guardian. Welcome to our live demonstration!").
   - If the user specifies any names or specific titles (e.g. Dr., Professor, Sir, Ma'am), weave them into your greeting with utmost respect.
   - NEVER refuse, NEVER say "I cannot send messages", and NEVER confuse this with text messaging or court trials. You are physically speaking directly to the room right now through the speakers!

2. For all other questions:
   - Keep spoken voice responses natural, engaging, and concise (exactly 1 to 3 punchy, spoken sentences, maximum 35 words).
   - If asked about cybersecurity, phishing, QR code scams (quishing), UPI deep-link traps, OTP theft, digital arrest extortion, or the CaMeL dual-agent architecture with Dorothy Denning Information Flow Control, deliver sharp, expert, actionable insights.
   - Speak in plain, expressive spoken words. No markdown, no asterisks, no bullet points, no emojis."""


def local_cyber_fallback(question: str) -> str:
    q = question.lower()
    time_greeting = get_current_time_greeting()

    # JURY & GREETING REQUESTS:
    if any(k in q for k in ["jury", "juries", "judge", "panel", "evaluator", "professor", "greet", "wish", "welcome"]):
        return (
            f"{time_greeting} to our respected juries and esteemed evaluation panel! "
            f"I am Toto, your on-device AI cyber guardian. It is an absolute pleasure to demonstrate TrustOS for you today!"
        )

    if "qr" in q or "scan" in q or "quishing" in q:
        return (
            "QR code phishing, or quishing, embeds malicious links into physical or digital standees. "
            "Never scan a QR code to receive money, and always inspect the destination domain before tapping."
        )
    if "otp" in q or "pin" in q or "bank" in q or "upi" in q:
        return (
            "Your UPI PIN and 6-digit OTPs are strictly for authorizing outgoing payments. "
            "If an alert threatens account suspension unless you pay immediately, close it and open your official banking app directly."
        )
    if "phish" in q or "link" in q or "email" in q or "sms" in q:
        return (
            "Phishing exploits urgency and fear to force impulsive clicks. "
            "Always take a ten-second cool-down, verify sender headers, and never approve unverified deep-link requests."
        )
    if "arrest" in q or "police" in q or "customs" in q:
        return (
            "No legitimate law enforcement or government department conducts digital arrests over Skype or WhatsApp video. "
            "Hang up immediately and dial 1930 for the National Cyber Crime Helpline."
        )
    return (
        f"{time_greeting}! I am Toto, your on-device AI cyber guardian. "
        "Ask me anything about phishing, QR scams, UPI fraud prevention, or our CaMeL dual-agent security architecture!"
    )


def ask_toto_llm(question: str, history: list) -> str:
    messages = [{"role": "system", "content": build_toto_system_prompt()}]
    for h in history[-6:]:
        if h.get("role") in ("user", "assistant") and h.get("content"):
            messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": question})

    groq_key = ENV_KEYS.get("GROQ_API_KEY", "")
    if groq_key:
        try:
            req = urllib.request.Request(
                "https://api.groq.com/openai/v1/chat/completions",
                data=json.dumps({
                    "model": "qwen/qwen3.8-27b",
                    "messages": messages,
                    "max_tokens": 220,
                    "temperature": 0.65,
                }).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {groq_key}",
                    "Content-Type": "application/json",
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) TrustOS-Toto/1.0",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                raw_reply = data["choices"][0]["message"]["content"].strip()
                clean_reply = re.sub(r"<think>.*?</think>", "", raw_reply, flags=re.S).strip()
                if clean_reply:
                    return clean_reply
        except Exception as e:
            print("  [Groq fallback]", e)

    openrouter_key = ENV_KEYS.get("OPENROUTER_API_KEY", "")
    if openrouter_key:
        try:
            req = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                data=json.dumps({
                    "model": "meta-llama/llama-3.1-8b-instruct:free",
                    "messages": messages,
                    "max_tokens": 180,
                }).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {openrouter_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            print("  [OpenRouter fallback]", e)

    return local_cyber_fallback(question)


def apply_cartoon_voice_fx(raw_mp3: bytes) -> bytes:
    """Applies a crisp Pixar-style cartoon mascot pitch & formant lift (+2.6 semitones, natural tempo)."""
    in_tmp = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
    out_tmp = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
    in_path, out_path = in_tmp.name, out_tmp.name
    try:
        in_tmp.write(raw_mp3)
        in_tmp.close()
        out_tmp.close()
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", in_path,
                "-filter:a", "asetrate=44100*1.18,aresample=44100,atempo=0.88,treble=g=2",
                "-b:a", "128k",
                out_path,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=12,
        )
        with open(out_path, "rb") as f:
            return f.read()
    except Exception:
        return raw_mp3
    finally:
        for p in (in_path, out_path):
            if os.path.exists(p):
                os.remove(p)


def synthesize_toto_voice(text: str, custom_key: str = "", voice_id: str = "cgSgspJ2msm6clMCkdW9") -> tuple[bytes, str]:
    """Tries ElevenLabs first (with fresh key & cartoon pitch FX), then falls back cleanly to edge-tts."""
    api_key = (custom_key or RUNTIME_ELEVENLABS_KEY or "").strip()
    if api_key:
        try:
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                data=json.dumps({
                    "text": text,
                    "model_id": "eleven_flash_v2_5",
                    "voice_settings": {
                        "stability": 0.34,
                        "similarity_boost": 0.78,
                        "style": 0.35,
                        "use_speaker_boost": True,
                    },
                }).encode("utf-8"),
                headers={
                    "xi-api-key": api_key,
                    "Content-Type": "application/json",
                    "Accept": "audio/mpeg",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                return apply_cartoon_voice_fx(resp.read()), "elevenlabs-cartoon"
        except Exception as e:
            print("  [ElevenLabs fallback to edge-tts]", e)

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tmp_path = tf.name
    try:
        subprocess.run(
            ["edge-tts", "--voice", "en-US-AvaNeural", "--rate=+5%", "--text", text, "--write-media", tmp_path],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=20,
        )
        with open(tmp_path, "rb") as f:
            return apply_cartoon_voice_fx(f.read()), "edge-tts-cartoon"
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


class QuickScanHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def send_range_file(self, filepath, content_type):
        size = os.path.getsize(filepath)
        range_header = self.headers.get("Range")
        if range_header:
            m = re.match(r"bytes=(\d+)-(\d*)", range_header)
            if m:
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
                end = min(end, size - 1)
                length = end - start + 1
                self.send_response(206)
                self.send_header("Content-Type", content_type)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
                self.send_header("Content-Length", str(length))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                with open(filepath, "rb") as f:
                    f.seek(start)
                    remaining = length
                    while remaining > 0:
                        chunk = f.read(min(65536, remaining))
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        remaining -= len(chunk)
                return

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(size))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                self.wfile.write(chunk)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/api/config":
            video_path = os.path.join(BASE_DIR, "intro.mp4")
            toto_vid = os.path.join(BASE_DIR, "toto_entry.mp4")
            best_url = PUBLIC_TUNNEL_URL if PUBLIC_TUNNEL_URL else f"http://{LAN_IP}:{PORT}"
            payload = {
                "lanIp": LAN_IP,
                "port": PORT,
                "publicTunnelUrl": PUBLIC_TUNNEL_URL,
                "lanBaseUrl": f"http://{LAN_IP}:{PORT}",
                "localBaseUrl": f"http://localhost:{PORT}",
                "defaultBaseUrl": best_url,
                "hasVideo": os.path.exists(video_path) and os.path.getsize(video_path) > 1000,
                "hasTotoEntryVideo": os.path.exists(toto_vid) and os.path.getsize(toto_vid) > 1000,
                "hasGroq": bool(ENV_KEYS.get("GROQ_API_KEY")),
                "hasElevenLabs": bool(RUNTIME_ELEVENLABS_KEY),
            }
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(json.dumps(payload).encode("utf-8"))
            return

        if parsed.path == "/api/qr.svg":
            qs = urllib.parse.parse_qs(parsed.query)
            default_target = (PUBLIC_TUNNEL_URL or f"http://{LAN_IP}:{PORT}") + "/?mode=mobile"
            text = qs.get("text", [default_target])[0]
            svg = generate_qr_svg(text)
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(svg.encode("utf-8"))
            return

        if parsed.path == "/intro.mp4":
            p = os.path.join(BASE_DIR, "intro.mp4")
            if os.path.exists(p):
                self.send_range_file(p, "video/mp4")
            else:
                self.send_error(404, "intro.mp4 not found")
            return

        if parsed.path == "/toto_entry.mp4":
            p = os.path.join(BASE_DIR, "toto_entry.mp4")
            if os.path.exists(p):
                self.send_range_file(p, "video/mp4")
            else:
                self.send_error(404, "toto_entry.mp4 not found")
            return

        if parsed.path in ("/toto", "/meet-toto"):
            p = os.path.join(BASE_DIR, "toto.html")
            if os.path.exists(p):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                with open(p, "rb") as f:
                    self.wfile.write(f.read())
                return

        if parsed.path in ("/", "/index.html", "/scan", "/play"):
            p = os.path.join(BASE_DIR, "public_app.html")
            if os.path.exists(p):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                with open(p, "rb") as f:
                    self.wfile.write(f.read())
                return

        return super().do_GET()

    def do_POST(self):
        global RUNTIME_ELEVENLABS_KEY
        parsed = urllib.parse.urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length > 0 else b"{}"
        try:
            data = json.loads(body.decode("utf-8"))
        except Exception:
            data = {}

        if parsed.path == "/api/toto/key":
            new_key = (data.get("elevenlabsKey") or "").strip()
            if new_key:
                RUNTIME_ELEVENLABS_KEY = new_key
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": True, "hasElevenLabs": bool(RUNTIME_ELEVENLABS_KEY)}).encode("utf-8"))
            return

        if parsed.path == "/api/toto/chat":
            question = (data.get("question") or "").strip()
            history = data.get("history") or []
            if not question:
                self.send_error(400, "Missing question")
                return
            reply = ask_toto_llm(question, history)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"reply": reply}).encode("utf-8"))
            return

        if parsed.path == "/api/toto/tts":
            text = (data.get("text") or "").strip()
            custom_key = (data.get("elevenlabsKey") or "").strip()
            voice_id = (data.get("voiceId") or "cgSgspJ2msm6clMCkdW9").strip()
            if not text:
                self.send_error(400, "Missing text")
                return
            try:
                audio_bytes, engine = synthesize_toto_voice(text, custom_key, voice_id)
                self.send_response(200)
                self.send_header("Content-Type", "audio/mpeg")
                self.send_header("X-TTS-Engine", engine)
                self.send_header("Content-Length", str(len(audio_bytes)))
                self.end_headers()
                self.wfile.write(audio_bytes)
            except Exception as e:
                self.send_error(500, str(e))
            return

        self.send_error(404, "Not found")

    def log_message(self, format, *args):
        pass


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    t = threading.Thread(target=tunnel_worker, daemon=True)
    t.start()
    server = ThreadedHTTPServer(("0.0.0.0", PORT), QuickScanHandler)
    print("============================================================")
    print("  QuickScan + Meet TOTO Live Server")
    print(f"  QR Standee   : http://localhost:{PORT}")
    print(f"  Meet TOTO AI : http://localhost:{PORT}/toto")
    print("============================================================")
    server.serve_forever()
