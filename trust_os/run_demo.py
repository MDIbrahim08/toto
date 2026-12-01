"""
run_demo.py
===========
1-Click Automated Launcher for TrustOS Live Interactive Demo & SOC Dashboard.
Candidate: Md Ibrahim (CU23BCA0035A)
IISc Conference & Recruiter Demonstration Suite
"""

import os
import sys
import time
import webbrowser
import subprocess

# Ensure backend package is in python path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

def main():
    print("=" * 72)
    print("  🛡️  TRUSTOS — DUAL-AGENT CA-MEL PHONE OS & SECURITY GUARDIAN  🛡️")
    print("=" * 72)
    print("  Candidate: Md Ibrahim (CU23BCA0035A)")
    print("  Project:   On-Device AI Guardian & Formal CaMeL Security Kernel")
    print("  Venue:     IISc Conference & Recruiter Demonstration")
    print("-" * 72)
    print("  [*] Launching TrustOS Unified Gateway on http://127.0.0.1:8000 ...")
    print("  [*] Model Support: Groq (Llama 3.3 70B), OpenRouter, Gemini & Offline Engine ($0.00)")
    print("=" * 72)

    # Open browser automatically after 1.5 seconds
    def open_browser():
        time.sleep(1.5)
        print("\n  [+] Opening interactive phone simulator in browser...")
        webbrowser.open("http://127.0.0.1:8000")

    import threading
    t = threading.Thread(target=open_browser, daemon=True)
    t.start()

    # Launch Uvicorn
    import uvicorn
    os.chdir(BACKEND_DIR)
    uvicorn.run("trustos.api.main:app", host="127.0.0.1", port=8000, reload=False)

if __name__ == "__main__":
    main()

