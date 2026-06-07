# UtahInstaller lapsille

**Ikä:** noin 8–14 (aikuisen kanssa) · **Aika:** 15 min

---

## Mitä teemme?

Kuvittele LEGO-robotti. UtahInstaller kirjoittaa **reseptikortin** (manifestin), jotta kaveri voi käynnistää saman ohjelman omalla koneellaan.

---

## Oppitunti 1: Tervehdys

```powershell
cd c:\code\UtahInstaller
py -m pip install -e ".[dev]"
py examples\demo_app\main.py
```

Näet: `Manifested: Hello, UtahInstaller!`

---

## Oppitunti 2: Reseptikortti

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
py -m utahinstaller.cli run dist\app.manifest
```

Etsi: `"status": "transmuted"`.

---

## Oppitunti 3: Verkkorakentaja

```powershell
py -m utahinstaller.cli serve
```

Avaa **http://127.0.0.1:8765** → **[1-CLICK: MANIFEST BUILD]**.

---

## Oppitunti 4: Solmu-editori

**http://127.0.0.1:8765/?view=editor**

1. **Slot 1** → **Entry Point**  
2. **Slot 2** → **Sensor**  
3. Valitse **1 → 2**  
4. **MANIFEST GRAPH**

Sanasto: [Sanasto](../glossary.md) · Seuraavaksi: [Kaikille](../for-everyone/README.md)
