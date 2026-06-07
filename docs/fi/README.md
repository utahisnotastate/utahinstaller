# UtahInstaller-dokumentaatio

**Kieli:** suomi · [English](../README.md) · [Eesti](../et/README.md) · [Русский](../ru/README.md) · [中文](../zh/README.md) · [日本語](../ja/README.md)

Tervetuloa UtahInstaller-dokumentaatioon. Valitse opas sen mukaan, **kuka olet**.

| Olen… | Aloita tästä | Aika |
|-------|--------------|------|
| **Lapsi** (aikuisen kanssa) | [Lapsille](for-kids/README.md) | 15 min |
| **Ei-tekninen käyttäjä** | [Kaikille](for-everyone/README.md) | 10 min |
| **Sovelluksen omistaja** | [Omistajille](for-app-owners/README.md) | 20 min |
| **Kehittäjä** | [Kehittäjille](for-developers/README.md) | 30 min |
| **CTO / tekninen johtaja** | [CTO:lle](for-ctos/README.md) | 25 min |
| **Yritysasiakas** | [Yrityksille](for-enterprise/README.md) | 35 min |

---

## Mikä on UtahInstaller?

UtahInstaller paketoi Python-sovelluksia niin, että ne toimivat muilla koneilla **ilman** valtavaa tiedostokasaa. Sen sijaan se luo sovelluksesta **kartan** (manifestin) ja pienen käynnistäjän.

- **Vanhat työkalut** → koko kirjan kopiointi  
- **UtahInstaller** → sisällysluettelo ja ohjeet kirjan uudelleen rakentamiseen

---

## Yhteiset resurssit

- [Sanasto](glossary.md) · [UKK](faq.md) · [Projektin README](../../README.md)

---

## Nopea asennus

```bash
pip install -e ".[dev]"
```

Windowsissa: `py -m pip install -e ".[dev]"`

| Versio | Kenelle | Lisät |
|--------|---------|-------|
| **Community** | Yksityiset, startupit | Manifest, GUI, solmu-editori |
| **Pro / Enterprise** | Käyttövarmuus | Lazarus, Formon OTA |
