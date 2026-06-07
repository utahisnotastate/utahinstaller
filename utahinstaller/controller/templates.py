"""Server-rendered Utah-Flux HTML templates — zero client-side JavaScript."""

from __future__ import annotations

import html
import json
from typing import Any

from utahinstaller.core.graph_builder import COMPONENT_TYPES

SLOT_COUNT = 6


def _esc(value: Any) -> str:
    return html.escape(str(value))


def _checked(condition: bool) -> str:
    return " checked" if condition else ""


def _selected(current: str, value: str) -> str:
    return " selected" if current == value else ""


def _focus_radios(active_slot: int) -> str:
    return "\n".join(
        f'<input type="radio" name="active_slot" id="focus-slot-{i}" '
        f'class="state-toggle slot-focus-radio"{_checked(active_slot == i)}>'
        for i in range(SLOT_COUNT)
    )


def _palette_html() -> str:
    items = []
    for slot in range(SLOT_COUNT):
        for key, meta in COMPONENT_TYPES.items():
            items.append(
                f'<label for="s{slot}_{key}" class="palette-item slot-palette-{slot}">'
                f'<span class="palette-icon" style="color:{meta["color"]}">{meta["icon"]}</span>'
                f'{meta["label"]}</label>'
            )
    return "\n".join(items)


def _slot_radios(slot: int, selected: str) -> str:
    radios = [
        f'<input type="radio" name="slot_{slot}" id="s{slot}_empty" '
        f'value="" class="state-toggle"{_checked(selected in ("", "empty"))}>',
    ]
    for key in COMPONENT_TYPES:
        radios.append(
            f'<input type="radio" name="slot_{slot}" id="s{slot}_{key}" '
            f'value="{key}" class="state-toggle"{_checked(selected == key)}>'
        )
    return "\n".join(radios)


def _slot_visual(slot: int) -> str:
    parts = [
        f'<div class="slot-empty"><span class="slot-num">{slot + 1}</span>'
        f'<span>click palette to place</span></div>',
    ]
    for key, meta in COMPONENT_TYPES.items():
        parts.append(
            f'<div class="slot-node node-{key}" style="--node-color:{meta["color"]}">'
            f'<span class="node-icon">{meta["icon"]}</span>'
            f'<span class="node-type">{meta["label"]}</span>'
            f'<input type="text" name="label_{slot}" class="node-label-input" '
            f'placeholder="label...">'
            f"</div>"
        )
    return "\n".join(parts)


def _edge_checkboxes(edges: dict[str, bool]) -> str:
    rows = []
    for to_slot in range(SLOT_COUNT):
        checks = []
        for from_slot in range(SLOT_COUNT):
            if from_slot == to_slot:
                continue
            key = f"edge_{from_slot}_to_{to_slot}"
            checks.append(
                f'<label class="edge-check edge-for-slot-{to_slot}">'
                f'<input type="checkbox" name="{key}" value="1"'
                f'{_checked(edges.get(key, False))}> '
                f'<span>{from_slot + 1} → {to_slot + 1}</span></label>'
            )
        rows.append(f'<div class="edge-group edge-for-slot-{to_slot}">{"".join(checks)}</div>')
    return "\n".join(rows)


def render_index(
    *,
    view: str = "dashboard",
    build_state: dict[str, Any] | None = None,
    form_values: dict[str, Any] | None = None,
    graph_result: dict[str, Any] | None = None,
    error_message: str = "",
) -> str:
    """Render the full Utah-Flux UI with server-driven state."""
    build_state = build_state or {}
    form_values = form_values or {}
    graph_result = graph_result or {}

    entry_point = _esc(form_values.get("entry_point", "main.py"))
    hook_gpu = form_values.get("hook_gpu", "1") in ("1", "on", True)
    hook_platform = form_values.get("hook_platform", "1") in ("1", "on", True)
    onefile = form_values.get("onefile") in ("1", "on", True)

    build_log = _esc("\n".join(build_state.get("log", ["Awaiting Build Manifest..."])))
    result_json = _esc(json.dumps(build_state.get("result", graph_result), indent=2))
    error_msg = _esc(error_message or build_state.get("error", ""))

    slot_values = {i: str(form_values.get(f"slot_{i}", "")) for i in range(SLOT_COUNT)}
    entry_slot = int(form_values.get("entry_slot", 0))
    active_slot = int(form_values.get("active_slot", entry_slot))
    edges = {k: v in ("1", "on", True) for k, v in form_values.items() if k.startswith("edge_")}

    slots_html = []
    for slot in range(SLOT_COUNT):
        slots_html.append(
            f'<div class="canvas-slot slot-{slot}">'
            f'<label for="focus-slot-{slot}" class="slot-bezel">Slot {slot + 1}</label>'
            f"{_slot_radios(slot, slot_values[slot])}"
            f'<div class="slot-visual">{_slot_visual(slot)}</div>'
            f"</div>"
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UtahInstaller — 1-Click Manifest Builder</title>
    <link rel="stylesheet" href="/static/utah.css">
</head>
<body data-view="{_esc(view)}">
    <div class="flux-container">
        <input type="checkbox" id="state-build-mode" class="state-toggle"{_checked(view == "building")}>
        <input type="checkbox" id="state-complete" class="state-toggle"{_checked(view == "complete")}>
        <input type="checkbox" id="state-error" class="state-toggle"{_checked(view == "error")}>
        <input type="checkbox" id="state-editor" class="state-toggle"{_checked(view == "editor")}>

        <header class="top-bar">
            <div class="brand">
                <span class="brand-mark">UFW</span>
                <span class="brand-name">UtahInstaller</span>
            </div>
            <span class="edition-badge">Community + Pro Lazarus</span>
        </header>

        <nav class="sidebar">
            <h2 class="sidebar-title">View</h2>
            <div class="view-tabs">
                <a href="/?view=dashboard" class="view-tab">Dashboard</a>
                <a href="/?view=editor" class="view-tab">Node Editor</a>
                <a href="/static/observer.html" class="view-tab" target="_blank">WS Observer</a>
            </div>

            <h2 class="sidebar-title">Manifest Controls</h2>

            <form id="build-form" method="POST" action="/manifest/build">
                <label class="field-label" for="entry-point">Entry Point</label>
                <input type="text" id="entry-point" name="entry_point" class="field-input"
                       value="{entry_point}">

                <label class="field-label checkbox-label">
                    <input type="checkbox" name="hook_gpu" value="1"{_checked(hook_gpu)}>
                    GPU/NPU Detection Hook
                </label>
                <label class="field-label checkbox-label">
                    <input type="checkbox" name="hook_platform" value="1"{_checked(hook_platform)}>
                    Platform Hook
                </label>
                <label class="field-label checkbox-label">
                    <input type="checkbox" name="onefile" value="1"{_checked(onefile)}>
                    One-File Bundle (.utah)
                </label>

                <button type="submit" class="action-btn primary build-submit">
                    [1-CLICK: MANIFEST BUILD]
                </button>
            </form>

            <div class="status-panel">
                <h3>Build Log</h3>
                <pre class="log-output">{build_log}</pre>
            </div>
        </nav>

        <main class="workspace">
            <div class="idle-view dashboard-view">
                <div class="hero">
                    <h1>System Idle</h1>
                    <p>Topological manifest engine ready. Submit the form to transmute your
                       application — pure Utah-Flux, zero JavaScript.</p>
                </div>
                <div class="feature-grid">
                    <article class="feature-card">
                        <h3>Zero-Compilation</h3>
                        <p>Compact DAG manifests replace binary blob bundling.</p>
                    </article>
                    <article class="feature-card">
                        <h3>Kinetic Snapshots</h3>
                        <p>Capture runtime state for instant cross-device resume.</p>
                    </article>
                    <article class="feature-card">
                        <h3>Formon OTA</h3>
                        <p>Targeted logic-node patches without full re-install.</p>
                    </article>
                    <article class="feature-card pro">
                        <h3>Lazarus Pro</h3>
                        <p>Auto-healing daemon wired into every deployed runtime.</p>
                    </article>
                </div>
            </div>

            <div class="editor-view">
                <div class="editor-header">
                    <h1>Node Editor</h1>
                    <p>Focus a slot, click a palette component to place it, then wire edges.</p>
                </div>

                <form id="graph-form" method="POST" action="/manifest/graph" class="editor-form">
                    <input type="hidden" name="view" value="editor">
                    {_focus_radios(active_slot)}

                    <div class="editor-layout">
                        <aside class="component-palette">
                            <h3>Component Palette</h3>
                            <p class="palette-hint">Select slot, then click to place:</p>
                            <div class="palette-grid">{_palette_html()}</div>

                            <h3>Incoming Edges</h3>
                            <p class="palette-hint">Dependencies for focused slot:</p>
                            <div class="edge-matrix">{_edge_checkboxes(edges)}</div>
                        </aside>

                        <div class="editor-canvas">
                            <div class="canvas-grid">{"".join(slots_html)}</div>

                            <div class="editor-controls">
                                <label class="field-label">Entry Slot</label>
                                <select name="entry_slot" class="field-input">
                                    {"".join(
                                        f'<option value="{i}"{_selected(str(entry_slot), str(i))}>'
                                        f"Slot {i + 1}</option>"
                                        for i in range(SLOT_COUNT)
                                    )}
                                </select>

                                <label class="field-label checkbox-label">
                                    <input type="checkbox" name="hook_gpu" value="1"{_checked(hook_gpu)}>
                                    GPU Hook
                                </label>
                                <label class="field-label checkbox-label">
                                    <input type="checkbox" name="hook_platform" value="1"
                                           {_checked(hook_platform)}>
                                    Platform Hook
                                </label>

                                <button type="submit" class="action-btn primary">
                                    MANIFEST GRAPH
                                </button>
                            </div>
                        </div>
                    </div>
                </form>
            </div>

            <div class="build-view">
                <h1>Manifesting Reality...</h1>
                <div class="progress-bar"><div class="progress-fill"></div></div>
                <p class="build-phase">Compiling topological graph...</p>
                <meta http-equiv="refresh" content="1;url=/manifest/poll">
            </div>

            <div class="complete-view">
                <h1>Reality Manifested</h1>
                <p>Your application logic graph has been transmuted successfully.</p>
                <pre class="log-output">{result_json}</pre>
                <a href="/?view=dashboard" class="action-btn secondary">Build Another</a>
            </div>

            <div class="error-view">
                <h1>Transmutation Failed</h1>
                <pre class="log-output error">{error_msg}</pre>
                <a href="/?view={_esc(view if view == "editor" else "dashboard")}"
                   class="action-btn secondary">Retry</a>
            </div>
        </main>
    </div>
</body>
</html>"""
