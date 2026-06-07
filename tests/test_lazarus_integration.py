"""Tests for Lazarus runtime integration."""

import json
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from utahinstaller.client.lazarus_loader import LazarusSettings, create_daemon, discover_config
from utahinstaller.client.runtime_stub import UtahRuntime
from utahinstaller.core.manifest_engine import ManifestEngine
from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


def test_discover_lazarus_config(tmp_path: Path) -> None:
    config = {
        "enabled": True,
        "golden_url": "https://example.com/golden.manifest",
        "poll_interval": 10,
    }
    manifest = tmp_path / "app.manifest"
    manifest.write_bytes(b"placeholder")

    assert discover_config(manifest) is None

    (tmp_path / "lazarus.json").write_text(json.dumps(config), encoding="utf-8")
    settings = discover_config(manifest)
    assert settings is not None
    assert settings.golden_url == config["golden_url"]


def test_runtime_with_lazarus_wrapper(tmp_path: Path) -> None:
    config = TransmuterConfig(entry_point="main.py", output_dir=tmp_path)
    result = Transmuter(EXAMPLES, config).transmute()
    manifest_path = Path(result["manifest"])

    mock_daemon = MagicMock()
    mock_daemon.wrap_runtime.side_effect = lambda fn: fn

    runtime = UtahRuntime(manifest_path, lazarus=mock_daemon)
    runtime.run()

    mock_daemon.start.assert_called_once()
    mock_daemon.stop.assert_called_once()
    mock_daemon.wrap_runtime.assert_called_once()


def test_runtime_reload_after_repair(tmp_path: Path) -> None:
    config = TransmuterConfig(entry_point="main.py", output_dir=tmp_path)
    result = Transmuter(EXAMPLES, config).transmute()
    manifest_path = Path(result["manifest"])

    engine = ManifestEngine(EXAMPLES)
    original = engine.deserialize(manifest_path)
    original_count = len(original.nodes)

    runtime = UtahRuntime(manifest_path)
    runtime.reload_manifest()
    assert len(runtime.manifest.nodes) == original_count


def test_create_daemon_from_settings(tmp_path: Path) -> None:
    manifest = tmp_path / "app.manifest"
    manifest.write_bytes(b"\x00")

    settings = LazarusSettings(
        enabled=True,
        golden_url="https://example.com/golden.manifest",
    )
    daemon = create_daemon(manifest, settings)
    assert daemon.config.manifest_path == manifest
