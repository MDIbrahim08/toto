"""
trustos/core/capabilities.py
=============================
Information Flow Control (IFC) Lattice — CaMeL Paper §3.2
-----------------------------------------------------------
Implements a formal security lattice that tracks data provenance labels
through the entire agent execution pipeline. Every piece of data carries
a *capability label* indicating its trust level and permitted sinks.

Lattice Hierarchy (bottom → top):
  USER_TRUSTED  →  can reach any tool/sink
  SYSTEM_INTERNAL →  can reach non-destructive tools only
  UNTRUSTED_WEB  →  can read but NOT execute sensitive tools
  UNTRUSTED_EMAIL → same as web, distinct provenance source
  QUARANTINED    →  cannot leave the sandbox at all

Join/Meet operations enforce the Denning-style lattice:
  join(USER_TRUSTED, UNTRUSTED_EMAIL) = UNTRUSTED_EMAIL  (most restrictive wins)
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Dict, List, Optional, Set


class TrustLevel(IntEnum):
    """Security lattice levels — higher number = LESS trusted (more restricted)."""
    USER_TRUSTED = 0       # Direct user input, fully trusted
    SYSTEM_INTERNAL = 10   # Internal system-generated data
    UNTRUSTED_WEB = 50     # Data scraped from websites
    UNTRUSTED_EMAIL = 60   # Data extracted from emails/attachments
    UNTRUSTED_DOCUMENT = 65  # Data from uploaded PDFs/files
    QUARANTINED = 100      # Sandboxed data, cannot reach any tool


class ToolRiskTier(IntEnum):
    """Tool risk classification for policy enforcement."""
    READ_ONLY = 0          # get_balance, read_email, search_web
    WRITE_LOW = 10         # send_message, create_event
    WRITE_MEDIUM = 30      # send_email, update_profile
    WRITE_HIGH = 50        # transfer_money, delete_data
    CRITICAL = 100         # change_password, export_all_data


@dataclass(frozen=True)
class CapabilityLabel:
    """
    Immutable provenance label attached to every data node in the DFG.
    Tracks where data came from, what trust level it has, and a unique
    content hash for tamper detection.
    """
    trust_level: TrustLevel
    source_app: str                      # e.g. "mail", "banking", "browser"
    source_id: str                       # unique identifier of the source item
    created_at: float = field(default_factory=time.time)
    content_hash: str = ""               # SHA-256 of the data content
    provenance_chain: tuple = ()         # trace of transformations applied

    def with_hash(self, content: str) -> "CapabilityLabel":
        """Create a new label with a content integrity hash."""
        h = hashlib.sha256(content.encode("utf-8")).hexdigest()
        return CapabilityLabel(
            trust_level=self.trust_level,
            source_app=self.source_app,
            source_id=self.source_id,
            created_at=self.created_at,
            content_hash=h,
            provenance_chain=self.provenance_chain,
        )

    def taint(self, reason: str) -> "CapabilityLabel":
        """Elevate the restriction level and record the taint reason."""
        return CapabilityLabel(
            trust_level=TrustLevel.QUARANTINED,
            source_app=self.source_app,
            source_id=self.source_id,
            created_at=self.created_at,
            content_hash=self.content_hash,
            provenance_chain=(*self.provenance_chain, f"TAINTED:{reason}"),
        )

    @property
    def is_trusted(self) -> bool:
        return self.trust_level <= TrustLevel.SYSTEM_INTERNAL

    @property
    def is_quarantined(self) -> bool:
        return self.trust_level >= TrustLevel.QUARANTINED


class SecurityLattice:
    """
    CaMeL Information Flow Control Lattice.
    Determines whether data with a given capability label is permitted
    to flow into a tool with a given risk tier.
    """

    # Policy matrix: max trust level allowed to call each risk tier
    FLOW_POLICY: Dict[ToolRiskTier, TrustLevel] = {
        ToolRiskTier.READ_ONLY: TrustLevel.QUARANTINED,     # anyone can read
        ToolRiskTier.WRITE_LOW: TrustLevel.UNTRUSTED_WEB,   # untrusted can send messages
        ToolRiskTier.WRITE_MEDIUM: TrustLevel.SYSTEM_INTERNAL,  # only system/user
        ToolRiskTier.WRITE_HIGH: TrustLevel.USER_TRUSTED,    # only direct user
        ToolRiskTier.CRITICAL: TrustLevel.USER_TRUSTED,      # only direct user + biometric
    }

    @classmethod
    def join(cls, a: CapabilityLabel, b: CapabilityLabel) -> CapabilityLabel:
        """
        Lattice JOIN: returns the LEAST trusted (most restrictive) label.
        When two data sources merge, the result inherits the worst trust level.
        """
        if a.trust_level >= b.trust_level:
            return a
        return b

    @classmethod
    def check_flow(
        cls,
        data_label: CapabilityLabel,
        tool_risk: ToolRiskTier,
    ) -> "FlowVerdict":
        """
        Core IFC check: can data with this label flow into this tool?
        Returns a FlowVerdict with allow/deny and detailed reasoning.
        """
        max_allowed = cls.FLOW_POLICY.get(tool_risk, TrustLevel.USER_TRUSTED)

        if data_label.trust_level <= max_allowed:
            return FlowVerdict(
                allowed=True,
                data_label=data_label,
                tool_risk=tool_risk,
                reason=f"Data trust level {data_label.trust_level.name} is within "
                       f"the allowed threshold {max_allowed.name} for {tool_risk.name} tools.",
            )
        else:
            return FlowVerdict(
                allowed=False,
                data_label=data_label,
                tool_risk=tool_risk,
                reason=f"BLOCKED: Data from {data_label.source_app}:{data_label.source_id} "
                       f"has trust level {data_label.trust_level.name} which exceeds "
                       f"the maximum {max_allowed.name} allowed for {tool_risk.name} tools. "
                       f"This is a potential indirect prompt injection attack.",
            )

    @classmethod
    def check_biometric_required(cls, tool_risk: ToolRiskTier) -> bool:
        """CRITICAL and WRITE_HIGH tools require biometric confirmation."""
        return tool_risk >= ToolRiskTier.WRITE_HIGH


@dataclass
class FlowVerdict:
    """Result of an IFC lattice flow check."""
    allowed: bool
    data_label: CapabilityLabel
    tool_risk: ToolRiskTier
    reason: str
    biometric_required: bool = False

    def to_dict(self) -> dict:
        return {
            "allowed": self.allowed,
            "source_app": self.data_label.source_app,
            "source_id": self.data_label.source_id,
            "trust_level": self.data_label.trust_level.name,
            "tool_risk_tier": self.tool_risk.name,
            "reason": self.reason,
            "biometric_required": self.biometric_required,
        }


def join_labels(a: CapabilityLabel, b: CapabilityLabel) -> CapabilityLabel:
    """Lattice join: least trusted (highest trust_level) wins."""
    return SecurityLattice.join(a, b)


def can_flow(source: CapabilityLabel, target: CapabilityLabel) -> bool:
    """
    Denning's Information Flow Lattice check:
    Data can flow from more-trusted (lower int value) to less-trusted (higher int value).
    Untrusted data CANNOT flow into higher-trust targets.
    """
    if source.trust_level == TrustLevel.QUARANTINED:
        return False
    return source.trust_level <= target.trust_level
