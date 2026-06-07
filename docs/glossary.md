# Glossary

Short definitions for terms used across UtahInstaller documentation.

| Term | Plain English |
|------|---------------|
| **Manifest** | A compact file that describes your app as a list of logic pieces and how they connect. |
| **Topological graph / DAG** | A map of parts where arrows show “this piece needs that piece first.” No loops. |
| **Transmute / Transmutation** | UtahInstaller’s word for turning source code into a manifest (instead of “bundle”). |
| **Runtime stub** | A small program (~50KB) that reads the manifest and loads your app into memory. |
| **Node** | One piece of logic in the manifest graph (often one Python module). |
| **Entry point** | The file where your app starts (usually `main.py`). |
| **Hook** | An automatic check that runs at build time (e.g. “does this machine have a GPU?”). |
| **Kinetic snapshot** | A saved picture of app state (variables, etc.) so the app can resume where it left off. |
| **Golden Master** | The official, trusted copy of your manifest stored on a server. |
| **Lazarus** | Pro feature: a background helper that fixes broken manifest nodes using the Golden Master. |
| **Formon injection** | Pro feature: a small patch that updates only the nodes that changed (OTA update). |
| **Utah-Flux** | The CSS-only UI system — buttons and screens driven by hidden checkboxes, not JavaScript. |
| **FluxRelay** | Server-side WebSocket that broadcasts build events to observer tools. |
| **Node Editor** | Visual screen where you place components (sensor, GPU, etc.) and wire them together. |
| **Community edition** | Free, open-source core of UtahInstaller. |
| **Pro / Enterprise** | Paid tier with Lazarus self-healing and Formon OTA delivery. |
