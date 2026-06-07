# UtahInstaller lastele

**Vanus:** umbes 8–14 (vanemaga)  
**Aeg:** 15 minutit

---

## Mida me teeme?

Kujutle, et ehitasid LEGO-st roboti. UtahInstaller kirjutab **retseptikaardi** (manifesti), et sõber saaks sama programmi oma arvutis käivitada.

1. Kirjutad väikese Pythoni programmi.  
2. UtahInstaller teeb retseptikaardi.  
3. Väike abiprogramm loeb retsepti ja käivitab rakenduse.

---

## Õpetus 1: Tervitus

```powershell
cd c:\code\UtahInstaller
py -m pip install -e ".[dev]"
py examples\demo_app\main.py
```

Peaksid nägema: `Manifested: Hello, UtahInstaller!`

---

## Õpetus 2: Retseptikaart

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
py -m utahinstaller.cli run dist\app.manifest
```

Otsi tulemuses: `"status": "transmuted"` ja `"nodes": 2`.

---

## Õpetus 3: Veebiehitaja

```powershell
py -m utahinstaller.cli serve
```

Ava brauseris: **http://127.0.0.1:8765** ja klõpsa **[1-CLICK: MANIFEST BUILD]**.

---

## Õpetus 4: Sõlmede redaktor

Ava: **http://127.0.0.1:8765/?view=editor**

1. Klõpsa **Slot 1** → vali **Entry Point**.  
2. Klõpsa **Slot 2** → vali **Sensor**.  
3. Märgi **1 → 2**.  
4. Klõpsa **MANIFEST GRAPH**.

---

## Sõnaraamat

| Sõna | Tähendus |
|------|----------|
| Manifest | Retseptikaart |
| Sõlm | Üks samm retseptis |
| Transmute | Koodi muutmine retseptiks |

Rohkem: [Sõnastik](../glossary.md)

---

## Kui midagi läheb valesti

| Probleem | Lahendus |
|----------|----------|
| Python puudub | Küsi vanemal installida python.org |
| `pip` ei tööta | Kasuta `py -m pip` |
| Faili ei leita | Kontrolli `main.py` kirjaviisi |

Edasi: [Kõigile](../for-everyone/README.md) · [Arendajatele](../for-developers/README.md)
