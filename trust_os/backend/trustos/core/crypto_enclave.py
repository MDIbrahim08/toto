"""
trustos/core/crypto_enclave.py
==============================
Hardware Crypto Enclave Simulation — CaMeL Paper §4.2 & §5.3
-------------------------------------------------------------
Simulates a Hardware Security Module (HSM) / Secure Enclave (e.g. Apple Secure Enclave,
AWS Nitro Enclave, ARM TrustZone) that:
  1. Holds the master root of trust and enclave private signing keys completely isolated
     from LLM agents and the interpreter.
  2. Generates cryptographic Attestation Reports verifying kernel integrity.
  3. Signs every security decision, DFG state transition, and tool invocation with an
     immutable SHA-256 HMAC / Ed25519-style signature chain (Tamper-Evident Audit Log).
  4. Verifies signatures and validates that no audit trail entry has been modified or excised.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Tuple


@dataclass(frozen=True)
class EnclaveAttestationReport:
    """Cryptographic attestation certifying enclave integrity."""
    enclave_id: str
    firmware_version: str
    pcr_digest: str  # Platform Configuration Register hash
    public_key_b64: str
    issued_at: float
    signature: str


@dataclass
class AuditRecord:
    """An immutable, tamper-evident log entry within the Enclave's log chain."""
    index: int
    timestamp: float
    event_type: str  # e.g., "IFC_VERIFY", "AGENT_INVOKE", "POLICY_BLOCKED", "TOOL_EXEC"
    payload: Dict[str, Any]
    prev_digest: str
    record_digest: str
    signature: str


class SecureEnclave:
    """
    Simulated Hardware Secure Enclave.
    Guarantees that sensitive signing keys never leak to untrusted agents or prompt context.
    """

    def __init__(self, enclave_id: Optional[str] = None):
        self.enclave_id = enclave_id or f"trustos-enclave-{secrets.token_hex(4)}"
        self.firmware_version = "TrustOS-SE-v2.4.0-formal-camel"
        # 256-bit isolated master enclave secret
        self._master_secret = secrets.token_bytes(32)
        self._enclave_seed = secrets.token_bytes(32)
        # Platform Configuration Register (PCR) measuring kernel integrity
        self._pcr_digest = hashlib.sha256(
            f"TrustOS-Kernel-v2:{self.firmware_version}".encode()
        ).hexdigest()
        
        # Tamper-evident hash-chained audit log
        self._audit_chain: List[AuditRecord] = []
        self._last_digest = "0" * 64

        # Initial genesis log entry
        self.log_event("ENCLAVE_INIT", {
            "enclave_id": self.enclave_id,
            "pcr": self._pcr_digest,
            "status": "SECURE_BOOT_VERIFIED"
        })

    @property
    def public_identity(self) -> Dict[str, str]:
        """Public metadata about the enclave (safe to expose to frontend/API)."""
        pub_key_b64 = base64.b64encode(hashlib.sha256(self._master_secret).digest()).decode()
        return {
            "enclave_id": self.enclave_id,
            "firmware_version": self.firmware_version,
            "pcr_digest": self._pcr_digest,
            "public_key_fingerprint": pub_key_b64[:16] + "...",
            "audit_chain_length": str(len(self._audit_chain))
        }

    def generate_attestation(self) -> EnclaveAttestationReport:
        """Issues an attestation report validating the isolated hardware state."""
        now = time.time()
        pub_key_b64 = base64.b64encode(hashlib.sha256(self._master_secret).digest()).decode()
        msg = f"{self.enclave_id}:{self.firmware_version}:{self._pcr_digest}:{pub_key_b64}:{now}"
        signature = hmac.new(self._master_secret, msg.encode(), hashlib.sha256).hexdigest()

        return EnclaveAttestationReport(
            enclave_id=self.enclave_id,
            firmware_version=self.firmware_version,
            pcr_digest=self._pcr_digest,
            public_key_b64=pub_key_b64,
            issued_at=now,
            signature=signature
        )

    def log_event(self, event_type: str, payload: Dict[str, Any]) -> AuditRecord:
        """
        Appends an event to the cryptographically linked tamper-evident audit log.
        Each record hashes (index + timestamp + event_type + payload + prev_digest)
        and signs it with the enclave HMAC secret.
        """
        idx = len(self._audit_chain)
        ts = time.time()
        serialized_payload = json.dumps(payload, sort_keys=True, default=str)
        
        content_to_hash = f"{idx}:{ts}:{event_type}:{serialized_payload}:{self._last_digest}"
        record_digest = hashlib.sha256(content_to_hash.encode()).hexdigest()
        
        signature = hmac.new(
            self._master_secret,
            f"{record_digest}:{self._last_digest}".encode(),
            hashlib.sha256
        ).hexdigest()

        record = AuditRecord(
            index=idx,
            timestamp=ts,
            event_type=event_type,
            payload=payload,
            prev_digest=self._last_digest,
            record_digest=record_digest,
            signature=signature
        )

        self._audit_chain.append(record)
        self._last_digest = record_digest
        return record

    def get_audit_trail(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Returns the most recent audit records in JSON-serializable format."""
        return [
            {
                "index": r.index,
                "timestamp": r.timestamp,
                "event_type": r.event_type,
                "payload": r.payload,
                "prev_digest": r.prev_digest,
                "record_digest": r.record_digest,
                "signature": r.signature[:16] + "..."
            }
            for r in self._audit_chain[-limit:]
        ]

    def verify_integrity(self) -> Tuple[bool, str]:
        """
        Validates the entire audit log chain from genesis to head.
        Guarantees that no log entries were altered, inserted, or removed.
        """
        if not self._audit_chain:
            return False, "Audit chain is empty"

        expected_prev = "0" * 64
        for i, rec in enumerate(self._audit_chain):
            if rec.index != i:
                return False, f"Broken chain index at {i}: expected {i}, got {rec.index}"

            if rec.prev_digest != expected_prev:
                return False, f"Broken chain link at {i}: prev_digest mismatch"

            serialized_payload = json.dumps(rec.payload, sort_keys=True, default=str)
            content_to_hash = f"{rec.index}:{rec.timestamp}:{rec.event_type}:{serialized_payload}:{rec.prev_digest}"
            computed_digest = hashlib.sha256(content_to_hash.encode()).hexdigest()

            if computed_digest != rec.record_digest:
                return False, f"Record {i} digest corrupted"

            expected_sig = hmac.new(
                self._master_secret,
                f"{rec.record_digest}:{rec.prev_digest}".encode(),
                hashlib.sha256
            ).hexdigest()

            if expected_sig != rec.signature:
                return False, f"Record {i} signature invalid"

            expected_prev = rec.record_digest

        return True, f"All {len(self._audit_chain)} audit records cryptographically verified"
