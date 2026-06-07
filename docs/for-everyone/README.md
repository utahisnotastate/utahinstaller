# UtahInstaller for Everyone

**For:** Anyone who wants to package or run an app **without reading code**  
**Time:** 10 minutes  
**Skill level:** None required

---

## What UtahInstaller does for you

You have a Python application. You want to:

- Run it on another computer, or  
- Click one button to “package” it properly  

UtahInstaller gives you a **web dashboard** for that. No programming required for the basic workflow.

---

## Before you start

Ask your technical contact (developer or IT) for:

1. **UtahInstaller installed** on your machine  
2. The **folder path** to your app (e.g. `examples/demo_app`)  
3. The **entry point filename** (usually `main.py`)

---

## Tutorial 1: One-click build (web dashboard)

### Step 1 — Start the builder

Your helper runs this once in a terminal:

```powershell
py -m utahinstaller.cli serve --source C:\path\to\your\app
```

Replace the path with your actual app folder.

### Step 2 — Open the dashboard

In Chrome, Edge, or Firefox, go to:

**http://127.0.0.1:8765**

### Step 3 — Configure (optional)

| Setting | What it means | Recommendation |
|---------|---------------|----------------|
| **Entry Point** | The file that starts your app | Leave as `main.py` unless told otherwise |
| **GPU/NPU Hook** | Detects graphics hardware | Leave checked |
| **Platform Hook** | Detects Windows/Mac/Linux | Leave checked |
| **One-File Bundle** | Single `.utah` file instead of a folder | Check if IT asked for one file |

### Step 4 — Build

Click **[1-CLICK: MANIFEST BUILD]**.

You'll briefly see **Manifesting Reality...**, then **Reality Manifested** with a results box.

### Step 5 — Find your output

Your packaged files are in a `dist` folder inside your app directory:

- `app.manifest` — the app map  
- `utah_run.exe.bat` — double-click launcher (Windows)

Give the whole `dist` folder to IT or your developer for distribution.

---

## Tutorial 2: Visual Node Editor

Use this when your app is made of **parts** (sensors, GPU, storage, etc.) rather than one simple script.

### Step 1 — Open the editor

**http://127.0.0.1:8765/?view=editor**

### Step 2 — Add components

1. Click a **Slot** number on the grid (e.g. Slot 1). The slot border turns cyan.
2. In the left **Component Palette**, click a type (e.g. **Entry Point**).
3. The component appears in that slot.
4. Repeat for other slots (e.g. **Sensor** in Slot 2).

### Step 3 — Wire dependencies

1. Focus the slot that should *receive* data (e.g. Slot 2).
2. Under **Incoming Edges**, check boxes like **1 → 2** (Slot 1 connects to Slot 2).

### Step 4 — Set the starting slot

In **Entry Slot**, pick which slot is the “front door” of your app.

### Step 5 — Build the graph

Click **MANIFEST GRAPH**. Output goes to `dist/graph/graph.manifest`.

---

## Tutorial 3: Check that a build worked

After any build:

1. Read the **Build Log** in the left sidebar — it should mention how many nodes were created.  
2. On the success screen, look for `"status": "transmuted"` or `"graph_manifested"`.  
3. Confirm the `dist` folder exists on disk.

If you see **Transmutation Failed**, copy the red error text and send it to your technical contact.

---

## What you do NOT need to worry about

- Writing Python  
- Command-line tools (unless you enjoy them)  
- JavaScript — the main UI deliberately doesn't use it  
- Installing PyInstaller or other legacy bundlers  

---

## Quick reference card

| I want to… | Do this |
|------------|---------|
| Package my app | Dashboard → 1-CLICK BUILD |
| Design by components | `/?view=editor` → MANIFEST GRAPH |
| Run a packaged app | Ask IT to use `utah_run.exe.bat` or CLI `run` |
| Watch live build logs | Open WS Observer (optional, for power users) |

---

## Getting help

- [FAQ](../faq.md)  
- [Glossary](../glossary.md)  
- **App owners:** [For App Owners](../for-app-owners/README.md)  

---

## Tips for a smooth experience

1. **Don't close the terminal** while the server is running.  
2. **One build at a time** — wait for success before starting another.  
3. **Same Wi‑Fi not required** — everything runs on your computer (localhost).  
4. **Bookmark** `http://127.0.0.1:8765` during your session.
