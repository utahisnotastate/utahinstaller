# UtahInstaller for Developers

**For:** Software engineers, DevOps, and technical contributors  
**Time:** 30 minutes  
**Prerequisites:** Python 3.10+, basic CLI comfort

---

## Architecture overview

```
Source tree (.py)          Transmuter              Output
      │                       │                      │
      ├─ main.py ────────────►│ ManifestEngine ─────► app.manifest
      ├─ utils.py             │   (DAG compile)      utah_run.exe.bat
      └─ ...                  │                      │
                              ├─ hooks (gpu, platform)
                              └─ optional .utah bundle

app.manifest ──► UtahRuntime (client/runtime_stub.py) ──► exec nodes in topo order
                      │
                      └─ optional LazarusDaemon (Pro) ──► heal + retry
```

---

## Tutorial 1: Install and first build

```bash
git clone <your-repo>
cd UtahInstaller
pip install -e ".[dev]"
```

Build the demo app:

```bash
utah-install build examples/demo_app -e main.py -o dist --hook gpu --hook platform
```

Run the manifest:

```bash
utah-install run dist/app.manifest
```

Expected JSON from build:

```json
{
  "status": "transmuted",
  "manifest": "dist/app.manifest",
  "wrapper": "dist/utah_run.exe.bat",
  "nodes": 2,
  "platform": "windows"
}
```

---

## Tutorial 2: Project layout for your app

Minimum structure UtahInstaller expects:

```
my_app/
├── main.py          # entry point (-e main.py)
├── lib/
│   └── helpers.py   # auto-discovered
└── dist/            # output (created on build)
```

**Discovery rules** (`core/manifest_engine.py`):

- Recursively finds `*.py` under source root  
- Skips private modules (`_foo.py`, except `__init__.py`)  
- Parses `import` statements to build dependency edges  
- Serializes compiled bytecode via `marshal`

---

## Tutorial 3: CLI reference (deep)

### `build`

```bash
utah-install build [SOURCE] \
  -e main.py \
  -o dist \
  --hook gpu \
  --hook platform \
  --onefile \
  --snapshot
```

| Flag | Effect |
|------|--------|
| `--hook` | Runs registered hook injections; metadata attached to nodes |
| `--onefile` | Emits `app-{platform}.utah` (zlib bundle with magic `UTAH\x01`) |
| `--snapshot` | Captures kinetic snapshot at build time in `dist/snapshots/` |

### `run`

```bash
utah-install run dist/app.manifest \
  --snapshot dist/snapshots \
  --lazarus https://cdn.example.com/golden.manifest \
  --lazarus-config ./lazarus.json
```

### `patch` (Pro)

```bash
# Create OTA bundle by diffing against golden manifest
utah-install patch dist/app.manifest --golden dist/golden.manifest

# Apply bundle
utah-install patch dist/app.manifest --apply dist/app.formon
```

### `serve`

```bash
utah-install serve --source . --host 0.0.0.0 --port 8765
```

---

## Tutorial 4: HTTP & WebSocket API

### REST

| Method | Path | Purpose |
|--------|------|---------|
| `GET` | `/` | Server-rendered Utah-Flux UI |
| `GET` | `/health` | Liveness + relay client count |
| `POST` | `/manifest` | JSON API build (tests, CI) |
| `POST` | `/manifest/build` | HTML form build (zero-JS UI) |
| `POST` | `/manifest/graph` | Node editor form build |
| `GET` | `/manifest/status` | Last build state |
| `GET` | `/manifest/poll` | Meta-refresh redirect target |

**JSON build example:**

```bash
curl -X POST http://127.0.0.1:8765/manifest \
  -H "Content-Type: application/json" \
  -d '{"entry_point":"main.py","hooks":["platform","gpu"]}'
```

### WebSocket (`/ws/flux`)

```json
{"action": "build", "entry_point": "main.py", "hooks": ["platform"]}
{"action": "status"}
```

Events broadcast: `build_start`, `build_progress`, `build_complete`, `build_error`, `graph_build_complete`.

Optional observer UI: `/static/observer.html`

---

## Tutorial 5: Custom hooks

Register environment injections in `hooks/`:

```python
from utahinstaller.hooks import register_hook

@register_hook("my_cloud")
def my_cloud_hook() -> dict:
    return {"region": "us-west", "available": True}
```

Use at build time:

```bash
utah-install build . --hook my_cloud
```

Built-in hooks: `gpu`, `platform` (see `hooks/gpu_detection.py`).

---

## Tutorial 6: Graph builder (Node Editor backend)

Programmatic graph manifest:

```python
from utahinstaller.core.graph_builder import GraphBuilder, GraphNode, GraphSpec

spec = GraphSpec(
    nodes=[
        GraphNode(slot=0, component_type="entry", label="main"),
        GraphNode(slot=1, component_type="sensor", dependencies=[0]),
    ],
    entry_slot=0,
)

builder = GraphBuilder(output_dir="dist/graph")
manifest, path = builder.build_and_serialize(spec)
```

Component types: `entry`, `sensor`, `actuator`, `gpu`, `npu`, `storage`, `network`, `hook`.

---

## Tutorial 7: Kinetic snapshots

```python
from utahinstaller.core.snapshot import SnapshotStore

store = SnapshotStore("dist/snapshots")
store.capture({"user_level": 5, "session": "abc"}, metadata={"phase": "runtime"})
```

Restore at run time:

```bash
utah-install run dist/app.manifest --snapshot dist/snapshots
```

---

## Tutorial 8: CI integration (GitHub Actions sketch)

```yaml
- name: Install UtahInstaller
  run: pip install -e ".[dev]"

- name: Transmute manifest
  run: utah-install build . -e main.py -o dist --hook platform

- name: Test runtime
  run: utah-install run dist/app.manifest

- name: Upload artifact
  uses: actions/upload-artifact@v4
  with:
    name: manifest
    path: dist/
```

---

## Extending the runtime

`UtahRuntime` (`client/runtime_stub.py`) loads nodes in topological order, registers `sys.modules`, then executes the entry node in `__main__` namespace.

To integrate Pro healing:

```python
from utahinstaller.client.lazarus_loader import create_daemon, LazarusSettings
from utahinstaller.client.runtime_stub import UtahRuntime

settings = LazarusSettings(enabled=True, golden_url="https://...")
daemon = create_daemon(Path("dist/app.manifest"), settings)
runtime = UtahRuntime("dist/app.manifest", lazarus=daemon)
runtime.run()
```

---

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Entry point not found` | Wrong `-e` path | Path relative to source root |
| `Cyclic dependencies` | Circular imports in project | Refactor imports |
| Form POST 500 | Missing `python-multipart` | `pip install python-multipart` |
| Empty graph build | No slots selected in editor | Place ≥1 component |
| Lazarus no repair | Golden URL unreachable | Check cache in `.lazarus_cache/` |

Run tests:

```bash
pytest -v
```

---

## Module map

| Module | Responsibility |
|--------|----------------|
| `core/manifest_engine.py` | AST import scan, DAG build, marshal I/O |
| `core/graph_builder.py` | Visual graph → manifest |
| `core/snapshot.py` | Kinetic state capture/restore |
| `transmuter/compiler.py` | Build pipeline, wrappers, onefile |
| `client/runtime_stub.py` | Live loader + Lazarus integration |
| `pro/lazarus_daemon.py` | Golden Master repair |
| `pro/formon.py` | OTA patch diff/apply |
| `controller/manifest_server.py` | FastAPI app |
| `controller/flux_relay.py` | WS broadcast |
| `controller/templates.py` | Zero-JS HTML renderer |

---

## Next steps

- Strategy & procurement: [For CTOs](../for-ctos/README.md)  
- Lazarus / Formon operations: [For Enterprise](../for-enterprise/README.md)  
- [Glossary](../glossary.md) · [FAQ](../faq.md)
