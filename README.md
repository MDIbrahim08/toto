# Toto — TrustOS On-Device AI Cyber Guardian

![Python](https://img.shields.io/badge/Python-3.11%2B-1F2937?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-Unified%20Gateway-1F2937?style=flat-square)
![Security](https://img.shields.io/badge/Architecture-CaMeL%20Dual--Agent%20IFC-1F2937?style=flat-square)
![Vault](https://img.shields.io/badge/Secrets-AES--256--GCM%20Encrypted-1F2937?style=flat-square)

**Toto (TrustOS)** is a zero-permission, on-device AI security guardian designed to protect smartphone users from psychological panic scams, fraudulent payment links (`upi://pay`), OTP harvesting, and indirect prompt injection—without requiring bank logins, cloud email tokens, or invasive permissions.

---

## Live Deployment & Product Launch Demo (With Audio)

> **Live Site:** **[https://toto-trustos.netlify.app](https://toto-trustos.netlify.app)**  
> Auto-playing preview below. **[Watch Full Video with Sound on Netlify](https://toto-trustos.netlify.app/video)**

[![TrustOS & Toto Product Demo](trust_os/demo_preview.gif)](https://toto-trustos.netlify.app/video)

*(Watch with sound: [toto-trustos.netlify.app/video](https://toto-trustos.netlify.app/video) &bull; Direct MP4: [TrustOS_Product_Demo.mp4](https://toto-trustos.netlify.app/product-demo.mp4))*

---

## System Architecture

TrustOS implements the **CaMeL Dual-Agent Security Kernel** combined with **Dorothy Denning's Information Flow Control (IFC) Lattice** and a **Hardware Secure Enclave** simulation:

```mermaid
flowchart LR
    A["Untrusted SMS / Notification / QR"] --> B["Q-LLM (Quarantined Agent)<br/>Zero Tool Access"]
    B --> C["Information Flow Control (IFC)<br/>Capability & Trust Lattice"]
    C -->|Blocked / Tainted| D["10s Cognitive Cool-Down<br/>& Quarantine Vault"]
    C -->|Sanitized & Verified| E["P-LLM (Privileged Agent)<br/>Sandboxed Interpreter"]
    E --> F["Protected App Execution<br/>(Banking, Mail, Browser)"]
    C --> G["Secure Enclave<br/>SHA-256 HMAC Audit Chain"]
```

### Key Security Properties
- **Zero Bank / Email APIs:** Operates passively on incoming notifications and deep-links (`NotificationListenerService` in the native Kotlin Android agent).
- **Strict Agent Isolation:** The **Quarantined LLM (Q-LLM)** parses untrusted text with zero tool privileges; only the **Privileged LLM (P-LLM)** executes verified actions inside a sandboxed interpreter.
- **Tamper-Evident Audit Ledger:** Every security decision, Data Flow Graph (DFG) transition, and blocked payload is cryptographically signed and hash-chained (`prev_digest` -> `record_digest`) inside `trustos/core/crypto_enclave.py`.

---

## Unified Platform Modules

All interfaces run on a single unified FastAPI server (`http://127.0.0.1:8000`):

| Route | Module | Description |
|---|---|---|
| `/` | **Product Landing & Scroll Showcase** | 358-frame interactive scroll narrative, feature layers, and zero-knowledge enclave vaults. |
| `/toto` | **Toto Live Voice AI** | Real-time conversational cybersecurity companion with voice input/output. |
| `/qr` | **QuickScan Physical Standee** | Live SVG QR generator (`qr_svg.py`) for instant camera-to-Toto mobile onboarding. |
| `/soc` | **Live Autonomous SOC** | Interactive attack simulator, Data Flow Graph visualizer, and Enclave attestation verifier. |
| `/video` | **Cinema Launch Player** | Dedicated theater-mode viewer for `TrustOS_Product_Demo.mp4`. |
| `/mobile` | **Installable Mobile PWA** | Progressive Web App interface for mobile demonstrations. |

---

## Repository Structure

```text
toto/
├── trust_os/
│   ├── run_demo.py                     # Unified single-port FastAPI launcher (Port 8000)
│   ├── TrustOS_Product_Demo.mp4        # Product demo video with voiceover & audio
│   ├── android_agent/                  # Native Kotlin Android NotificationListener & Overlay
│   ├── backend/
│   │   ├── trustos/
│   │   │   ├── agents/                 # P-LLM, Q-LLM, and CaMeL Orchestrator
│   │   │   ├── apps/                   # Isolated Banking, Mail, Chat, Browser, Doc stores
│   │   │   ├── core/                   # SecureEnclave (SHA-256), IFC Capabilities, DFG, PrivacyShield
│   │   │   ├── policies/               # Formal Security Policy Engine
│   │   │   ├── interpreter/            # Sandboxed execution interpreter
│   │   │   └── api/                    # FastAPI routes, Landing, SOC Dashboard, PWA
│   │   └── tests/                      # CaMeL & IFC verification test suite
│   ├── .env.enc                        # AES-256-GCM encrypted environment secrets
│   └── .env.example                    # Environment variable template
├── qr_trap/
│   ├── server.py                       # Toto Voice AI & QuickScan backend handlers
│   ├── qr_svg.py                       # Dynamic vector QR code generator
│   ├── toto.html                       # Toto live voice interface
│   ├── .env.enc                        # AES-256-GCM encrypted environment secrets
│   └── .env.example                    # Environment variable template
└── env_vault.py                        # AES-256-GCM + PBKDF2-HMAC-SHA256 secret vault CLI
```

---

## Quick Start

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/MDIbrahim08/toto.git
cd toto
pip install -r trust_os/backend/requirements.txt
```

### 2. Configure Environment (Encrypted Vault or `.env.example`)
Plaintext `.env` files are excluded from version control. Restore your encrypted `.env` files locally using your vault passphrase:
```bash
python env_vault.py decrypt
```
Or create local `.env` files from the provided templates (`trust_os/.env.example`, `qr_trap/.env.example`). TrustOS also includes a built-in deterministic offline engine if no external LLM keys are configured.

### 3. Launch the Unified Server
```bash
python trust_os/run_demo.py
```
Open **`http://127.0.0.1:8000`** in your browser.

### 4. Run Security Kernel Tests
```bash
python trust_os/backend/tests/run_tests.py
```

---

## Author
**Md Ibrahim** (`CU23BCA0035A`) — TrustOS & Toto Dual-Agent Security Architecture
