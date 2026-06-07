# UtahInstaller Documentation

**Repository:** [github.com/utahisnotastate/utahinstaller](https://github.com/utahisnotastate/utahinstaller)

**Language:** English · Other languages (separate docs): [Estonian](et/README.md) · [Finnish](fi/README.md) · [Russian](ru/README.md) · [Chinese](zh/README.md) · [Japanese](ja/README.md) · [All languages](LANGUAGES.md)

Welcome to the UtahInstaller docs. Pick the guide that matches **who you are**, not how much you already know.

| I am a… | Start here | Time needed |
|---------|------------|---------------|
| **Kid** (with a grown-up helper) | [For Kids](for-kids/README.md) | 15 minutes |
| **Non-technical user** (I just want it to work) | [For Everyone](for-everyone/README.md) | 10 minutes |
| **App owner** (I run a product, not code) | [For App Owners](for-app-owners/README.md) | 20 minutes |
| **Developer / engineer** | [For Developers](for-developers/README.md) | 30 minutes |
| **CTO / technical leader** | [For CTOs](for-ctos/README.md) | 25 minutes |
| **Enterprise client** (Pro, Lazarus, OTA) | [For Enterprise](for-enterprise/README.md) | 35 minutes |

---

## What is UtahInstaller?

UtahInstaller packages Python apps so they can run on other computers **without** shipping a giant folder of mystery files. Instead of old-style “bundling,” it builds a **map of your app** (a manifest) and a tiny runner that follows that map at startup.

Think of it like:

- **Old tools** → photocopying every page of a book and stapling it shut  
- **UtahInstaller** → writing a table of contents and teaching the computer how to rebuild the book from that list

---

## Shared resources

- [Glossary](glossary.md) — plain-language definitions  
- [FAQ](faq.md) — common questions across all audiences  
- [Project README](../README.md) — install commands and CLI cheat sheet  

---

## Documentation map

```
docs/
├── README.md                 ← You are here
├── glossary.md
├── faq.md
├── for-kids/                 ← Ages ~8–14, fun tutorials
├── for-everyone/             ← No coding required
├── for-app-owners/           ← Business & product focus
├── for-developers/           ← CLI, API, extension
├── for-ctos/                 ← Strategy & architecture
└── for-enterprise/           ← Pro features & operations
```

---

## Quick install (all audiences)

```bash
pip install -e ".[dev]"
```

On Windows, if `pip` is not found:

```powershell
py -m pip install -e ".[dev]"
```

Need help choosing an edition?

| Edition | Best for | Key extras |
|---------|----------|------------|
| **Community** | Individuals, startups, learning | Manifest engine, GUI builder, node editor |
| **Pro / Enterprise** | Teams that need uptime guarantees | Lazarus auto-healing, Formon OTA patches |

See [For CTOs](for-ctos/README.md) and [For Enterprise](for-enterprise/README.md) for the full comparison.
