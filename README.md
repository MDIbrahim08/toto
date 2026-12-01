# Toto — TrustOS On-Device AI Cyber Guardian

Zero-API, Zero-Permission On-Device AI Security Guardian & Dual-Agent CaMeL Kernel.

## Features
- **Unified FastAPI Gateway (`trust_os/run_demo.py`)** on `http://127.0.0.1:8000`
- **Toto Live Voice AI (`/toto`)** with natural speech & interactive cybersecurity education
- **QuickScan Physical QR Standee (`/qr`)** for instant mobile access
- **Live Autonomous SOC (`/soc`)** with CaMeL P-LLM / Q-LLM isolation, Data Flow Graph, and SHA-256 Hardware Enclave Audit Chain
- **Product Launch Video (`/video`)**

## Environment & Encrypted API Vault
Plaintext `.env` files are **never** committed to this repository.
API keys are stored encrypted with **AES-256-GCM + PBKDF2-HMAC-SHA256 (600,000 iterations)** in:
- `trust_os/.env.enc`
- `qr_trap/.env.enc`

To decrypt your local `.env` files after cloning:
```bash
python env_vault.py decrypt
```
Or copy `trust_os/.env.example` / `qr_trap/.env.example` to `.env` and fill in your own API keys.

## Running Locally
```bash
python trust_os/run_demo.py
```
Then open `http://127.0.0.1:8000`.
