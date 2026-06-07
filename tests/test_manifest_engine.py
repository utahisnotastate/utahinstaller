"""Tests for the core manifest engine."""

from pathlib import Path

import pytest

from utahinstaller.core.manifest_engine import ManifestEngine


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


def test_build_manifest_from_demo_app(tmp_path: Path) -> None:
    engine = ManifestEngine(EXAMPLES)
    manifest = engine.build("main.py")

    assert len(manifest.nodes) >= 2
    assert manifest.entry_point
    node_ids = {n.node_id for n in manifest.nodes}
    assert manifest.entry_point in node_ids


def test_topological_order_respects_dependencies() -> None:
    engine = ManifestEngine(EXAMPLES)
    manifest = engine.build("main.py")
    ordered = manifest.topological_order()

    order_index = {n.node_id: i for i, n in enumerate(ordered)}
    for node in manifest.nodes:
        for dep in node.dependencies:
            if dep in order_index:
                assert order_index[dep] < order_index[node.node_id]


def test_serialize_deserialize_roundtrip(tmp_path: Path) -> None:
    engine = ManifestEngine(EXAMPLES)
    manifest = engine.build("main.py")
    path = engine.serialize(manifest, tmp_path / "test.manifest")
    loaded = engine.deserialize(path)

    assert loaded.entry_point == manifest.entry_point
    assert len(loaded.nodes) == len(manifest.nodes)


def test_entry_point_not_found() -> None:
    engine = ManifestEngine(EXAMPLES)
    with pytest.raises(FileNotFoundError):
        engine.build("nonexistent.py")
