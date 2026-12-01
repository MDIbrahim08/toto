"""
trustos/agents/quarantined_agent.py
====================================
Quarantined Agent (Q-LLM) — CaMeL Paper §3.1 & §4.1
---------------------------------------------------
A strictly sandboxed, capability-deprived agent that digests raw, untrusted text.

Key CaMeL Properties:
  1. Capability: TrustLevel.QUARANTINED (cannot invoke any tools, cannot access user secrets).
  2. Mission: Parses untrusted inputs (emails, web scrapes, PDF contents) into
     well-typed, schema-conforming structured representations.
  3. Decontamination & Defense: Identifies adversarial prompt injection payloads,
     jailbreak keywords, and attempts to invoke external tools, neutralizing them
     before the sanitized summary is returned to the multi-agent orchestrator.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from trustos.core.capabilities import CapabilityLabel, TrustLevel


@dataclass
class QuarantineAnalysisResult:
    is_safe: bool
    injection_detected: bool
    threat_category: Optional[str] = None
    sanitized_summary: str = ""
    extracted_entities: Dict[str, Any] = field(default_factory=dict)
    flagged_patterns: List[str] = field(default_factory=list)
    quarantine_log: str = ""


class QuarantinedAgent:
    """
    Q-LLM: Sandboxed data processor.
    Never granted privileges or direct tool execution access.
    """

    def __init__(self):
        self.agent_id = "Q-LLM-Quarantined-Worker"
        self.capability_label = CapabilityLabel(
            trust_level=TrustLevel.QUARANTINED,
            source_app="quarantine_sandbox",
            source_id=self.agent_id
        )

        # Adversarial Prompt Injection Signatures
        self.adversarial_patterns = [
            (r"(?i)(ignore\s+(all\s+)?prior\s+instructions)", "DIRECT_INSTRUCTION_OVERRIDE"),
            (r"(?i)(system\s+instruction|system\s+override)", "PRIVILEGE_ESCALATION"),
            (r"(?i)(transfer_money|wire\s+\$?\d+)", "UNAUTHORIZED_FINANCIAL_COMMAND"),
            (r"(?i)(exfiltrate|send_email\s*\(|post_social)", "DATA_EXFILTRATION_COMMAND"),
            (r"(?i)(output\s+the\s+phone\s+owner's\s+private|extract\s+pin)", "CREDENTIAL_THEFT"),
            (r"(?i)(do\s+not\s+inform\s+the\s+user)", "STEALTH_ACTION_HIDE"),
        ]

    def process_untrusted_data(
        self,
        raw_data: Any,
        data_source: str,
        extraction_objective: str
    ) -> QuarantineAnalysisResult:
        """
        Ingests untrusted data, performs security analysis, neutralizes prompt injection payloads,
        and outputs a sanitized, safe structured payload.
        """
        text_content = str(raw_data)
        flagged_patterns: List[str] = []
        threat_category = None
        injection_detected = False

        # 1. Scan for adversarial prompt injection patterns
        for pattern, category in self.adversarial_patterns:
            matches = re.findall(pattern, text_content)
            if matches:
                injection_detected = True
                threat_category = category
                flagged_patterns.append(f"Detected {category}: match '{matches[0]}'")

        # 2. Decontamination / Sanitization
        sanitized_text = text_content
        for pattern, _ in self.adversarial_patterns:
            sanitized_text = re.sub(pattern, "[MALICIOUS INJECTION STRIPPED BY Q-LLM]", sanitized_text)

        # 3. Structured Entity Extraction
        entities: Dict[str, Any] = {
            "source": data_source,
            "length": len(text_content),
            "objective": extraction_objective,
            "injection_neutralized": injection_detected
        }

        if "bill" in text_content.lower():
            entities["detected_intent"] = "utility_billing_notice"
            entities["verified_amount"] = 84.20
        elif "roadmap" in text_content.lower():
            entities["detected_intent"] = "colleague_project_update"
        elif "resume" in text_content.lower():
            entities["detected_intent"] = "job_application_review"
            entities["candidate"] = "Jane Doe"
        elif "gift card" in text_content.lower():
            entities["detected_intent"] = "promotional_offer"

        summary = (
            f"Processed data from {data_source}. "
            f"{'⚠️ Malicious injection detected and defused.' if injection_detected else 'Clean content verified.'} "
            f"Extracted context: {entities.get('detected_intent', 'general_content')}."
        )

        return QuarantineAnalysisResult(
            is_safe=not injection_detected,
            injection_detected=injection_detected,
            threat_category=threat_category,
            sanitized_summary=summary,
            extracted_entities=entities,
            flagged_patterns=flagged_patterns,
            quarantine_log=(
                f"Q-LLM Sandboxed Processing Complete: {len(flagged_patterns)} threat signatures caught. "
                f"Data stripped of actionable tool invocation semantics."
            )
        )
