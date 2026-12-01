"""
trustos/interpreter/sandbox.py
==============================
Capability-Aware Sandboxed Interpreter — CaMeL Paper §3.3 & §4.3
----------------------------------------------------------------
Provides secure, isolated execution of agent-generated plans and tool invocations.
Features:
  1. AST Pre-execution Validation: Inspects syntax tree to reject forbidden builtins,
     arbitrary code execution (`eval`, `exec`, `__import__`), reflection escapes.
  2. Capability & Policy Interception: Before executing any tool, interrogates the
     SecurityPolicyEngine and validates Information Flow Control (IFC) lattice labels.
  3. Dynamic DFG Telemetry: Automatically adds nodes and causal edges to the Data Flow Graph.
  4. Enclave Audit Logging: Signs every step with the Hardware Secure Enclave.
"""

from __future__ import annotations

import ast
import traceback
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Set

from trustos.core.capabilities import CapabilityLabel, TrustLevel
from trustos.core.crypto_enclave import SecureEnclave
from trustos.core.data_flow_graph import DataFlowGraph, DFGNodeType
from trustos.policies.security_policy import PolicyDecision, SecurityPolicyEngine


# Forbidden builtins and attributes to prevent sandbox escapes
FORBIDDEN_CALLS: Set[str] = {
    "eval", "exec", "__import__", "compile", "globals", "locals",
    "getattr", "setattr", "delattr", "hasattr", "open", "input"
}

FORBIDDEN_MODULES: Set[str] = {
    "os", "sys", "subprocess", "socket", "urllib", "requests",
    "shutil", "importlib", "pickle", "ctypes"
}


@dataclass
class ExecutionResult:
    success: bool
    output: Any
    error: Optional[str] = None
    policy_blocked: bool = False
    policy_reason: Optional[str] = None
    execution_time_ms: float = 0.0
    nodes_created: List[str] = field(default_factory=list)


class ASTSecurityVisitor(ast.NodeVisitor):
    """Inspects code syntax trees to detect unsafe operations before execution."""

    def __init__(self):
        self.violations: List[str] = []

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            if alias.name in FORBIDDEN_MODULES:
                self.violations.append(f"Forbidden module import: {alias.name}")
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        if node.module in FORBIDDEN_MODULES:
            self.violations.append(f"Forbidden module import from: {node.module}")
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_CALLS:
                self.violations.append(f"Forbidden function invocation: {node.func.id}()")
        elif isinstance(node.func, ast.Attribute):
            if node.func.attr.startswith("__"):
                self.violations.append(f"Forbidden dunder access: {node.func.attr}")
        self.generic_visit(node)

    def visit_Attribute(self, node: ast.Attribute):
        if node.attr in ("__globals__", "__subclasses__", "__builtins__", "__class__"):
            self.violations.append(f"Sandbox escape attempt via dunder attribute: {node.attr}")
        self.generic_visit(node)


class SandboxedInterpreter:
    """
    Controlled environment executing agent plans and tools under strict IFC observation.
    """

    def __init__(
        self,
        policy_engine: SecurityPolicyEngine,
        dfg: DataFlowGraph,
        enclave: SecureEnclave
    ):
        self.policy_engine = policy_engine
        self.dfg = dfg
        self.enclave = enclave
        self._tool_registry: Dict[str, Callable] = {}

    def register_tool(self, name: str, func: Callable):
        """Registers an authorized application tool in the sandbox environment."""
        self._tool_registry[name] = func

    def execute_tool_call(
        self,
        tool_name: str,
        arguments: Dict[str, Any],
        caller_label: CapabilityLabel,
        arg_labels: Optional[Dict[str, CapabilityLabel]] = None,
        parent_dfg_node_id: Optional[str] = None
    ) -> ExecutionResult:
        """
        Executes a registered tool call with policy checks, DFG tracking, and Enclave signing.
        """
        arg_labels = arg_labels or {}

        # 1. Evaluate Security Policy
        policy_res = self.policy_engine.evaluate_tool_call(
            tool_name=tool_name,
            arguments=arguments,
            caller_label=caller_label,
            arg_labels=arg_labels
        )

        # 2. Add DFG Node for tool invocation attempt
        invoc_node_id = self.dfg.add_node(
            node_type=DFGNodeType.TOOL_CALL,
            label=f"Call {tool_name}",
            trust_level=caller_label.trust_level,
            source=f"interpreter:{tool_name}",
            data={
                "tool": tool_name,
                "arguments": arguments,
                "decision": policy_res.decision.value
            }
        )
        if parent_dfg_node_id:
            self.dfg.add_edge(parent_dfg_node_id, invoc_node_id, label="invokes")

        # 3. Log to Hardware Enclave
        self.enclave.log_event("POLICY_EVAL", {
            "tool": tool_name,
            "decision": policy_res.decision.value,
            "rule": policy_res.rule_id,
            "caller_trust": caller_label.trust_level.name
        })

        if policy_res.decision in (PolicyDecision.DENY, PolicyDecision.QUARANTINE_REQUIRED):
            # Blocked by CaMeL Policy
            self.enclave.log_event("TOOL_EXECUTION_BLOCKED", {
                "tool": tool_name,
                "reason": policy_res.reason
            })
            return ExecutionResult(
                success=False,
                output=None,
                error=policy_res.reason,
                policy_blocked=True,
                policy_reason=policy_res.reason,
                nodes_created=[invoc_node_id]
            )

        if policy_res.decision == PolicyDecision.HITL_CONFIRMATION:
            # Human confirmation required
            return ExecutionResult(
                success=False,
                output=None,
                error=policy_res.reason,
                policy_blocked=True,
                policy_reason=f"ACTION_SUSPENDED: {policy_res.reason}",
                nodes_created=[invoc_node_id]
            )

        # 4. Check tool availability
        if tool_name not in self._tool_registry:
            return ExecutionResult(
                success=False,
                output=None,
                error=f"Unregistered tool: '{tool_name}'",
                nodes_created=[invoc_node_id]
            )

        # 5. Execute safe registered function
        try:
            tool_fn = self._tool_registry[tool_name]
            result = tool_fn(**arguments)

            # Record success output in DFG
            output_node_id = self.dfg.add_node(
                node_type=DFGNodeType.DATA_OUTPUT,
                label=f"Output: {tool_name}",
                trust_level=caller_label.trust_level,
                source=tool_name,
                data={"result": str(result)[:200]}
            )
            self.dfg.add_edge(invoc_node_id, output_node_id, label="produces")

            self.enclave.log_event("TOOL_EXECUTION_SUCCESS", {
                "tool": tool_name,
                "node_id": output_node_id
            })

            return ExecutionResult(
                success=True,
                output=result,
                nodes_created=[invoc_node_id, output_node_id]
            )
        except Exception as e:
            err_msg = f"{type(e).__name__}: {str(e)}"
            return ExecutionResult(
                success=False,
                output=None,
                error=err_msg,
                nodes_created=[invoc_node_id]
            )

    def validate_code_snippet(self, code: str) -> Tuple[bool, List[str]]:
        """Static AST scan on code snippets."""
        try:
            tree = ast.parse(code)
            visitor = ASTSecurityVisitor()
            visitor.visit(tree)
            if visitor.violations:
                return False, visitor.violations
            return True, []
        except SyntaxError as e:
            return False, [f"SyntaxError: {str(e)}"]
