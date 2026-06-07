"""Tests for the runtime stub."""

import subprocess
import sys
from pathlib import Path

from utahinstaller.client.runtime_stub import UtahRuntime
from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


def test_runtime_loads_manifest(tmp_path: Path) -> None:
    config = TransmuterConfig(entry_point="main.py", output_dir=tmp_path)
    result = Transmuter(EXAMPLES, config).transmute()

    runtime = UtahRuntime(result["manifest"])
    runtime.manifest_logic()


def test_runtime_cli_execution(tmp_path: Path, capsys) -> None:
    config = TransmuterConfig(entry_point="main.py", output_dir=tmp_path)
    result = Transmuter(EXAMPLES, config).transmute()

    proc = subprocess.run(
        [sys.executable, "-m", "utahinstaller.client.runtime_stub", result["manifest"]],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0
    assert "Manifested" in proc.stdout
