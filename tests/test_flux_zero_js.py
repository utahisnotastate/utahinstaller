"""Tests for zero-JS form builds and FluxRelay."""

from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

from utahinstaller.controller.manifest_server import create_app


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


@pytest.fixture
def app():
    return create_app(source_root=EXAMPLES)


@pytest.mark.asyncio
async def test_html_index_zero_js(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/")
        assert res.status_code == 200
        html = res.text
        assert "<script>" not in html
        assert 'action="/manifest/build"' in html
        assert "Node Editor" in html


@pytest.mark.asyncio
async def test_form_build_redirect(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test", follow_redirects=False) as client:
        res = await client.post(
            "/manifest/build",
            data={
                "entry_point": "main.py",
                "hook_platform": "1",
            },
        )
        assert res.status_code == 303
        assert "view=building" in res.headers["location"]

        status = await client.get("/manifest/status")
        assert status.json()["status"] == "complete"


@pytest.mark.asyncio
async def test_graph_form_build(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test", follow_redirects=False) as client:
        res = await client.post(
            "/manifest/graph",
            data={
                "slot_0": "entry",
                "slot_1": "sensor",
                "entry_slot": "0",
                "edge_0_to_1": "1",
                "hook_platform": "1",
            },
        )
        assert res.status_code == 303

        status = await client.get("/manifest/status")
        data = status.json()
        assert data["status"] == "complete"
        assert data["result"]["status"] == "graph_manifested"
        assert data["result"]["nodes"] == 2


@pytest.mark.asyncio
async def test_editor_view(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/?view=editor")
        assert res.status_code == 200
        assert 'id="state-editor"' in res.text
        assert "graph-form" in res.text
        assert "MANIFEST GRAPH" in res.text
