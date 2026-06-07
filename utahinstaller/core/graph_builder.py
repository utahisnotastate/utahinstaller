"""Graph Builder — construct manifests from visual node-editor specifications."""

from __future__ import annotations

import hashlib
import marshal
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from utahinstaller.core.manifest_engine import LogicNode, ManifestEngine, TopologicalManifest

COMPONENT_TYPES = {
    "entry": {"label": "Entry Point", "icon": "▶", "color": "#22d3ee"},
    "sensor": {"label": "Sensor", "icon": "◎", "color": "#34d399"},
    "actuator": {"label": "Actuator", "icon": "⚡", "color": "#fbbf24"},
    "gpu": {"label": "GPU Compute", "icon": "◆", "color": "#a78bfa"},
    "npu": {"label": "NPU Inference", "icon": "⬡", "color": "#f472b6"},
    "storage": {"label": "Storage I/O", "icon": "▣", "color": "#94a3b8"},
    "network": {"label": "Network", "icon": "⇄", "color": "#60a5fa"},
    "hook": {"label": "Env Hook", "icon": "⚙", "color": "#fb923c"},
}

_COMPONENT_STUBS: dict[str, str] = {
    "entry": '''
def run():
    """Application entry — orchestrates connected components."""
    print("UtahInstaller: Entry node manifested")
    return True
''',
    "sensor": '''
def read():
    """Read sensor data from hardware bus."""
    return {"value": 0.0, "unit": "raw"}
''',
    "actuator": '''
def act(command):
    """Execute actuator command on hardware bus."""
    return {"status": "ok", "command": command}
''',
    "gpu": '''
def compute(data):
    """GPU compute offload stub."""
    return {"backend": "gpu", "result": data}
''',
    "npu": '''
def infer(tensor):
    """NPU inference offload stub."""
    return {"backend": "npu", "output": tensor}
''',
    "storage": '''
def persist(key, value):
    """Persist data to storage layer."""
    return {"key": key, "stored": True}
''',
    "network": '''
def transmit(payload, endpoint="localhost"):
    """Network transmission stub."""
    return {"endpoint": endpoint, "bytes": len(str(payload))}
''',
    "hook": '''
def configure(env=None):
    """Environment hook injection stub."""
    return {"configured": True, "env": env or {}}
''',
}


@dataclass
class GraphNode:
    slot: int
    component_type: str
    label: str = ""
    dependencies: list[int] = field(default_factory=list)

    def node_id(self) -> str:
        key = f"{self.slot}:{self.component_type}:{self.label}"
        return hashlib.sha256(key.encode()).hexdigest()[:16]

    def module_name(self) -> str:
        base = self.label or f"{self.component_type}_{self.slot}"
        return f"graph.{base.replace(' ', '_').replace('.', '_')}"


@dataclass
class GraphSpec:
    nodes: list[GraphNode]
    entry_slot: int = 0

    @classmethod
    def from_form(cls, form_data: dict[str, Any]) -> GraphSpec:
        """Parse node-editor form submission into a graph spec."""
        nodes: list[GraphNode] = []
        slot_types: dict[int, str] = {}

        for key, value in form_data.items():
            if key.startswith("slot_") and value:
                slot = int(key.split("_", 1)[1])
                slot_types[slot] = str(value)

        for slot, comp_type in sorted(slot_types.items()):
            if comp_type in ("", "empty"):
                continue
            label_key = f"label_{slot}"
            nodes.append(
                GraphNode(
                    slot=slot,
                    component_type=comp_type,
                    label=str(form_data.get(label_key, "")),
                )
            )

        for node in nodes:
            for other in nodes:
                if other.slot == node.slot:
                    continue
                edge_key = f"edge_{other.slot}_to_{node.slot}"
                if form_data.get(edge_key):
                    node.dependencies.append(other.slot)

        entry_slot = int(form_data.get("entry_slot", 0))
        return cls(nodes=nodes, entry_slot=entry_slot)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> GraphSpec:
        nodes = [
            GraphNode(
                slot=n["slot"],
                component_type=n["component_type"],
                label=n.get("label", ""),
                dependencies=n.get("dependencies", []),
            )
            for n in data.get("nodes", [])
        ]
        return cls(nodes=nodes, entry_slot=data.get("entry_slot", 0))


class GraphBuilder:
    """Build topological manifests from node-editor graph specifications."""

    def __init__(self, output_dir: Path | str | None = None) -> None:
        self.output_dir = Path(output_dir or "dist/graph")
        self.engine = ManifestEngine(self.output_dir)

    def _compile_stub(self, source: str, name: str) -> bytes:
        compiled = compile(textwrap.dedent(source), f"<graph:{name}>", "exec")
        return marshal.dumps(compiled)

    def _slot_map(self, spec: GraphSpec) -> dict[int, GraphNode]:
        return {n.slot: n for n in spec.nodes}

    def build(self, spec: GraphSpec) -> TopologicalManifest:
        if not spec.nodes:
            raise ValueError("Graph must contain at least one node")

        slot_map = self._slot_map(spec)
        logic_nodes: list[LogicNode] = []
        id_by_slot: dict[int, str] = {}

        for graph_node in spec.nodes:
            stub = _COMPONENT_STUBS.get(graph_node.component_type, "pass")
            node_id = graph_node.node_id()
            id_by_slot[graph_node.slot] = node_id

            logic_nodes.append(
                LogicNode(
                    node_id=node_id,
                    module_name=graph_node.module_name(),
                    source_path=f"graph/{graph_node.module_name().replace('.', '/')}.py",
                    code=self._compile_stub(stub, graph_node.module_name()),
                    metadata={
                        "component_type": graph_node.component_type,
                        "slot": graph_node.slot,
                        "label": graph_node.label or graph_node.component_type,
                        **COMPONENT_TYPES.get(graph_node.component_type, {}),
                    },
                )
            )

        for logic_node, graph_node in zip(logic_nodes, spec.nodes):
            logic_node.dependencies = [
                id_by_slot[dep_slot]
                for dep_slot in graph_node.dependencies
                if dep_slot in id_by_slot
            ]

        entry_node = slot_map.get(spec.entry_slot) or spec.nodes[0]
        entry_id = entry_node.node_id()

        return TopologicalManifest(entry_point=entry_id, nodes=logic_nodes)

    def build_and_serialize(
        self,
        spec: GraphSpec,
        manifest_name: str = "graph.manifest",
    ) -> tuple[TopologicalManifest, Path]:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        manifest = self.build(spec)
        path = self.engine.serialize(manifest, self.output_dir / manifest_name)
        return manifest, path
