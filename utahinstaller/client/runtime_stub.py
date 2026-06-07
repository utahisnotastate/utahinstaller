"""Runtime stub — live-loads application logic from topological manifests."""

from __future__ import annotations

import logging
import marshal
import sys
import types
from pathlib import Path
from typing import Any

from utahinstaller.core.manifest_engine import TopologicalManifest
from utahinstaller.core.snapshot import SnapshotStore

logger = logging.getLogger("utahinstaller.runtime")


class UtahRuntime:
    """Minimal runtime that reconstructs application logic from a manifest graph."""

    def __init__(
        self,
        manifest_path: str | Path,
        *,
        snapshot_dir: str | Path | None = None,
        lazarus: Any | None = None,
    ) -> None:
        self.manifest_path = Path(manifest_path)
        self.snapshot_dir = Path(snapshot_dir) if snapshot_dir else None
        self.lazarus = lazarus
        self.manifest = self._load_manifest(self.manifest_path)
        self._modules: dict[str, types.ModuleType] = {}
        self._namespace: dict[str, Any] = {"__name__": "__main__"}

    def _load_manifest(self, path: Path) -> TopologicalManifest:
        with open(path, "rb") as f:
            data = marshal.load(f)
        return TopologicalManifest.from_dict(data)

    def reload_manifest(self) -> None:
        """Reload manifest from disk (after Lazarus repair)."""
        self.manifest = self._load_manifest(self.manifest_path)
        self._modules.clear()

    def _restore_snapshot(self) -> None:
        if not self.snapshot_dir:
            return
        store = SnapshotStore(self.snapshot_dir)
        snapshot = store.latest()
        if snapshot:
            snapshot.restore_into(self._namespace)

    def manifest_logic(self) -> None:
        """Map manifest nodes into memory in topological order."""
        self._restore_snapshot()

        for node in self.manifest.topological_order():
            module = types.ModuleType(node.module_name)
            module.__file__ = node.source_path
            exec(marshal.loads(node.code), module.__dict__)
            self._modules[node.module_name] = module
            sys.modules[node.module_name] = module

        entry = next(
            (n for n in self.manifest.nodes if n.node_id == self.manifest.entry_point),
            None,
        )
        if entry:
            exec(marshal.loads(entry.code), self._namespace)

    def _run_once(self) -> None:
        if self.lazarus:
            self.reload_manifest()
        self.manifest_logic()

    def run(self) -> None:
        """Execute the manifest, optionally guarded by Lazarus auto-healing."""
        if self.lazarus:
            self.lazarus.start()
            guarded = self.lazarus.wrap_runtime(self._run_once)
            try:
                guarded()
            finally:
                self.lazarus.stop()
        else:
            self.manifest_logic()


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print(
            "Usage: runtime_stub <manifest> [--snapshot DIR] [--lazarus URL] [--lazarus-config PATH]",
            file=sys.stderr,
        )
        return 1

    manifest_path = Path(args[0])
    snapshot_dir = None
    lazarus = None

    if "--snapshot" in args:
        idx = args.index("--snapshot")
        if idx + 1 < len(args):
            snapshot_dir = args[idx + 1]

    from utahinstaller.client.lazarus_loader import (
        LazarusSettings,
        create_daemon,
        discover_config,
    )

    lazarus_url = None
    if "--lazarus" in args:
        idx = args.index("--lazarus")
        if idx + 1 < len(args):
            lazarus_url = args[idx + 1]

    config_path = None
    if "--lazarus-config" in args:
        idx = args.index("--lazarus-config")
        if idx + 1 < len(args):
            config_path = Path(args[idx + 1])

    settings = None
    if config_path and config_path.exists():
        import json

        settings = LazarusSettings.from_dict(json.loads(config_path.read_text(encoding="utf-8")))
    elif lazarus_url:
        settings = LazarusSettings(enabled=True, golden_url=lazarus_url)
    else:
        settings = discover_config(manifest_path)

    if settings and settings.enabled and settings.golden_url:
        lazarus = create_daemon(manifest_path, settings)
        logger.info("Lazarus auto-healing enabled: %s", settings.golden_url)

    runtime = UtahRuntime(manifest_path, snapshot_dir=snapshot_dir, lazarus=lazarus)
    runtime.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
