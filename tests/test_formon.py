"""Tests for Formon OTA patch injections."""

from pathlib import Path

from utahinstaller.core.manifest_engine import ManifestEngine
from utahinstaller.pro.formon import FormonInjector
from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


def test_create_and_apply_patch(tmp_path: Path) -> None:
    config = TransmuterConfig(entry_point="main.py", output_dir=tmp_path / "v1")
    manifest_v1 = Transmuter(EXAMPLES, config).transmute()["manifest"]

    config.output_dir = tmp_path / "v2"
    manifest_v2 = Transmuter(EXAMPLES, config).transmute()["manifest"]

    engine = ManifestEngine(EXAMPLES)
    local = engine.deserialize(manifest_v1)
    golden = engine.deserialize(manifest_v2)

    injector = FormonInjector(manifest_v1)
    patches = injector.create_patch(golden, local)
    bundle = injector.export_bundle(patches, tmp_path / "update.formon")

    assert bundle.exists()
    result = injector.apply_bundle(bundle)
    assert result["status"] == "injected"
