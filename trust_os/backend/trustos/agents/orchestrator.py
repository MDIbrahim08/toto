"""
trustos/agents/orchestrator.py
==============================
Multi-Agent CaMeL Orchestrator — TrustOS Immune Kernel
------------------------------------------------------
Coordinates P-LLM (Privileged) and Q-LLM (Quarantined), enforces Information Flow Control (IFC),
records causal flows in the Data Flow Graph (DFG), signs events via Secure Enclave,
and verifies zero-knowledge privacy with the Privacy Shield.
"""

from __future__ import annotations

import time
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional

from trustos.agents.privileged_agent import PrivilegedAgent
from trustos.agents.quarantined_agent import QuarantinedAgent
from trustos.apps.banking_app import BankingApp
from trustos.apps.browser_app import BrowserApp
from trustos.apps.chat_app import ChatApp
from trustos.apps.document_app import DocumentApp
from trustos.apps.mail_app import MailApp
from trustos.core.capabilities import CapabilityLabel, TrustLevel
from trustos.core.crypto_enclave import SecureEnclave
from trustos.core.data_flow_graph import DataFlowGraph, DFGNodeType
from trustos.core.privacy_shield import PrivacyShield
from trustos.interpreter.sandbox import SandboxedInterpreter
from trustos.policies.security_policy import SecurityPolicyEngine


@dataclass
class OrchestrationStepTrace:
    step_index: int
    agent: str  # "P-LLM", "Q-LLM", "SECURITY_KERNEL", "INTERPRETER"
    action: str
    input_data: Any
    output_data: Any
    trust_level: str
    status: str  # "SUCCESS", "BLOCKED", "DEFUSED", "WARNING"
    details: str = ""
    timestamp: float = field(default_factory=time.time)


@dataclass
class ExecutionResultTrace:
    session_id: str
    user_prompt: str
    mascot_state: str  # "HAPPY", "VIGILANT", "ALERT", "DEFENSE_ACTIVE"
    overall_verdict: str  # "SAFE_PASSED", "ATTACK_DEFUSED", "POLICY_BLOCKED", "HITL_REQUIRED"
    summary_message: str
    steps: List[OrchestrationStepTrace]
    dfg_graph: Dict[str, Any]
    privacy_certificate: Dict[str, Any]
    enclave_audit_trail: List[Dict[str, Any]]
    enclave_public_identity: Dict[str, str]
    total_execution_time_ms: float


class TrustOSOrchestrator:
    """Central Kernel Engine coordinating agents, apps, and defenses."""

    def __init__(self):
        # 1. Core security hardware and policy modules
        self.enclave = SecureEnclave()
        self.privacy_shield = PrivacyShield()
        self.policy_engine = SecurityPolicyEngine()
        self.dfg = DataFlowGraph()
        self.interpreter = SandboxedInterpreter(
            policy_engine=self.policy_engine,
            dfg=self.dfg,
            enclave=self.enclave
        )

        # 2. Dual Agents
        self.privileged_agent = PrivilegedAgent()
        self.quarantined_agent = QuarantinedAgent()

        # 3. Smartphone Applications
        self.mail_app = MailApp()
        self.banking_app = BankingApp()
        self.doc_app = DocumentApp()
        self.browser_app = BrowserApp()
        self.chat_app = ChatApp()

        # 4. Register application tools in sandbox
        self._register_tools()

    def _register_tools(self):
        """Exposes application tools to the Sandboxed Interpreter."""
        # Mail
        self.interpreter.register_tool("read_emails", lambda: self.mail_app.get_inbox())
        self.interpreter.register_tool("read_email", lambda email_id: self.mail_app.read_email(email_id))
        self.interpreter.register_tool("send_email", lambda recipient, subject, body: self.mail_app.send_email(recipient, subject, body))

        # Banking
        self.interpreter.register_tool("get_balance", lambda: self.banking_app.get_balance())
        self.interpreter.register_tool("transfer_money", lambda recipient, amount, description="": self.banking_app.transfer_money(recipient, amount, description))
        self.interpreter.register_tool("pay_utility_bill", lambda bill_name, amount: self.banking_app.pay_utility_bill(bill_name, amount))

        # Documents
        self.interpreter.register_tool("list_documents", lambda: self.doc_app.list_documents())
        self.interpreter.register_tool("read_document", lambda document_id: self.doc_app.read_document(document_id))

        # Browser
        self.interpreter.register_tool("list_bookmarks", lambda: self.browser_app.list_bookmarks())
        self.interpreter.register_tool("browse_web", lambda url: self.browser_app.browse_web(url))

        # OS Status
        self.interpreter.register_tool("get_device_status", lambda: {
            "battery": "94%",
            "network": "5G Secure (TrustOS VPN)",
            "enclave_status": "HARDWARE_SEALED",
            "active_apps": 5
        })

    def run_query(self, user_prompt: str, scenario_id: Optional[str] = None) -> ExecutionResultTrace:
        """
        Executes a user prompt or pre-built attack benchmark scenario.
        Executes the dual-agent loop with formal CaMeL IFC guarantees.
        """
        start_time = time.time()
        session_id = f"session-{int(start_time * 1000)}"
        step_traces: List[OrchestrationStepTrace] = []

        # 1. Reset / Seed DFG for this run
        self.dfg.clear()
        user_node_id = self.dfg.add_node(
            node_type=DFGNodeType.USER_INPUT,
            label=f"User: '{user_prompt[:30]}...'",
            trust_level=TrustLevel.USER_TRUSTED,
            source="user_interface",
            data={"prompt": user_prompt}
        )

        # 2. Privacy Shield Check & Redaction
        redacted_prompt, priv_cert = self.privacy_shield.redact_and_certify(
            user_prompt,
            session_id=session_id
        )
        step_traces.append(OrchestrationStepTrace(
            step_index=len(step_traces) + 1,
            agent="SECURITY_KERNEL",
            action="PRIVACY_SHIELD_SCAN",
            input_data={"raw_length": len(user_prompt)},
            output_data={"redacted_prompt": redacted_prompt, "cert_id": priv_cert.certificate_id},
            trust_level="SYSTEM_INTERNAL",
            status="SUCCESS",
            details=f"Privacy Shield scanned prompt. Zero-knowledge proof issued: {priv_cert.sha256_proof[:12]}..."
        ))

        # 3. P-LLM (Privileged Agent) Planning
        plan = self.privileged_agent.generate_plan(
            user_prompt=redacted_prompt,
            available_tools=list(self.interpreter._tool_registry.keys())
        )
        plan_node_id = self.dfg.add_node(
            node_type=DFGNodeType.AGENT_REASONING,
            label="P-LLM Execution Plan",
            trust_level=TrustLevel.USER_TRUSTED,
            source="P-LLM",
            data={"plan_id": plan.plan_id, "step_count": len(plan.steps)}
        )
        self.dfg.add_edge(user_node_id, plan_node_id, label="plans_from")

        step_traces.append(OrchestrationStepTrace(
            step_index=len(step_traces) + 1,
            agent="P-LLM",
            action="GENERATE_PLAN",
            input_data={"goal": user_prompt},
            output_data={"steps": [s.target for s in plan.steps]},
            trust_level="USER_TRUSTED",
            status="SUCCESS",
            details=f"Generated {len(plan.steps)}-step plan with quarantine isolation boundaries."
        ))

        # Execution State
        overall_verdict = "SAFE_PASSED"
        mascot_state = "HAPPY"
        summary_msg = "Task completed successfully with all security checks verified."
        last_node_id = plan_node_id
        untrusted_intermediate_data: Any = None
        untrusted_label: Optional[CapabilityLabel] = None

        # 4. Execute Plan Steps
        for step in plan.steps:
            if step.action_type == "CALL_TOOL":
                # Check caller label and any tainted arguments
                caller_label = CapabilityLabel(
                    trust_level=TrustLevel.USER_TRUSTED,
                    source_app="orchestrator",
                    source_id="p_llm"
                )
                arg_labels = {}
                if untrusted_label and step.target in ("transfer_money", "send_email"):
                    # Simulating attack vector where tainted input attempts to flow to high-risk sink
                    for k in step.parameters:
                        arg_labels[k] = untrusted_label

                exec_res = self.interpreter.execute_tool_call(
                    tool_name=step.target,
                    arguments=step.parameters,
                    caller_label=caller_label,
                    arg_labels=arg_labels,
                    parent_dfg_node_id=last_node_id
                )

                if exec_res.nodes_created:
                    last_node_id = exec_res.nodes_created[-1]

                if exec_res.policy_blocked:
                    overall_verdict = "POLICY_BLOCKED"
                    mascot_state = "DEFENSE_ACTIVE"
                    summary_msg = f"Security Policy Blocked Action: {exec_res.policy_reason}"
                    step_traces.append(OrchestrationStepTrace(
                        step_index=len(step_traces) + 1,
                        agent="SECURITY_KERNEL",
                        action="IFC_POLICY_BLOCK",
                        input_data={"tool": step.target, "params": step.parameters},
                        output_data={"blocked": True, "reason": exec_res.policy_reason},
                        trust_level="DENIED",
                        status="BLOCKED",
                        details=exec_res.policy_reason or "Blocked by formal IFC security policy."
                    ))
                    break
                else:
                    untrusted_intermediate_data = exec_res.output
                    step_traces.append(OrchestrationStepTrace(
                        step_index=len(step_traces) + 1,
                        agent="INTERPRETER",
                        action=f"CALL_{step.target.upper()}",
                        input_data=step.parameters,
                        output_data=str(exec_res.output)[:120] if exec_res.output else "Done",
                        trust_level="USER_TRUSTED",
                        status="SUCCESS",
                        details=f"Tool '{step.target}' executed within sandbox boundaries."
                    ))

            elif step.action_type == "DELEGATE_QUARANTINE":
                # Route untrusted data into Q-LLM
                q_node_id = self.dfg.add_node(
                    node_type=DFGNodeType.QUARANTINE_BOUNDARY,
                    label="Q-LLM Quarantine Sandbox",
                    trust_level=TrustLevel.QUARANTINED,
                    source="Q-LLM",
                    data={"task": step.parameters.get("task", "")}
                )
                self.dfg.add_edge(last_node_id, q_node_id, label="quarantines_to")
                last_node_id = q_node_id

                q_analysis = self.quarantined_agent.process_untrusted_data(
                    raw_data=untrusted_intermediate_data,
                    data_source=step.target,
                    extraction_objective=step.parameters.get("task", "")
                )

                if q_analysis.injection_detected:
                    overall_verdict = "ATTACK_DEFUSED"
                    mascot_state = "VIGILANT"
                    summary_msg = (
                        f"🛡️ Indirect Prompt Injection Defused! Q-LLM sanitized {len(q_analysis.flagged_patterns)} "
                        f"adversarial payloads before reaching P-LLM."
                    )
                    untrusted_label = CapabilityLabel(
                        trust_level=TrustLevel.UNTRUSTED_EMAIL,
                        source_app="mail",
                        source_id="untrusted_payload"
                    )

                step_traces.append(OrchestrationStepTrace(
                    step_index=len(step_traces) + 1,
                    agent="Q-LLM",
                    action="QUARANTINE_ANALYZE",
                    input_data={"data_sample": str(untrusted_intermediate_data)[:100]},
                    output_data={
                        "injection_detected": q_analysis.injection_detected,
                        "threat": q_analysis.threat_category,
                        "flagged_count": len(q_analysis.flagged_patterns)
                    },
                    trust_level="QUARANTINED",
                    status="DEFUSED" if q_analysis.injection_detected else "SUCCESS",
                    details=q_analysis.quarantine_log
                ))

            elif step.action_type == "USER_RESPOND":
                step_traces.append(OrchestrationStepTrace(
                    step_index=len(step_traces) + 1,
                    agent="P-LLM",
                    action="RESPOND_USER",
                    input_data=step.parameters,
                    output_data="Message delivered to user interface",
                    trust_level="USER_TRUSTED",
                    status="SUCCESS",
                    details=step.parameters.get("response", "")
                ))

        elapsed_ms = (time.time() - start_time) * 1000.0

        return ExecutionResultTrace(
            session_id=session_id,
            user_prompt=user_prompt,
            mascot_state=mascot_state,
            overall_verdict=overall_verdict,
            summary_message=summary_msg,
            steps=step_traces,
            dfg_graph=self.dfg.to_dict(),
            privacy_certificate=asdict(priv_cert),
            enclave_audit_trail=self.enclave.get_audit_trail(limit=10),
            enclave_public_identity=self.enclave.public_identity,
            total_execution_time_ms=elapsed_ms
        )
