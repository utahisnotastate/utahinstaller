"""Formon Injections — targeted OTA patches for specific logic nodes."""

from __future__ import annotations

import hashlib
import json
import marshal
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from utahinstaller.core.manifest_engine import LogicNode, ManifestEngine, TopologicalManifest


@dataclass
class FormonPatch:
    """A tiny, targeted patch modifying a single logic node."""

    patch_id: str
    target_node_id: str
    code_delta: bytes | None = None
    full_code: bytes | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    version: str = "1.0"

    def to_dict(self) -> dict[str, Any]:
        return {
            "patch_id": self.patch_id,
            "target_node_id": self.target_node_id,
            "code_delta": self.code_delta,
            "full_code": self.full_code,
            "metadata": self.metadata,
            "version": self.version,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> FormonPatch:
        return cls(
            patch_id=data["patch_id"],
            target_node_id=data["target_node_id"],
            code_delta=data.get("code_delta"),
            full_code=data.get("full_code"),
            metadata=dict(data.get("metadata", {})),
            version=data.get("version", "1.0"),
        )


class FormonInjector:
    """
    OTA update system — applies Formon Injections without full re-install.

    Patches only the specific logic nodes that need changing.
    """

    def __init__(self, manifest_path: Path | str) -> None:
        self.manifest_path = Path(manifest_path)
        self.engine = ManifestEngine(self.manifest_path.parent)

    def create_patch(
        self,
        golden_manifest: TopologicalManifest,
        local_manifest: TopologicalManifest,
    ) -> list[FormonPatch]:
        """Diff two manifests and produce minimal Formon patches."""
        local_map = {n.node_id: n for n in local_manifest.nodes}
        patches: list[FormonPatch] = []

        for golden_node in golden_manifest.nodes:
            local_node = local_map.get(golden_node.node_id)
            if local_node is None or local_node.code != golden_node.code:
                patch_id = hashlib.sha256(
                    f"{golden_node.node_id}:{time.time()}".encode()
                ).hexdigest()[:12]
                patches.append(
                    FormonPatch(
                        patch_id=patch_id,
                        target_node_id=golden_node.node_id,
                        full_code=golden_node.code,
                        metadata={
                            "module": golden_node.module_name,
                            "action": "update" if local_node else "add",
                        },
                    )
                )

        return patches

    def apply_patch(self, patch: FormonPatch) -> bool:
        """Apply a single Formon injection to the live manifest."""
        manifest = self.engine.deserialize(self.manifest_path)
        target = next(
            (n for n in manifest.nodes if n.node_id == patch.target_node_id),
            None,
        )

        if target is None:
            if not patch.full_code:
                return False
            manifest.nodes.append(
                LogicNode(
                    node_id=patch.target_node_id,
                    module_name=patch.metadata.get("module", "unknown"),
                    source_path=patch.metadata.get("source_path", ""),
                    code=patch.full_code,
                    metadata={"formon_patch": patch.patch_id},
                )
            )
            self.engine.serialize(manifest, self.manifest_path)
            return True

        if patch.full_code:
            target.code = patch.full_code
        elif patch.code_delta:
            target.code = self._apply_delta(target.code, patch.code_delta)

        target.metadata["formon_patch"] = patch.patch_id
        target.metadata["formon_applied"] = time.time()
        self.engine.serialize(manifest, self.manifest_path)
        return True

    def apply_bundle(self, bundle_path: Path | str) -> dict[str, Any]:
        """Apply a bundle of Formon patches from an OTA delivery file."""
        bundle_path = Path(bundle_path)
        with open(bundle_path, "rb") as f:
            data = marshal.load(f)

        patches = [FormonPatch.from_dict(p) for p in data.get("patches", [])]
        applied = 0
        failed: list[str] = []

        for patch in patches:
            if self.apply_patch(patch):
                applied += 1
            else:
                failed.append(patch.patch_id)

        return {
            "status": "injected",
            "applied": applied,
            "failed": failed,
            "total": len(patches),
        }

    def export_bundle(self, patches: list[FormonPatch], output: Path | str) -> Path:
        """Serialize patches for OTA deployment."""
        output_path = Path(output)
        bundle = {
            "version": "1.0",
            "timestamp": time.time(),
            "patches": [p.to_dict() for p in patches],
        }
        with open(output_path, "wb") as f:
            marshal.dump(bundle, f)
        return output_path

    @staticmethod
    def _apply_delta(original: bytes, delta: bytes) -> bytes:
        """Apply a simple JSON-encoded byte delta (replace semantics)."""
        try:
            ops = json.loads(delta.decode("utf-8"))
            result = bytearray(original)
            for op in ops:
                if op["op"] == "replace":
                    start, end = op["range"]
                    result[start:end] = bytes(op["value"])
            return bytes(result)
        except (json.JSONDecodeError, KeyError, UnicodeDecodeError):
            return original
