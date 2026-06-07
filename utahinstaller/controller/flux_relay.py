"""FluxRelay — WebSocket broadcast bridge for zero-JS Utah-Flux UI."""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any

from fastapi import WebSocket

logger = logging.getLogger("utahinstaller.flux_relay")


class FluxRelay:
    """
    Server-side WebSocket relay.

    The main Utah-Flux UI triggers builds via pure HTML form POST.
    This relay broadcasts build events to any connected observers
    (dev consoles, CI dashboards) without requiring JS in the primary UI.
    """

    def __init__(self) -> None:
        self._clients: set[WebSocket] = set()
        self._lock = asyncio.Lock()

    @property
    def client_count(self) -> int:
        return len(self._clients)

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        async with self._lock:
            self._clients.add(websocket)
        await self.broadcast({"event": "connected", "clients": self.client_count})

    async def disconnect(self, websocket: WebSocket) -> None:
        async with self._lock:
            self._clients.discard(websocket)

    async def broadcast(self, message: dict[str, Any]) -> None:
        if not self._clients:
            return

        payload = json.dumps(message)
        dead: list[WebSocket] = []

        async with self._lock:
            clients = list(self._clients)

        for ws in clients:
            try:
                await ws.send_text(payload)
            except Exception as exc:
                logger.debug("Relay client dropped: %s", exc)
                dead.append(ws)

        if dead:
            async with self._lock:
                for ws in dead:
                    self._clients.discard(ws)

    async def emit_build_start(self, config: dict[str, Any]) -> None:
        await self.broadcast({"event": "build_start", "config": config})

    async def emit_build_progress(self, phase: str, message: str = "") -> None:
        await self.broadcast({"event": "build_progress", "phase": phase, "message": message})

    async def emit_build_complete(self, result: dict[str, Any]) -> None:
        await self.broadcast({"event": "build_complete", "result": result})

    async def emit_build_error(self, error: str, log: list[str] | None = None) -> None:
        await self.broadcast({
            "event": "build_error",
            "error": error,
            "log": log or [],
        })

    async def emit_graph_build(self, spec_summary: dict[str, Any], result: dict[str, Any]) -> None:
        await self.broadcast({
            "event": "graph_build_complete",
            "spec": spec_summary,
            "result": result,
        })
