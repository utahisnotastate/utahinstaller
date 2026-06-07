"""Tests for the FastAPI manifest server."""

from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

from utahinstaller.controller.manifest_server import create_app


EXAMPLES = Path(__file__).parent.parent / "examples" / "demo_app"


@pytest.fixture
def app():
    return create_app(source_root=EXAMPLES)


@pytest.mark.asyncio
async def test_health_endpoint(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_manifest_build_endpoint(app) -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.post(
            "/manifest",
            json={"entry_point": "main.py", "hooks": ["platform"]},
        )
        assert res.status_code == 200
        data = res.json()
        assert data["status"] == "Reality Manifested"
        assert data["result"]["nodes"] >= 2
