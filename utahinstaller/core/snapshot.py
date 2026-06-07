"""Kinetic-State Snapshots — capture and restore application runtime state."""

from __future__ import annotations

import json
import marshal
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class KineticSnapshot:
    """Point-in-time capture of application state for instant resume."""

    snapshot_id: str
    timestamp: float
    globals_state: dict[str, Any] = field(default_factory=dict)
    neural_weights: bytes | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "snapshot_id": self.snapshot_id,
            "timestamp": self.timestamp,
            "globals_state": self._serialize_globals(self.globals_state),
            "neural_weights": self.neural_weights,
            "metadata": self.metadata,
        }

    @staticmethod
    def _serialize_globals(state: dict[str, Any]) -> dict[str, str]:
        """JSON-safe encoding for primitive globals; skip non-serializable."""
        result: dict[str, str] = {}
        for key, value in state.items():
            if key.startswith("_"):
                continue
            try:
                json.dumps(value)
                result[key] = json.dumps(value)
            except (TypeError, ValueError):
                result[key] = json.dumps(repr(value))
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> KineticSnapshot:
        globals_state: dict[str, Any] = {}
        for key, encoded in data.get("globals_state", {}).items():
            try:
                globals_state[key] = json.loads(encoded)
            except json.JSONDecodeError:
                globals_state[key] = encoded
        return cls(
            snapshot_id=data["snapshot_id"],
            timestamp=data["timestamp"],
            globals_state=globals_state,
            neural_weights=data.get("neural_weights"),
            metadata=dict(data.get("metadata", {})),
        )

    def restore_into(self, namespace: dict[str, Any]) -> None:
        """Inject captured state into a runtime namespace."""
        namespace.update(self.globals_state)


class SnapshotStore:
    """Persist and retrieve kinetic snapshots."""

    def __init__(self, store_dir: Path | str) -> None:
        self.store_dir = Path(store_dir)
        self.store_dir.mkdir(parents=True, exist_ok=True)

    def capture(
        self,
        namespace: dict[str, Any],
        *,
        snapshot_id: str | None = None,
        neural_weights: bytes | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> KineticSnapshot:
        snapshot = KineticSnapshot(
            snapshot_id=snapshot_id or f"snap_{int(time.time() * 1000)}",
            timestamp=time.time(),
            globals_state={
                k: v
                for k, v in namespace.items()
                if not k.startswith("__") and not callable(v)
            },
            neural_weights=neural_weights,
            metadata=metadata or {},
        )
        self.save(snapshot)
        return snapshot

    def save(self, snapshot: KineticSnapshot) -> Path:
        path = self.store_dir / f"{snapshot.snapshot_id}.kinetic"
        with open(path, "wb") as f:
            marshal.dump(snapshot.to_dict(), f)
        return path

    def load(self, snapshot_id: str) -> KineticSnapshot:
        path = self.store_dir / f"{snapshot_id}.kinetic"
        with open(path, "rb") as f:
            data = marshal.load(f)
        return KineticSnapshot.from_dict(data)

    def latest(self) -> KineticSnapshot | None:
        files = sorted(self.store_dir.glob("*.kinetic"), key=lambda p: p.stat().st_mtime)
        if not files:
            return None
        with open(files[-1], "rb") as f:
            return KineticSnapshot.from_dict(marshal.load(f))
