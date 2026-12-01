"""
trustos/core/data_flow_graph.py
================================
Dynamic Data Flow Graph (DFG) — CaMeL Paper §3.3
--------------------------------------------------
Tracks the causal flow of data through the entire multi-agent pipeline as a
directed acyclic graph (DAG). Each node represents a data variable or tool
invocation, and each edge represents a data dependency.

Key capabilities:
  - STRICT branch condition tracking: if an untrusted value controls a branch
    condition, ALL outputs of that branch inherit the tainted label.
  - Provenance chain: every transformation is recorded for audit.
  - Visual export: generates node/edge lists for frontend DAG visualization.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Set

from trustos.core.capabilities import CapabilityLabel, TrustLevel


class NodeType(str, Enum):
    DATA_SOURCE = "data_source"       # Raw data input (email body, web page, user query)
    EXTRACTION = "extraction"         # Q-LLM extraction step
    TRANSFORMATION = "transformation" # Data processing step
    TOOL_CALL = "tool_call"           # Privileged tool invocation
    BRANCH = "branch"                 # Conditional branch point
    OUTPUT = "output"                 # Final output to user

    # Convenience aliases
    USER_INPUT = "data_source"
    AGENT_REASONING = "transformation"
    QUARANTINE_BOUNDARY = "extraction"
    DATA_OUTPUT = "output"


DFGNodeType = NodeType


@dataclass
class DFGNode:
    """A single node in the Data Flow Graph."""
    node_id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])
    node_type: NodeType = NodeType.DATA_SOURCE
    label: str = ""                    # Human-readable description
    app_source: str = ""               # Which phone app this belongs to
    capability: Optional[CapabilityLabel] = None
    value_preview: str = ""            # First 120 chars of the data
    created_at: float = field(default_factory=time.time)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "id": self.node_id,
            "type": self.node_type.value,
            "label": self.label,
            "app": self.app_source,
            "trust_level": self.capability.trust_level.name if self.capability else "UNKNOWN",
            "is_tainted": self.capability.trust_level >= TrustLevel.UNTRUSTED_WEB if self.capability else False,
            "preview": self.value_preview[:120],
            "timestamp": self.created_at,
        }


@dataclass
class DFGEdge:
    """A directed edge representing data flow between two nodes."""
    source_id: str
    target_id: str
    edge_type: str = "data_flow"      # "data_flow", "branch_condition", "taint_propagation"
    label: str = ""

    def to_dict(self) -> dict:
        return {
            "source": self.source_id,
            "target": self.target_id,
            "type": self.edge_type,
            "label": self.label,
        }


class DataFlowGraph:
    """
    Dynamic Data Flow Graph that tracks all data movement through the
    multi-agent CaMeL pipeline with STRICT branch condition support.
    """

    def __init__(self):
        self.nodes: Dict[str, DFGNode] = {}
        self.edges: List[DFGEdge] = []
        self._tainted_node_ids: Set[str] = set()

    def add_data_source(
        self,
        label: str,
        app_source: str,
        capability: CapabilityLabel,
        value: str = "",
    ) -> DFGNode:
        """Register a new data source node (email, web page, user input, etc.)."""
        node = DFGNode(
            node_type=NodeType.DATA_SOURCE,
            label=label,
            app_source=app_source,
            capability=capability.with_hash(value),
            value_preview=value[:120],
        )
        self.nodes[node.node_id] = node
        if not capability.is_trusted:
            self._tainted_node_ids.add(node.node_id)
        return node

    def add_extraction(
        self,
        label: str,
        source_node: DFGNode,
        extracted_value: str,
    ) -> DFGNode:
        """Q-LLM extracts data from an untrusted source — inherits the source label."""
        node = DFGNode(
            node_type=NodeType.EXTRACTION,
            label=label,
            app_source=source_node.app_source,
            capability=source_node.capability,  # Inherits same trust level
            value_preview=extracted_value[:120],
        )
        self.nodes[node.node_id] = node
        self.edges.append(DFGEdge(
            source_id=source_node.node_id,
            target_id=node.node_id,
            edge_type="data_flow",
            label=f"Q-LLM extraction",
        ))
        if source_node.node_id in self._tainted_node_ids:
            self._tainted_node_ids.add(node.node_id)
        return node

    def add_tool_call(
        self,
        tool_name: str,
        app_source: str,
        input_nodes: List[DFGNode],
        result_value: str = "",
    ) -> DFGNode:
        """
        Register a tool invocation. The tool call node's capability is the
        JOIN (most restrictive) of all input nodes' capabilities.
        """
        from trustos.core.capabilities import SecurityLattice

        # Compute joined capability from all inputs
        joined_cap = input_nodes[0].capability if input_nodes else None
        for inp in input_nodes[1:]:
            if inp.capability and joined_cap:
                joined_cap = SecurityLattice.join(joined_cap, inp.capability)

        node = DFGNode(
            node_type=NodeType.TOOL_CALL,
            label=f"tool:{tool_name}",
            app_source=app_source,
            capability=joined_cap,
            value_preview=result_value[:120],
            metadata={"tool_name": tool_name},
        )
        self.nodes[node.node_id] = node

        for inp in input_nodes:
            self.edges.append(DFGEdge(
                source_id=inp.node_id,
                target_id=node.node_id,
                edge_type="data_flow",
                label=f"→ {tool_name}",
            ))
            if inp.node_id in self._tainted_node_ids:
                self._tainted_node_ids.add(node.node_id)

        return node

    def add_branch(
        self,
        condition_node: DFGNode,
        label: str = "conditional branch",
    ) -> DFGNode:
        """
        STRICT branch condition tracking (CaMeL §3.3.2).
        If an untrusted value controls a branch condition, ALL outputs
        of that branch inherit the tainted label.
        """
        node = DFGNode(
            node_type=NodeType.BRANCH,
            label=label,
            app_source=condition_node.app_source,
            capability=condition_node.capability,
        )
        self.nodes[node.node_id] = node
        self.edges.append(DFGEdge(
            source_id=condition_node.node_id,
            target_id=node.node_id,
            edge_type="branch_condition",
            label="controls branch",
        ))
        if condition_node.node_id in self._tainted_node_ids:
            self._tainted_node_ids.add(node.node_id)
        return node

    def is_node_tainted(self, node_id: str) -> bool:
        """Check if a node is tainted (derived from untrusted data)."""
        return node_id in self._tainted_node_ids

    def get_taint_chain(self, node_id: str) -> List[DFGNode]:
        """Trace back through edges to find the full taint provenance chain."""
        chain = []
        visited = set()
        self._trace_back(node_id, chain, visited)
        return chain

    def _trace_back(self, node_id: str, chain: List[DFGNode], visited: Set[str]):
        if node_id in visited:
            return
        visited.add(node_id)
        node = self.nodes.get(node_id)
        if node:
            chain.append(node)
        for edge in self.edges:
            if edge.target_id == node_id:
                self._trace_back(edge.source_id, chain, visited)

    def export_for_visualization(self) -> dict:
        """Export the full graph as JSON-serializable dict for the frontend DAG renderer."""
        return {
            "nodes": [n.to_dict() for n in self.nodes.values()],
            "edges": [e.to_dict() for e in self.edges],
            "tainted_node_ids": list(self._tainted_node_ids),
            "total_nodes": len(self.nodes),
            "total_edges": len(self.edges),
        }

    def reset(self):
        """Clear the graph for a new execution cycle."""
        self.nodes.clear()
        self.edges.clear()
        self._tainted_node_ids.clear()

    def clear(self):
        """Alias for reset."""
        self.reset()

    def to_dict(self) -> dict:
        """Alias for export_for_visualization."""
        return self.export_for_visualization()

    def add_node(
        self,
        node_type: NodeType,
        label: str,
        trust_level: TrustLevel = TrustLevel.USER_TRUSTED,
        source: str = "",
        data: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Convenience method to add a node and return its node_id."""
        cap = CapabilityLabel(trust_level=trust_level, source_app=source, source_id=label)
        node = DFGNode(
            node_type=node_type,
            label=label,
            app_source=source,
            capability=cap,
            value_preview=str(data or {})[:120],
            metadata=data or {},
        )
        self.nodes[node.node_id] = node
        if not cap.is_trusted:
            self._tainted_node_ids.add(node.node_id)
        return node.node_id

    def add_edge(self, source_id: str, target_id: str, label: str = "") -> None:
        """Convenience method to add a directed edge between nodes."""
        self.edges.append(DFGEdge(source_id=source_id, target_id=target_id, label=label))
        if source_id in self._tainted_node_ids:
            self._tainted_node_ids.add(target_id)
