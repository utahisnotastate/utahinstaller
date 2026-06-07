# UtahInstaller kõigile

**Kellele:** Ilma programmeerimiseta pakendada või käivitada  
**Aeg:** 10 minutit

---

## Mida UtahInstaller teeb

Annab **veebipaneeli**, kus saad ühe nupuga rakenduse pakendada.

Enne alustamist küsi IT-lt või arendajalt:

1. UtahInstaller on paigaldatud  
2. Rakenduse kausta tee  
3. Sisenemispunkti fail (tavaliselt `main.py`)

---

## Õpetus 1: Ühe klõpsuga ehitus

```powershell
py -m utahinstaller.cli serve --source C:\tee\sinu\rakendusse
```

Ava: **http://127.0.0.1:8765**

| Seade | Soovitus |
|-------|----------|
| Entry Point | `main.py` |
| GPU/NPU Hook | Jäta märgitud |
| Platform Hook | Jäta märgitud |

Klõpsa **[1-CLICK: MANIFEST BUILD]**. Tulemus on kaustas `dist`.

---

## Õpetus 2: Sõlmede redaktor

**http://127.0.0.1:8765/?view=editor**

1. Vali **Slot**.  
2. Klõpsa komponenti paletis.  
3. Ühenda servad (**1 → 2**).  
4. Klõpsa **MANIFEST GRAPH**.

---

## Kiirviide

| Tahan… | Tee… |
|--------|------|
| Pakendada | Paneel → 1-CLICK BUILD |
| Komponentidest ehitada | `/?view=editor` |
| Abi | [KKK](../faq.md) |

Ära sulge terminali, kuni server töötab.
