"""Transmuter — memory-mapped compiler that builds manifests from source."""

from __future__ import annotations

import mmap
import platform
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from utahinstaller.core.manifest_engine import ManifestEngine, TopologicalManifest
from utahinstaller.core.snapshot import SnapshotStore


@dataclass
class TransmuterConfig:
    """Configuration for the transmutation build pipeline."""

    entry_point: str = "main.py"
    output_dir: Path = field(default_factory=lambda: Path("dist"))
    manifest_name: str = "app.manifest"
    hooks: list[str] = field(default_factory=list)
    capture_snapshot: bool = False
    platform: str | None = None
    onefile: bool = False


class Transmuter:
    """
    Replaces PyInstaller-style build_main with a faster graph compiler.

    Produces a topological manifest plus a lightweight runtime stub wrapper.
    """

    def __init__(self, source_root: Path | str, config: TransmuterConfig | None = None) -> None:
        self.source_root = Path(source_root).resolve()
        self.config = config or TransmuterConfig()
        self.engine = ManifestEngine(self.source_root)

    def _apply_hooks(self, manifest: TopologicalManifest) -> TopologicalManifest:
        """Run registered hook injections against the manifest."""
        if not self.config.hooks:
            return manifest

        from utahinstaller.hooks import run_hooks

        env_report = run_hooks(self.config.hooks)
        for node in manifest.nodes:
            node.metadata.setdefault("hooks", {}).update(env_report)
        return manifest

    def _write_wrapper(self, output_dir: Path, target_platform: str) -> Path:
        """Generate platform-specific runtime wrapper at the last possible moment."""
        stub_src = Path(__file__).parent.parent / "client" / "runtime_stub.py"
        wrapper_name = {
            "windows": "utah_run.exe.bat",
            "linux": "utah_run.sh",
            "darwin": "utah_run.sh",
        }.get(target_platform, "utah_run.py")

        if wrapper_name.endswith(".bat"):
            content = (
                "@echo off\n"
                f'"{sys.executable}" -m utahinstaller.client.runtime_stub '
                f'"{output_dir / self.config.manifest_name}" %*\n'
            )
            wrapper_path = output_dir / wrapper_name
            wrapper_path.write_text(content, encoding="utf-8")
        elif wrapper_name.endswith(".sh"):
            content = (
                "#!/usr/bin/env bash\n"
                f'exec "{sys.executable}" -m utahinstaller.client.runtime_stub '
                f'"{output_dir / self.config.manifest_name}" "$@"\n'
            )
            wrapper_path = output_dir / wrapper_name
            wrapper_path.write_text(content, encoding="utf-8")
            wrapper_path.chmod(0o755)
        else:
            wrapper_path = output_dir / wrapper_name
            shutil.copy2(stub_src, wrapper_path)

        return wrapper_path

    def _mmap_compile_check(self, source_path: Path) -> dict[str, Any]:
        """Fast pre-flight validation via memory-mapped source read."""
        stats: dict[str, Any] = {"path": str(source_path), "valid": True}
        try:
            with open(source_path, "r+b") as f:
                with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                    stats["size"] = mm.size()
                    compile(mm[: mm.size()].decode("utf-8", errors="replace"), str(source_path), "exec")
        except (OSError, SyntaxError) as exc:
            stats["valid"] = False
            stats["error"] = str(exc)
        return stats

    def transmute(self) -> dict[str, Any]:
        """Execute the full transmutation pipeline."""
        target_platform = self.config.platform or platform.system().lower()
        output_dir = self.config.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)

        entry = self.source_root / self.config.entry_point
        preflight = self._mmap_compile_check(entry)
        if not preflight["valid"]:
            raise SyntaxError(f"Entry point invalid: {preflight.get('error')}")

        manifest = self.engine.build(self.config.entry_point)
        manifest = self._apply_hooks(manifest)

        manifest_path = self.engine.serialize(
            manifest,
            output_dir / self.config.manifest_name,
        )

        wrapper_path = self._write_wrapper(output_dir, target_platform)

        result: dict[str, Any] = {
            "status": "transmuted",
            "manifest": str(manifest_path),
            "wrapper": str(wrapper_path),
            "nodes": len(manifest.nodes),
            "platform": target_platform,
            "entry_point": manifest.entry_point,
        }

        if self.config.capture_snapshot:
            store = SnapshotStore(output_dir / "snapshots")
            snap = store.capture(
                {"__build__": True, "entry": self.config.entry_point},
                metadata={"phase": "build"},
            )
            result["snapshot"] = snap.snapshot_id

        if self.config.onefile:
            bundle_path = output_dir / f"app-{target_platform}.utah"
            self._create_onefile_bundle(bundle_path, manifest_path, wrapper_path)
            result["bundle"] = str(bundle_path)

        return result

    def _create_onefile_bundle(
        self,
        bundle_path: Path,
        manifest_path: Path,
        wrapper_path: Path,
    ) -> None:
        """Pack manifest + stub into a single deployable artifact."""
        import struct
        import zlib

        manifest_data = manifest_path.read_bytes()
        wrapper_data = wrapper_path.read_bytes()
        payload = struct.pack(
            ">II",
            len(manifest_data),
            len(wrapper_data),
        ) + manifest_data + wrapper_data
        compressed = zlib.compress(payload, level=9)
        bundle_path.write_bytes(b"UTAH\x01" + compressed)
