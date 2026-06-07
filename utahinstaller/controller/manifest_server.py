"""FastAPI controller — 1-Click manifest builder backend."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from utahinstaller.controller.flux_relay import FluxRelay
from utahinstaller.controller.templates import render_index
from utahinstaller.core.graph_builder import GraphBuilder, GraphSpec
from utahinstaller.hooks import run_hooks
from utahinstaller.transmuter.compiler import Transmuter, TransmuterConfig


def _form_dict(form: dict[str, Any]) -> dict[str, Any]:
    """Normalize FastAPI form data to a plain dict."""
    return dict(form)


def _hooks_from_form(form: dict[str, Any]) -> list[str]:
    hooks: list[str] = []
    if form.get("hook_gpu") in ("1", "on", True):
        hooks.append("gpu")
    if form.get("hook_platform") in ("1", "on", True):
        hooks.append("platform")
    return hooks or ["platform"]


async def _run_transmute(root: Path, form: dict[str, Any]) -> dict[str, Any]:
    config = TransmuterConfig(
        entry_point=form.get("entry_point", "main.py"),
        output_dir=root / "dist",
        hooks=_hooks_from_form(form),
        onefile=form.get("onefile") in ("1", "on", True),
    )
    transmuter = Transmuter(root, config)
    return await asyncio.to_thread(transmuter.transmute)


def create_app(
    *,
    source_root: Path | str | None = None,
    ui_dir: Path | str | None = None,
) -> FastAPI:
    """Create the manifest builder API and serve Utah-Flux UI."""
    app = FastAPI(
        title="UtahInstaller Manifest Server",
        description="1-Click topological manifest builder",
        version="0.2.0",
    )

    root = Path(source_root or Path.cwd())
    static_dir = Path(ui_dir or Path(__file__).parent.parent.parent / "ui")
    relay = FluxRelay()

    build_state: dict[str, Any] = {
        "status": "idle",
        "log": [],
        "form_values": {},
        "return_view": "dashboard",
    }

    def _redirect(view: str, **params: str) -> RedirectResponse:
        query = "&".join(f"{k}={v}" for k, v in params.items())
        url = f"/?view={view}" + (f"&{query}" if query else "")
        return RedirectResponse(url, status_code=303)

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request, view: str = "dashboard") -> HTMLResponse:
        return HTMLResponse(
            render_index(
                view=view,
                build_state=build_state,
                form_values=build_state.get("form_values", {}),
                graph_result=build_state.get("result") if view == "complete" else {},
                error_message=build_state.get("error", ""),
            )
        )

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "relay_clients": str(relay.client_count)}

    @app.get("/manifest/poll")
    async def manifest_poll() -> RedirectResponse:
        status = build_state.get("status", "idle")
        return_view = build_state.get("return_view", "dashboard")
        if status == "complete":
            return _redirect("complete")
        if status == "error":
            return _redirect("error", retry_view=return_view)
        return _redirect("building")

    @app.post("/manifest/build")
    async def build_from_form(request: Request) -> RedirectResponse:
        """Zero-JS build trigger via HTML form POST."""
        form = _form_dict(await request.form())
        build_state["form_values"] = form
        build_state["return_view"] = form.get("view", "dashboard")
        build_state["status"] = "building"
        build_state["log"] = [f"Starting transmutation: entry={form.get('entry_point', 'main.py')}"]

        await relay.emit_build_start({
            "entry_point": form.get("entry_point", "main.py"),
            "hooks": _hooks_from_form(form),
        })
        await relay.emit_build_progress("compiling", "Building topological DAG...")

        try:
            result = await _run_transmute(root, form)
            build_state["status"] = "complete"
            build_state["log"].append(f"Manifested {result['nodes']} nodes")
            build_state["result"] = result
            build_state.pop("error", None)
            await relay.emit_build_complete(result)
        except Exception as exc:
            build_state["status"] = "error"
            build_state["error"] = str(exc)
            build_state["log"].append(str(exc))
            await relay.emit_build_error(str(exc), build_state["log"])

        return _redirect("building")

    @app.post("/manifest/graph")
    async def build_graph_from_form(request: Request) -> RedirectResponse:
        """Build manifest from node-editor graph specification."""
        form = _form_dict(await request.form())
        build_state["form_values"] = form
        build_state["return_view"] = "editor"
        build_state["status"] = "building"
        build_state["log"] = ["Building manifest from node graph..."]

        await relay.emit_build_start({"source": "graph_editor"})

        try:
            spec = GraphSpec.from_form(form)
            if not spec.nodes:
                raise ValueError("Place at least one component on the canvas")

            builder = GraphBuilder(output_dir=root / "dist" / "graph")
            manifest, manifest_path = builder.build_and_serialize(spec)

            hook_report = run_hooks(_hooks_from_form(form))
            result = {
                "status": "graph_manifested",
                "manifest": str(manifest_path),
                "nodes": len(manifest.nodes),
                "entry_point": manifest.entry_point,
                "hooks": hook_report,
                "graph": {
                    "slots": [n.slot for n in spec.nodes],
                    "types": [n.component_type for n in spec.nodes],
                },
            }

            build_state["status"] = "complete"
            build_state["log"].append(f"Graph manifested: {len(manifest.nodes)} nodes")
            build_state["result"] = result
            build_state.pop("error", None)

            await relay.emit_graph_build(
                {"node_count": len(spec.nodes), "entry_slot": spec.entry_slot},
                result,
            )
        except Exception as exc:
            build_state["status"] = "error"
            build_state["error"] = str(exc)
            build_state["log"].append(str(exc))
            await relay.emit_build_error(str(exc), build_state["log"])

        return _redirect("building")

    @app.post("/manifest")
    async def trigger_build_api(payload: dict[str, Any] | None = None) -> JSONResponse:
        """JSON API build endpoint (for programmatic / test access)."""
        payload = payload or {}
        form = {
            "entry_point": payload.get("entry_point", "main.py"),
            "hook_gpu": "1" if "gpu" in payload.get("hooks", ["gpu"]) else "",
            "hook_platform": "1" if "platform" in payload.get("hooks", ["platform"]) else "",
            "onefile": "1" if payload.get("onefile") else "",
        }

        build_state["status"] = "building"
        build_state["log"] = [f"API transmutation: entry={form['entry_point']}"]

        try:
            result = await _run_transmute(root, form)
            build_state["status"] = "complete"
            build_state["log"].append(f"Manifested {result['nodes']} nodes")
            build_state["result"] = result
            await relay.emit_build_complete(result)
            return JSONResponse({
                "status": "Reality Manifested",
                "log": build_state["log"],
                "result": result,
            })
        except Exception as exc:
            build_state["status"] = "error"
            build_state["log"].append(str(exc))
            await relay.emit_build_error(str(exc), build_state["log"])
            return JSONResponse(
                {"status": "error", "log": build_state["log"], "error": str(exc)},
                status_code=500,
            )

    @app.get("/manifest/status")
    async def build_status() -> dict[str, Any]:
        return {**build_state, "relay_clients": relay.client_count}

    @app.websocket("/ws/flux")
    async def flux_websocket(websocket: WebSocket) -> None:
        """WebSocket relay for build event observers (not required by main UI)."""
        await relay.connect(websocket)
        try:
            while True:
                data = await websocket.receive_text()
                message = json.loads(data)

                if message.get("action") == "build":
                    form = {
                        "entry_point": message.get("entry_point", "main.py"),
                        "hook_gpu": "1" if "gpu" in message.get("hooks", []) else "",
                        "hook_platform": "1" if "platform" in message.get("hooks", []) else "",
                    }
                    await relay.emit_build_start(form)
                    await relay.emit_build_progress("compiling", "Building DAG...")
                    result = await _run_transmute(root, form)
                    await relay.emit_build_complete(result)
                    build_state["status"] = "complete"
                    build_state["result"] = result

                elif message.get("action") == "status":
                    await websocket.send_json({**build_state, "relay_clients": relay.client_count})
        except WebSocketDisconnect:
            await relay.disconnect(websocket)

    @app.websocket("/ws/build")
    async def build_websocket_legacy(websocket: WebSocket) -> None:
        """Legacy WebSocket endpoint — delegates to FluxRelay."""
        await flux_websocket(websocket)

    if static_dir.exists():
        app.mount("/static", StaticFiles(directory=static_dir), name="static")

    return app


def serve() -> None:
    """Entry point for utah-serve CLI."""
    import uvicorn

    app = create_app()
    uvicorn.run(app, host="127.0.0.1", port=8765)


if __name__ == "__main__":
    serve()
