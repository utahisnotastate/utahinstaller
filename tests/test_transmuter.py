"""Tests for the transmuter compiler."""

from pathlib import Path

from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


def test_transmute_demo_app(tmp_path: Path) -> None:
    config = TransmuterConfig(
        entry_point="main.py",
        output_dir=tmp_path,
        hooks=["platform"],
    )
    transmuter = Transmuter(EXAMPLES, config)
    result = transmuter.transmute()

    assert result["status"] == "transmuted"
    assert Path(result["manifest"]).exists()
    assert result["nodes"] >= 2


def test_onefile_bundle(tmp_path: Path) -> None:
    config = TransmuterConfig(
        entry_point="main.py",
        output_dir=tmp_path,
        onefile=True,
    )
    transmuter = Transmuter(EXAMPLES, config)
    result = transmuter.transmute()

    bundle = Path(result["bundle"])
    assert bundle.exists()
    assert bundle.read_bytes()[:4] == b"UTAH"
