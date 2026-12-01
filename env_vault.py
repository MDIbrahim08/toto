"""
env_vault.py
============
Encrypts and decrypts .env files using AES-256-GCM + PBKDF2-HMAC-SHA256 (600,000 iterations).
Plaintext .env files are excluded by .gitignore; only .env.enc is committed.

Usage:
  python env_vault.py decrypt --passphrase "<YOUR_PASSPHRASE>"
  python env_vault.py encrypt --passphrase "<YOUR_PASSPHRASE>"
"""

import argparse
import base64
import getpass
import json
import os
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

TARGETS = ["trust_os", "qr_trap"]


def derive_key(passphrase: str, salt: bytes, iterations: int = 600_000) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(passphrase.encode("utf-8"))


def encrypt_all(passphrase: str):
    root = os.path.dirname(os.path.abspath(__file__))
    for sub in TARGETS:
        env_path = os.path.join(root, sub, ".env")
        enc_path = os.path.join(root, sub, ".env.enc")
        if not os.path.exists(env_path):
            continue
        with open(env_path, "rb") as f:
            pt = f.read()
        salt = secrets.token_bytes(16)
        nonce = secrets.token_bytes(12)
        key = derive_key(passphrase, salt)
        ct = AESGCM(key).encrypt(nonce, pt, None)
        with open(enc_path, "w", encoding="utf-8") as f:
            json.dump({
                "kdf": "PBKDF2-HMAC-SHA256",
                "iterations": 600_000,
                "cipher": "AES-256-GCM",
                "salt_b64": base64.b64encode(salt).decode("ascii"),
                "nonce_b64": base64.b64encode(nonce).decode("ascii"),
                "ciphertext_b64": base64.b64encode(ct).decode("ascii"),
            }, f, indent=2)
        print(f"[+] Encrypted {sub}/.env -> {sub}/.env.enc")


def decrypt_all(passphrase: str):
    root = os.path.dirname(os.path.abspath(__file__))
    for sub in TARGETS:
        enc_path = os.path.join(root, sub, ".env.enc")
        env_path = os.path.join(root, sub, ".env")
        if not os.path.exists(enc_path):
            continue
        with open(enc_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        salt = base64.b64decode(data["salt_b64"])
        nonce = base64.b64decode(data["nonce_b64"])
        ct = base64.b64decode(data["ciphertext_b64"])
        key = derive_key(passphrase, salt, data.get("iterations", 600_000))
        pt = AESGCM(key).decrypt(nonce, ct, None)
        with open(env_path, "wb") as f:
            f.write(pt)
        print(f"[+] Decrypted {sub}/.env.enc -> {sub}/.env")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TrustOS / Toto .env AES-256-GCM Vault")
    parser.add_argument("action", choices=["encrypt", "decrypt"])
    parser.add_argument("--passphrase", default=None)
    args = parser.parse_args()
    pw = args.passphrase or getpass.getpass("Vault passphrase: ")
    if args.action == "encrypt":
        encrypt_all(pw)
    else:
        decrypt_all(pw)
