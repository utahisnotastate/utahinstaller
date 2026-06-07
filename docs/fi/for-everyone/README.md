# UtahInstaller kaikille

**Kenelle:** Ilman koodausta paketoida tai ajaa · **Aika:** 10 min

---

## Mitä UtahInstaller tekee

Tarjoaa **verkkopaneelin** yhden napin paketointiin.

Pyydä IT:ltä: asennus, sovelluskansio, entry point (`main.py`).

---

## Oppitunti 1: Yhden klikkauksen build

```powershell
py -m utahinstaller.cli serve --source C:\polku\sovellukseen
```

Avaa **http://127.0.0.1:8765** → **[1-CLICK: MANIFEST BUILD]**.

Tulos kansiossa `dist`: `app.manifest` ja `utah_run.exe.bat`.

---

## Oppitunti 2: Solmu-editori

**http://127.0.0.1:8765/?view=editor**

Valitse slot → komponentti paletista → yhdistä reunat → **MANIFEST GRAPH**.

---

## Pikaviite

| Haluan… | Tee… |
|---------|------|
| Paketoida | Paneeli → BUILD |
| Komponenteista | `/?view=editor` |
| Apua | [UKK](../faq.md) |

Älä sulje terminaalia buildin aikana.
