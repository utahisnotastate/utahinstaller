"""LazarusDaemon — autonomous mutation and live self-healing (Pro)."""

from __future__ import annotations

import hashlib
import logging
import threading
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable
from urllib.error import URLError
from urllib.request import urlopen

from utahinstaller.core.manifest_engine import ManifestEngine, TopologicalManifest

logger = logging.getLogger("utahinstaller.lazarus")


@dataclass
class GoldenMaster:
    """Authoritative source-of-truth manifest from the remote repository."""

    url: str
    local_cache: Path
    checksum: str | None = None

    def fetch(self) -> bytes:
        self.local_cache.parent.mkdir(parents=True, exist_ok=True)
        try:
            with urlopen(self.url, timeout=30) as response:
                data = response.read()
        except URLError as exc:
            if self.local_cache.exists():
                logger.warning("Remote unreachable, using cached golden master: %s", exc)
                return self.local_cache.read_bytes()
            raise
        self.local_cache.write_bytes(data)
        return data

    def verify(self, data: bytes) -> bool:
        if not self.checksum:
            return True
        digest = hashlib.sha256(data).hexdigest()
        return digest == self.checksum


@dataclass
class LazarusConfig:
    manifest_path: Path
    golden_master: GoldenMaster
    poll_interval: float = 5.0
    max_repair_attempts: int = 3
    on_repair: Callable[[str], None] | None = None


@dataclass
class LazarusDaemon:
    """
    Local daemon that monitors runtime health and repairs corrupted nodes live.

    When an error is detected, fetches the Golden Master and patches only
    the affected logic nodes without user-visible crash logs.
    """

    config: LazarusConfig
    _running: bool = field(default=False, init=False)
    _thread: threading.Thread | None = field(default=None, init=False)
    _error_count: int = field(default=0, init=False)

    def _notify(self, message: str) -> None:
        logger.info("[Lazarus] %s", message)
        if self.config.on_repair:
            self.config.on_repair(message)

    def _compute_local_checksum(self) -> str:
        return hashlib.sha256(self.config.manifest_path.read_bytes()).hexdigest()

    def _repair_node(self, node_id: str, golden: TopologicalManifest) -> bool:
        engine = ManifestEngine(self.config.manifest_path.parent)
        local = engine.deserialize(self.config.manifest_path)

        golden_node = next((n for n in golden.nodes if n.node_id == node_id), None)
        local_node = next((n for n in local.nodes if n.node_id == node_id), None)

        if not golden_node or not local_node:
            return False

        local_node.code = golden_node.code
        local_node.metadata["lazarus_repaired"] = time.time()
        engine.serialize(local, self.config.manifest_path)
        self._notify(f"Repaired node {node_id} ({local_node.module_name})")
        return True

    def heal_from_golden_master(self, *, corrupted_node_id: str | None = None) -> bool:
        """Fetch golden master and repair corrupted manifest nodes."""
        data = self.config.golden_master.fetch()
        if not self.config.golden_master.verify(data):
            logger.error("Golden master checksum mismatch")
            return False

        import marshal

        golden = TopologicalManifest.from_dict(marshal.loads(data))

        if corrupted_node_id:
            return self._repair_node(corrupted_node_id, golden)

        local_checksum = self._compute_local_checksum()
        golden_checksum = hashlib.sha256(data).hexdigest()
        if local_checksum == golden_checksum:
            return True

        engine = ManifestEngine(self.config.manifest_path.parent)
        local = engine.deserialize(self.config.manifest_path)
        golden_map = {n.node_id: n for n in golden.nodes}
        repaired = 0

        for node in local.nodes:
            golden_node = golden_map.get(node.node_id)
            if golden_node and node.code != golden_node.code:
                node.code = golden_node.code
                node.metadata["lazarus_repaired"] = time.time()
                repaired += 1

        engine.serialize(local, self.config.manifest_path)
        self._notify(f"Full manifest repair: {repaired} node(s) restored")
        return repaired > 0

    def wrap_runtime(self, run_fn: Callable[[], None]) -> Callable[[], None]:
        """Wrap a runtime entry point with automatic error recovery."""

        def guarded() -> None:
            attempts = 0
            while attempts < self.config.max_repair_attempts:
                try:
                    run_fn()
                    return
                except Exception:
                    attempts += 1
                    tb = traceback.format_exc()
                    logger.debug("Runtime error (attempt %d): %s", attempts, tb)
                    node_hint = self._infer_node_from_traceback(tb)
                    if self.heal_from_golden_master(corrupted_node_id=node_hint):
                        self._notify(f"Auto-healed, retrying (attempt {attempts})")
                        continue
                    raise

        return guarded

    @staticmethod
    def _infer_node_from_traceback(tb: str) -> str | None:
        for line in tb.splitlines():
            if ".py" in line and 'File "' in line:
                return hashlib.sha256(line.encode()).hexdigest()[:16]
        return None

    def start(self) -> None:
        """Start background health polling daemon."""
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._poll_loop, daemon=True)
        self._thread.start()
        self._notify("Lazarus daemon started")

    def stop(self) -> None:
        self._running = False
        if self._thread:
            self._thread.join(timeout=2.0)

    def _poll_loop(self) -> None:
        while self._running:
            try:
                self.heal_from_golden_master()
            except Exception as exc:
                logger.debug("Poll cycle error: %s", exc)
            time.sleep(self.config.poll_interval)
