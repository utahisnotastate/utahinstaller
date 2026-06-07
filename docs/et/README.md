# UtahInstaller dokumentatsioon

**Keel:** eesti · [English](../README.md) · [Suomi](../fi/README.md) · [Русский](../ru/README.md) · [中文](../zh/README.md) · [日本語](../ja/README.md)

Tere tulemast UtahInstaller dokumentatsiooni. Vali juhend vastavalt **kes sa oled**, mitte selle järgi, kui palju sa juba tead.

| Olen… | Alusta siit | Aeg |
|-------|-------------|-----|
| **Laps** (täiskasvanu abiga) | [Lastele](for-kids/README.md) | 15 min |
| **Mitte-tehniline kasutaja** | [Kõigile](for-everyone/README.md) | 10 min |
| **Rakenduse omanik** | [Omanikele](for-app-owners/README.md) | 20 min |
| **Arendaja** | [Arendajatele](for-developers/README.md) | 30 min |
| **CTO / tehniline juht** | [CTO-dele](for-ctos/README.md) | 25 min |
| **Ettevõtte klient** | [Ettevõttele](for-enterprise/README.md) | 35 min |

---

## Mis on UtahInstaller?

UtahInstaller pakendab Pythoni rakendusi nii, et need töötavad teistel arvutitel **ilma** suure salajaste failide kaustata. Vanade «pakkijate» asemel ehitab see rakenduse **kaardi** (manifesti) ja väikese käivitaja, mis seda kaarti järgib.

- **Vanad tööriistad** → kogu raamatu fotokoopia ja klambrid  
- **UtahInstaller** → sisukord ja juhised arvutile, kuidas raamat uuesti kokku panna

---

## Ühised ressursid

- [Sõnastik](glossary.md)  
- [KKK](faq.md)  
- [Projekti README](../../README.md)

---

## Kiire paigaldus

```bash
pip install -e ".[dev]"
```

Windowsis:

```powershell
py -m pip install -e ".[dev]"
```

| Väljaanne | Kellele | Lisad |
|-----------|---------|-------|
| **Community** | Üksikud, idufirmad | Manifest, GUI, sõlmede redaktor |
| **Pro / Enterprise** | Töökindluse vajadus | Lazarus, Formon OTA |

Vaata [CTO-dele](for-ctos/README.md) ja [Ettevõttele](for-enterprise/README.md).
