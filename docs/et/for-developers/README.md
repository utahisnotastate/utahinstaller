# UtahInstaller arendajatele

**Kellele:** Tarkvaraarendajad, DevOps  
**Eeldused:** Python 3.10+

---

## Arhitektuur

Lähtekood → **Transmuter** → `app.manifest` + käivitaja → **UtahRuntime** → valikuline **Lazarus** (Pro).

---

## Õpetus 1: Paigaldus ja ehitus

```bash
pip install -e ".[dev]"
utah-install build examples/demo_app -e main.py -o dist --hook gpu --hook platform
utah-install run dist/app.manifest
```

---

## Õpetus 2: Projekti struktuur

```
my_app/
├── main.py
├── lib/helpers.py
└── dist/
```

Avastab `*.py`, parsib `import`-e, serialiseerib `marshal`-iga.

---

## CLI

```bash
utah-install build [SOURCE] -e main.py -o dist --hook gpu --onefile --snapshot
utah-install run dist/app.manifest --lazarus URL --lazarus-config ./lazarus.json
utah-install patch dist/app.manifest --golden dist/golden.manifest --apply bundle.formon
utah-install serve --source . --port 8765
```

---

## HTTP API

| Meetod | Tee |
|--------|-----|
| GET | `/` — Utah-Flux UI |
| POST | `/manifest` — JSON ehitus |
| POST | `/manifest/build` — vormi ehitus |
| POST | `/manifest/graph` — sõlmede redaktor |
| WS | `/ws/flux` — FluxRelay |

---

## Kohandatud hook

```python
from utahinstaller.hooks import register_hook

@register_hook("my_cloud")
def my_cloud_hook():
    return {"region": "eu-north"}
```

---

## Tõrkeotsing

| Sümptom | Lahendus |
|---------|----------|
| Entry point not found | Kontrolli `-e` teed |
| Tsüklilised sõltuvused | Refaktoreeri importe |
| Vorm POST 500 | `pip install python-multipart` |

```bash
pytest -v
```

Edasi: [CTO-dele](../for-ctos/README.md) · [Ettevõttele](../for-enterprise/README.md)
