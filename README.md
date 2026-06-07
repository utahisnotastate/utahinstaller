# UtahInstaller (UFW-Installer)

[![CI](https://github.com/utahisnotastate/utahinstaller/actions/workflows/ci.yml/badge.svg)](https://github.com/utahisnotastate/utahinstaller/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

Topological manifest packaging framework — **transmutation over bundling**.

**Repository:** [github.com/utahisnotastate/utahinstaller](https://github.com/utahisnotastate/utahinstaller)
Instead of shipping binary blobs like traditional bundlers, UtahInstaller maps your Python application into a compact **directed acyclic graph (DAG)** of logic nodes. At runtime, a lightweight ~50KB stub reconstructs your application directly from this graph.

---

## Documentation

**Start here:** [docs/README.md](docs/README.md) — guides for every audience (English).

**Translations** (separate doc trees): [Estonian](docs/et/README.md) · [Finnish](docs/fi/README.md) · [Russian](docs/ru/README.md) · [Chinese](docs/zh/README.md) · [Japanese](docs/ja/README.md) · [All languages](docs/LANGUAGES.md)

| Audience | Guide |
|----------|-------|
| Kids (with a helper) | [docs/for-kids](docs/for-kids/README.md) |
| Non-technical users | [docs/for-everyone](docs/for-everyone/README.md) |
| App owners | [docs/for-app-owners](docs/for-app-owners/README.md) |
| Developers | [docs/for-developers](docs/for-developers/README.md) |
| CTOs | [docs/for-ctos](docs/for-ctos/README.md) |
| Enterprise clients | [docs/for-enterprise](docs/for-enterprise/README.md) |

Also: [Glossary](docs/glossary.md) · [FAQ](docs/faq.md)

---

## Features

| Feature | Module | Description |
|---------|--------|-------------|
| **Zero-Compilation Manifests** | `core/manifest_engine.py` | Source → topological DAG, serialized via `marshal` |
| **Kinetic-State Snapshots** | `core/snapshot.py` | Capture/restore runtime globals for instant resume |
| **Transmuter Compiler** | `transmuter/compiler.py` | Memory-mapped preflight + platform wrapper generation |
| **Environment Hooks** | `hooks/` | GPU/NPU and platform auto-detection injections |
| **Runtime Stub** | `client/runtime_stub.py` | Live-loads manifest nodes in dependency order |
| **Lazarus Daemon** (Pro) | `pro/lazarus_daemon.py` | Auto-healing via Golden Master fetch & node repair |
| **Formon OTA** (Pro) | `pro/formon.py` | Targeted logic-node patches without full re-install |
| **1-Click GUI** | `ui/` + `controller/` | Utah-Flux zero-JS UI + FluxRelay WebSocket observer |
| **Node Editor** | `core/graph_builder.py` | CSS-only visual component graph → manifest |
| **FluxRelay** | `controller/flux_relay.py` | Server-side WS broadcast for build telemetry |

---

## Quick Start

```bash
# Install
pip install -e ".[dev]"

# Build a manifest from the demo app
utah-install build examples/demo_app -e main.py -o dist

# Run the manifest
utah-install run dist/app.manifest

# Launch the 1-Click GUI builder (zero JavaScript)
utah-serve
# → http://127.0.0.1:8765
# → Node Editor: http://127.0.0.1:8765/?view=editor
# → WS Observer: http://127.0.0.1:8765/static/observer.html

# Run with Lazarus auto-healing (Pro)
utah-install run dist/app.manifest --lazarus https://repo.example.com/golden.manifest
# Or place lazarus.json beside the manifest for auto-discovery
```

Windows:

```powershell
py -m pip install -e ".[dev]"
py -m utahinstaller.cli build examples/demo_app -e main.py -o dist
```

---

## CLI Reference

```
utah-install build [SOURCE]     Transmute source into manifest
  -e, --entry main.py           Entry point file
  -o, --output dist             Output directory
  --hook gpu                    Run environment hook (repeatable)
  --onefile                     Create single .utah bundle
  --snapshot                    Capture kinetic snapshot at build

utah-install run MANIFEST       Execute a manifest
  --snapshot DIR                Restore from snapshot store
  --lazarus URL                 Enable Lazarus Golden Master healing
  --lazarus-config PATH         Load lazarus.json config

utah-install patch MANIFEST     Formon OTA patches (Pro)
  --golden PATH                 Diff against golden master
  --apply BUNDLE                Apply .formon patch bundle

utah-install serve              Start GUI builder server
  --host 127.0.0.1 --port 8765
```

Full API and tutorials: [docs/for-developers](docs/for-developers/README.md)

---

## Architecture

```
utahinstaller/
├── core/           Manifest Engine + Graph Builder + Kinetic Snapshots
├── transmuter/     Binary-to-Graph compiler
├── hooks/          Environment injections (GPU, platform)
├── client/         Lightweight runtime stub + Lazarus loader
├── pro/            LazarusDaemon + FormonInjector (Enterprise)
├── controller/     FastAPI server, FluxRelay, HTML templates
└── cli.py          Command-line interface

ui/
├── utah.css        Utah-Flux CSS state-machine UI
└── observer.html   Optional WebSocket build observer
```

---

## Pro vs Community

| | Community | Pro / Enterprise |
|---|-----------|------------------|
| Manifest engine, GUI, Node Editor | ✅ | ✅ |
| Lazarus self-healing | ❌ | ✅ |
| Formon OTA patches | ❌ | ✅ |
| License | MIT (open source) | Commercial |

See [docs/for-ctos](docs/for-ctos/README.md) for evaluation guidance.

---

## License

MIT
