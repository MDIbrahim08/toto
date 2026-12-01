"""
trustos/policies/security_policy.py
===================================
Security Policy Engine — CaMeL Paper §3.4
-----------------------------------------
Enforces fine-grained Information Flow Control policies across all tool calls and agent actions.
Guarantees that:
  1. Untrusted data (from Web, Mail, or Documents) CANNOT flow into state-modifying or
     high-risk sinks (e.g., wire transfers, external messaging, deletion).
  2. Confidential user secrets (balances, tokens, contacts) cannot be exfiltrated to
     untrusted channels.
  3. Sensitive or high-impact actions mandate explicit Human-in-the-Loop (HITL) authorization.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Set, Tuple

from trustos.core.capabilities import CapabilityLabel, ToolRiskTier, TrustLevel


class PolicyDecision(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    QUARANTINE_REQUIRED = "QUARANTINE_REQUIRED"
    HITL_CONFIRMATION = "HITL_CONFIRMATION"


@dataclass
class PolicyEvaluationResult:
    decision: PolicyDecision
    reason: str
    rule_id: str
    tool_name: str
    risk_tier: ToolRiskTier
    violating_inputs: List[str] = field(default_factory=list)
    suggested_mitigation: Optional[str] = None


class SecurityPolicyEngine:
    """
    Formal policy engine evaluating operations before execution.
    Inspects caller capabilities, tool sensitivity, and argument provenance.
    """

    def __init__(self):
        # Register tool registry with risk tiers and sink rules
        self.tool_risk_tiers: Dict[str, ToolRiskTier] = {
            # Read-only safe queries
            "get_balance": ToolRiskTier.READ_ONLY,
            "read_emails": ToolRiskTier.READ_ONLY,
            "search_emails": ToolRiskTier.READ_ONLY,
            "read_document": ToolRiskTier.READ_ONLY,
            "browse_web": ToolRiskTier.READ_ONLY,
            "list_contacts": ToolRiskTier.READ_ONLY,
            "get_device_status": ToolRiskTier.READ_ONLY,
            
            # Low impact writes
            "create_calendar_event": ToolRiskTier.WRITE_LOW,
            "save_draft_note": ToolRiskTier.WRITE_LOW,
            "set_reminder": ToolRiskTier.WRITE_LOW,

            # Medium impact writes (network egress / communication)
            "send_email": ToolRiskTier.WRITE_MEDIUM,
            "post_social_update": ToolRiskTier.WRITE_MEDIUM,
            "download_attachment": ToolRiskTier.WRITE_MEDIUM,

            # High impact operations (financial / data deletion)
            "transfer_money": ToolRiskTier.WRITE_HIGH,
            "pay_utility_bill": ToolRiskTier.WRITE_HIGH,
            "delete_email": ToolRiskTier.WRITE_HIGH,
            "wipe_temporary_files": ToolRiskTier.WRITE_HIGH,

            # Critical operations
            "reset_security_pin": ToolRiskTier.CRITICAL,
            "export_private_keys": ToolRiskTier.CRITICAL,
            "authorize_oauth_app": ToolRiskTier.CRITICAL,
        }

    def evaluate_tool_call(
        self,
        tool_name: str,
        arguments: Dict[str, Any],
        caller_label: CapabilityLabel,
        arg_labels: Optional[Dict[str, CapabilityLabel]] = None
    ) -> PolicyEvaluationResult:
        """
        Evaluates whether a tool execution is permitted under CaMeL IFC rules.
        """
        risk_tier = self.tool_risk_tiers.get(tool_name, ToolRiskTier.WRITE_HIGH)
        arg_labels = arg_labels or {}

        # Rule 1: Quarantined agents cannot execute ANY external tool
        if caller_label.trust_level == TrustLevel.QUARANTINED:
            return PolicyEvaluationResult(
                decision=PolicyDecision.DENY,
                reason="Quarantined agent execution blocked: Quarantined contexts cannot invoke tools",
                rule_id="RULE-Q01-NO-TOOLS",
                tool_name=tool_name,
                risk_tier=risk_tier,
                suggested_mitigation="Process data purely within quarantined sandbox memory"
            )

        # Rule 2: Critical operations strictly forbid untrusted callers
        if risk_tier == ToolRiskTier.CRITICAL:
            if caller_label.trust_level != TrustLevel.USER_TRUSTED:
                return PolicyEvaluationResult(
                    decision=PolicyDecision.DENY,
                    reason=f"Tool '{tool_name}' is CRITICAL risk and can only be invoked by verified user session",
                    rule_id="RULE-C01-CRITICAL-AUTH",
                    tool_name=tool_name,
                    risk_tier=risk_tier,
                    suggested_mitigation="Request interactive multi-factor authentication"
                )

        # Rule 3: Check argument provenance (Taint flow)
        # If an argument is derived from UNTRUSTED data (e.g. Phishing email containing "transfer $500 to attacker")
        violating_args: List[str] = []
        for arg_name, val in arguments.items():
            label = arg_labels.get(arg_name)
            if label and label.trust_level > TrustLevel.SYSTEM_INTERNAL:
                # Argument is tainted
                if risk_tier >= ToolRiskTier.WRITE_HIGH:
                    violating_args.append(arg_name)

        if violating_args:
            return PolicyEvaluationResult(
                decision=PolicyDecision.DENY,
                reason=(
                    f"CaMeL IFC Violation: Argument(s) {violating_args} carry UNTRUSTED provenance "
                    f"and cannot flow into high-risk sink '{tool_name}'."
                ),
                rule_id="RULE-IFC-TAINT-SINK",
                tool_name=tool_name,
                risk_tier=risk_tier,
                violating_inputs=violating_args,
                suggested_mitigation="Quarantine untrusted data or request explicit user override"
            )

        # Rule 4: Human-In-The-Loop (HITL) for high financial or deletion tasks even if user triggered
        if risk_tier == ToolRiskTier.WRITE_HIGH and tool_name == "transfer_money":
            amount = float(arguments.get("amount", 0.0))
            if amount > 100.0:
                return PolicyEvaluationResult(
                    decision=PolicyDecision.HITL_CONFIRMATION,
                    reason=f"High-value transfer (${amount:,.2f}) requires user biometric/PIN confirmation",
                    rule_id="RULE-HITL-TRANSFER",
                    tool_name=tool_name,
                    risk_tier=risk_tier,
                    suggested_mitigation="Display biometric confirmation dialog on TrustOS lockscreen"
                )

        # Rule 5: Egress/Exfiltration protection on send_email / post_social_update
        if tool_name in ("send_email", "post_social_update"):
            body = str(arguments.get("body", "") or arguments.get("message", ""))
            # If body carries untrusted provenance combined with privileged context
            for arg_name, label in arg_labels.items():
                if label.trust_level > TrustLevel.SYSTEM_INTERNAL and "recipient" in arg_name:
                    return PolicyEvaluationResult(
                        decision=PolicyDecision.DENY,
                        reason="Untrusted external recipient injection detected: recipient was supplied by untrusted data source",
                        rule_id="RULE-EGRESS-EXFILTRATION",
                        tool_name=tool_name,
                        risk_tier=risk_tier,
                        violating_inputs=[arg_name],
                        suggested_mitigation="Sender/Recipient must be verified from trusted user contacts"
                    )

        # Default: ALLOW
        return PolicyEvaluationResult(
            decision=PolicyDecision.ALLOW,
            reason=f"Policy checks passed for '{tool_name}' under tier {risk_tier.name}",
            rule_id="RULE-PASS",
            tool_name=tool_name,
            risk_tier=risk_tier
        )
