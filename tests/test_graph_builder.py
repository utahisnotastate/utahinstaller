"""Tests for the visual node-editor graph builder."""

from pathlib import Path

import pytest

from utahinstaller.core.graph_builder import GraphBuilder, GraphNode, GraphSpec
from utahinstaller.core.manifest_engine import ManifestEngine


def test_graph_spec_from_form() -> None:
    form = {
        "slot_0": "entry",
        "slot_1": "sensor",
        "label_0": "main",
        "label_1": "temp",
        "edge_0_to_1": "1",
        "entry_slot": "0",
    }
    spec = GraphSpec.from_form(form)

    assert len(spec.nodes) == 2
    assert spec.nodes[0].component_type == "entry"
    assert spec.nodes[1].dependencies == [0]


def test_build_graph_manifest(tmp_path: Path) -> None:
    spec = GraphSpec(
        nodes=[
            GraphNode(slot=0, component_type="entry", label="main"),
            GraphNode(slot=1, component_type="sensor", label="temp", dependencies=[0]),
        ],
        entry_slot=0,
    )

    builder = GraphBuilder(output_dir=tmp_path)
    manifest, path = builder.build_and_serialize(spec)

    assert path.exists()
    assert len(manifest.nodes) == 2
    assert manifest.entry_point

    loaded = ManifestEngine(tmp_path).deserialize(path)
    ordered = loaded.topological_order()
    assert ordered[0].metadata["component_type"] == "entry"


def test_empty_graph_raises() -> None:
    builder = GraphBuilder()
    with pytest.raises(ValueError, match="at least one node"):
        builder.build(GraphSpec(nodes=[]))
