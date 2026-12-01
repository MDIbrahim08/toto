import os
import urllib.request
import json

KEY = os.environ.get("ELEVENLABS_API_KEY", "")
if not KEY:
    raise SystemExit("Set ELEVENLABS_API_KEY in environment or .env before running.")
req = urllib.request.Request(
    "https://api.elevenlabs.io/v1/user/subscription",
    headers={"xi-api-key": KEY}
)
try:
    with urllib.request.urlopen(req, timeout=10) as r:
        sub = json.loads(r.read().decode("utf-8"))
        print("ElevenLabs sub:", sub.get("tier"), "chars:", sub.get("character_count"), "/", sub.get("character_limit"))
except Exception as e:
    print("ElevenLabs error:", e)

