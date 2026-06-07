# UtahInstaller kehittäjille

**Kenelle:** Insinöörit, DevOps · **Vaatimus:** Python 3.10+

---

## Arkkitehtuuri

Lähdekoodi → **Transmuter** → manifest + wrapper → **UtahRuntime** → valinnainen **Lazarus**.

---

## Asennus ja build

```bash
pip install -e ".[dev]"
utah-install build examples/demo_app -e main.py -o dist --hook gpu --hook platform
utah-install run dist/app.manifest
```

---

## CLI

```bash
utah-install build [SOURCE] -e main.py -o dist --onefile --snapshot
utah-install run dist/app.manifest --lazarus URL
utah-install patch dist/app.manifest --golden golden.manifest --apply patch.formon
utah-install serve --port 8765
```

---

## API

| Metodi | Polku |
|--------|-------|
| POST | `/manifest` — JSON-build |
| POST | `/manifest/build` — lomake |
| POST | `/manifest/graph` — editori |
| WS | `/ws/flux` |

---

## Vianetsintä

| Ongelma | Ratkaisu |
|---------|----------|
| Entry point not found | Tarkista `-e` |
| Sykliset riippuvuudet | Refaktoroi importit |
| multipart puuttuu | `pip install python-multipart` |

`pytest -v` · [CTO:lle](../for-ctos/README.md) · [Yrityksille](../for-enterprise/README.md)
