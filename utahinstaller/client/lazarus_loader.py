"""Lazarus configuration loader for runtime auto-healing."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from utahinstaller.pro.lazarus_daemon import GoldenMaster, LazarusConfig, LazarusDaemon


@dataclass
class LazarusSettings:
    enabled: bool = False
    golden_url: str = ""
    checksum: str | None = None
    poll_interval: float = 5.0
    max_repair_attempts: int = 3

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LazarusSettings:
        return cls(
            enabled=bool(data.get("enabled", True)),
            golden_url=str(data.get("golden_url", data.get("url", ""))),
            checksum=data.get("checksum"),
            poll_interval=float(data.get("poll_interval", 5.0)),
            max_repair_attempts=int(data.get("max_repair_attempts", 3)),
        )


def discover_config(manifest_path: Path) -> LazarusSettings | None:
    """Auto-discover lazarus.json beside the manifest or in parent dist/."""
    candidates = [
        manifest_path.parent / "lazarus.json",
        manifest_path.with_suffix(".lazarus.json"),
        manifest_path.parent.parent / "lazarus.json",
    ]
    for path in candidates:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            settings = LazarusSettings.from_dict(data)
            if settings.golden_url:
                return settings
    return None


def create_daemon(manifest_path: Path, settings: LazarusSettings) -> LazarusDaemon:
    """Instantiate a LazarusDaemon from settings."""
    cache = manifest_path.parent / ".lazarus_cache" / "golden.manifest"
    golden = GoldenMaster(
        url=settings.golden_url,
        local_cache=cache,
        checksum=settings.checksum,
    )
    config = LazarusConfig(
        manifest_path=manifest_path,
        golden_master=golden,
        poll_interval=settings.poll_interval,
        max_repair_attempts=settings.max_repair_attempts,
    )
    return LazarusDaemon(config)
