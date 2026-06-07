"""Manifest Engine — maps Python code into a DAG of logic dependencies."""

from __future__ import annotations

import ast
import hashlib
import marshal
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator


@dataclass
class LogicNode:
    """A single vertex in the topological manifest graph."""

    node_id: str
    module_name: str
    source_path: str
    code: bytes
    dependencies: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "module_name": self.module_name,
            "source_path": self.source_path,
            "code": self.code,
            "dependencies": self.dependencies,
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LogicNode:
        return cls(
            node_id=data["node_id"],
            module_name=data["module_name"],
            source_path=data["source_path"],
            code=data["code"],
            dependencies=list(data.get("dependencies", [])),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass
class TopologicalManifest:
    """Compact topological graph of application logic."""

    entry_point: str
    nodes: list[LogicNode]
    version: str = "1.0"
    platform_agnostic: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "version": self.version,
            "entry_point": self.entry_point,
            "platform_agnostic": self.platform_agnostic,
            "nodes": [n.to_dict() for n in self.nodes],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TopologicalManifest:
        return cls(
            entry_point=data["entry_point"],
            nodes=[LogicNode.from_dict(n) for n in data["nodes"]],
            version=data.get("version", "1.0"),
            platform_agnostic=data.get("platform_agnostic", True),
        )

    def topological_order(self) -> list[LogicNode]:
        """Return nodes in dependency-respecting order (Kahn's algorithm)."""
        node_map = {n.node_id: n for n in self.nodes}
        in_degree = {n.node_id: 0 for n in self.nodes}
        adjacency: dict[str, list[str]] = {n.node_id: [] for n in self.nodes}

        for node in self.nodes:
            for dep in node.dependencies:
                if dep in adjacency:
                    adjacency[dep].append(node.node_id)
                    in_degree[node.node_id] += 1

        queue = [nid for nid, deg in in_degree.items() if deg == 0]
        ordered: list[LogicNode] = []

        while queue:
            queue.sort()
            current = queue.pop(0)
            ordered.append(node_map[current])
            for neighbor in adjacency[current]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(ordered) != len(self.nodes):
            raise ValueError("Manifest contains cyclic dependencies")

        return ordered


class ManifestEngine:
    """Builds topological manifests from Python source trees."""

    def __init__(self, root: Path | str) -> None:
        self.root = Path(root).resolve()

    def _node_id(self, path: Path) -> str:
        digest = hashlib.sha256(str(path.relative_to(self.root)).encode()).hexdigest()
        return digest[:16]

    def _extract_imports(self, source: str, module_path: Path) -> list[str]:
        """Parse AST imports and resolve to node IDs within the project."""
        try:
            tree = ast.parse(source)
        except SyntaxError:
            return []

        imports: list[str] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    resolved = self._resolve_import(alias.name, module_path)
                    if resolved:
                        imports.append(resolved)
            elif isinstance(node, ast.ImportFrom) and node.module:
                resolved = self._resolve_import(node.module, module_path)
                if resolved:
                    imports.append(resolved)

        return list(dict.fromkeys(imports))

    def _resolve_import(self, module_name: str, from_path: Path) -> str | None:
        """Map import name to a node ID if the module lives under root."""
        parts = module_name.split(".")
        candidate = self.root.joinpath(*parts)
        if candidate.with_suffix(".py").exists():
            return self._node_id(candidate.with_suffix(".py"))
        if (candidate / "__init__.py").exists():
            return self._node_id(candidate / "__init__.py")
        return None

    def _discover_modules(self) -> Iterator[Path]:
        for path in sorted(self.root.rglob("*.py")):
            if path.name.startswith("_") and path.name != "__init__.py":
                continue
            if any(part.startswith(".") for part in path.parts):
                continue
            yield path

    def build(
        self,
        entry_point: str,
        *,
        exclude: set[str] | None = None,
    ) -> TopologicalManifest:
        """Compile source tree into a topological manifest."""
        exclude = exclude or set()
        nodes: list[LogicNode] = []
        path_to_id: dict[Path, str] = {}

        for path in self._discover_modules():
            rel = str(path.relative_to(self.root))
            if rel in exclude:
                continue

            source = path.read_text(encoding="utf-8")
            compiled = compile(source, str(path), "exec")
            code_blob = marshal.dumps(compiled)

            node_id = self._node_id(path)
            path_to_id[path] = node_id

            module_name = rel.replace("/", ".").replace("\\", ".")
            if module_name.endswith(".py"):
                module_name = module_name[:-3]
            module_name = module_name.replace("__init__", "").strip(".")

            nodes.append(
                LogicNode(
                    node_id=node_id,
                    module_name=module_name or "__main__",
                    source_path=rel,
                    code=code_blob,
                    metadata={"size": len(source)},
                )
            )

        for node in nodes:
            source_path = self.root / node.source_path
            source = source_path.read_text(encoding="utf-8")
            node.dependencies = self._extract_imports(source, source_path)

        entry_path = self.root / entry_point
        if not entry_path.exists():
            raise FileNotFoundError(f"Entry point not found: {entry_point}")

        return TopologicalManifest(
            entry_point=self._node_id(entry_path),
            nodes=nodes,
        )

    def serialize(self, manifest: TopologicalManifest, output: Path | str) -> Path:
        """Write manifest to disk as a marshalled binary graph."""
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "wb") as f:
            marshal.dump(manifest.to_dict(), f)
        return output_path

    def deserialize(self, path: Path | str) -> TopologicalManifest:
        """Load manifest from marshalled binary."""
        with open(path, "rb") as f:
            data = marshal.load(f)
        return TopologicalManifest.from_dict(data)
