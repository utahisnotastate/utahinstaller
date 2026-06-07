# UtahInstaller for App Owners

**For:** Founders, product managers, and operators who **own** an application but don't write code daily  
**Time:** 20 minutes  
**Goal:** Understand what UtahInstaller buys you, how releases work, and what to ask your team for

---

## Executive summary (30 seconds)

UtahInstaller is how your team **ships** your Python product to users' machines or devices. Instead of fragile “copy the whole folder” installs, you get:

- **Faster updates** (patch single pieces, not the whole app)  
- **Fewer support tickets** (optional auto-healing in Pro)  
- **A visual builder** your non-engineers can use for simple packaging  

You don't need to run commands yourself — but you need to know what to request from engineering and what to promise customers.

---

## What problem does this solve?

| Old world | With UtahInstaller |
|-----------|-------------------|
| “Download the 400 MB installer again” | “A 2 KB patch updated one feature” |
| Crash → user sends logs → wait for fix | Pro: Lazarus repairs corrupted pieces automatically |
| Only developers can trigger builds | PMs can use the 1-Click GUI or Node Editor |
| Opaque binary blobs | Readable manifest graph (auditable) |

---

## Tutorial 1: Your first release (what to ask engineering)

### Week 0 — Setup (one time)

Request from your tech lead:

- [ ] UtahInstaller added to the build pipeline  
- [ ] Entry point documented (`main.py` or equivalent)  
- [ ] `dist/` output published to your release channel (S3, GitHub Releases, internal portal)  
- [ ] Decision: **Community** vs **Pro** (see below)

### Week 1 — First customer-ready build

1. Engineering runs a manifest build (GUI or CI).  
2. You receive: `app.manifest` + launcher (`utah_run.exe.bat` or shell script).  
3. QA verifies the launcher on a **clean machine** (no dev tools installed).  
4. You tag the release in your changelog: `v1.0.0 — Utah manifest build`.

### Checklist before you call it “shipped”

| Item | Owner | Done? |
|------|-------|-------|
| App starts from launcher | QA | ☐ |
| Version number in release notes | You | ☐ |
| Rollback plan documented | Eng | ☐ |
| Support knows where logs live | Ops | ☐ |

---

## Tutorial 2: Planning updates (Formon OTA — Pro)

When you fix a bug or add a small feature, you don't always need a full reinstall.

### Release types

| Type | User experience | When to use |
|------|-----------------|-------------|
| **Formon patch** | Silent or one-click micro-update | Bug fix in one module |
| **Full manifest** | Replace entire `app.manifest` | Major refactor, new dependencies |
| **One-file `.utah` bundle** | Single downloadable artifact | Simplified distribution |

### What to put in release notes (customer-facing)

**Good:**

> v1.2.1 — Improved temperature sensor accuracy. No restart required.

**Avoid:**

> Updated node `b10564ab7d2c520c` in the topological DAG.

Your users care about outcomes, not internals.

### Ask engineering for

1. Patch size (KB, not MB)  
2. Whether restart is required  
3. Minimum compatible version  

---

## Tutorial 3: Using the GUI yourself (no engineering degree)

You can trigger builds when engineering has started the server:

```powershell
py -m utahinstaller.cli serve --source C:\your\product\repo
```

Then open **http://127.0.0.1:8765**.

**Safe tasks for app owners:**

- Trigger rebuild after copy/marketing site updates a config path  
- Use Node Editor to prototype hardware layouts before spec'ing firmware  
- Read build logs before escalating to engineering  

**Leave to engineering:**

- Changing hooks, Lazarus URLs, or Golden Master checksums  
- Editing Python source  

---

## Community vs Pro — what should you buy?

| Need | Community | Pro |
|------|-----------|-----|
| Package and run apps | ✅ | ✅ |
| Visual builder | ✅ | ✅ |
| Self-healing on customer machines | ❌ | ✅ Lazarus |
| Small OTA patches | ❌ | ✅ Formon |
| Golden Master hosting | ❌ | ✅ (you provide URL) |
| SLA / support contract | Community / best-effort | Enterprise |

**Rule of thumb:** If a crashed app costs you money *while you sleep*, evaluate Pro.

Deep dive: [For CTOs](../for-ctos/README.md) · [For Enterprise](../for-enterprise/README.md)

---

## Metrics to track

| Metric | Why it matters |
|--------|----------------|
| **Mean time to patch (MTTP)** | Formon should shrink this vs full reinstalls |
| **Support tickets / crash** | Lazarus should lower this in Pro deployments |
| **Build success rate** | Failed manifests block releases |
| **Patch adoption %** | Are users actually getting OTA updates? |

Ask engineering to pipe build events from **FluxRelay** into your monitoring if you want live dashboards.

---

## Talking to customers

### What you CAN say

- “Updates are delivered as small, targeted patches.”  
- “Our deployment system maps every part of the application for reliability.”  
- “Enterprise plans include automatic recovery from corrupted installs.”  

### What to avoid unless validated

- “Uncrashable” — say “self-healing” instead  
- “Works on every device ever” — say “cross-platform manifests with OS-specific launchers”  

---

## RACI matrix (who does what)

| Task | You (App Owner) | Engineering | IT/Ops | Enterprise Support |
|------|-----------------|-------------|--------|-------------------|
| Prioritize releases | **A** | C | I | I |
| Run manifest builds | I | **R** | C | I |
| Host Golden Master | A | **R** | C | C |
| Customer OTA policy | **A** | C | R | C |
| Choose Community vs Pro | **A** | C | I | C |

*R = Responsible, A = Accountable, C = Consulted, I = Informed*

---

## Next steps

- Non-technical how-to: [For Everyone](../for-everyone/README.md)  
- Technical depth: [For Developers](../for-developers/README.md)  
- Enterprise rollout: [For Enterprise](../for-enterprise/README.md)  
- Questions: [FAQ](../faq.md)
