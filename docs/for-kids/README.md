# UtahInstaller for Kids

**Ages:** about 8–14 (with a parent, teacher, or older sibling helping)  
**Time:** 15 minutes  
**You need:** A computer with Python installed

---

## What are we doing?

Imagine you built a robot out of LEGO. You want to give the instructions to a friend so *they* can build the same robot at home.

**UtahInstaller** does that for computer programs:

1. You write a small Python program (the robot).
2. UtahInstaller writes a **recipe card** (the manifest) that lists every piece.
3. A tiny **helper program** reads the recipe and runs your app on another computer.

No magic wands — just very organized instructions.

---

## Tutorial 1: Say hello to the computer

### Step 1 — Open a terminal

Ask your grown-up to open **Terminal** (Mac/Linux) or **PowerShell** (Windows).

### Step 2 — Go to the project folder

```powershell
cd c:\code\UtahInstaller
```

(Your path might be different — that's OK.)

### Step 3 — Install UtahInstaller

```powershell
py -m pip install -e ".[dev]"
```

Wait until it finishes. Lots of text is normal.

### Step 4 — Run the demo app the normal way

```powershell
py examples\demo_app\main.py
```

You should see something like:

```
Manifested: Hello, UtahInstaller!
```

**You just ran a real program.** High five.

---

## Tutorial 2: Turn your app into a “recipe card”

Now we use UtahInstaller to package the demo app.

### Step 1 — Build the manifest

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
```

### Step 2 — Read the result

You'll see JSON text. Look for:

- `"status": "transmuted"` — it worked!
- `"nodes": 2` — two pieces in your recipe (main + utils)

### Step 3 — Run the app from the recipe

```powershell
py -m utahinstaller.cli run dist\app.manifest
```

Same hello message — but this time the **tiny helper** loaded your app from the manifest file.

**Cool fact:** The helper is much smaller than copying your whole Python folder.

---

## Tutorial 3: Use the clicky web builder (no typing commands)

### Step 1 — Start the builder

```powershell
py -m utahinstaller.cli serve
```

### Step 2 — Open your browser

Go to: **http://127.0.0.1:8765**

### Step 3 — Click the big button

1. Leave **Entry Point** as `main.py` (ask your helper to set the source folder if needed).
2. Click **[1-CLICK: MANIFEST BUILD]**.
3. Wait for **Reality Manifested**.

That's it. The website has **zero JavaScript** on the main page — it's all HTML and CSS tricks, like flipping light switches.

---

## Tutorial 4: Build a robot map (Node Editor)

Think of this like a flowchart for your robot's brain.

### Step 1 — Open the Node Editor

In your browser: **http://127.0.0.1:8765/?view=editor**

### Step 2 — Place two blocks

1. Click **Slot 1** on the canvas.
2. In the palette, click **Entry Point** — it appears in the slot.
3. Click **Slot 2**.
4. Click **Sensor** in the palette.

### Step 3 — Connect them

With Slot 2 focused, check the box **1 → 2** (Slot 1 feeds into Slot 2).

### Step 4 — Manifest the graph

Click **MANIFEST GRAPH**. You made a logic map without writing a single line of Python.

---

## Word bank

| Word | Kid-friendly meaning |
|------|----------------------|
| **Manifest** | Recipe card for your program |
| **Node** | One step or piece in the recipe |
| **Transmute** | Turn code into a recipe card |
| **Entry point** | Where the program starts — like page 1 |
| **Slot** | A parking space for a component on the canvas |

More words: [Glossary](../glossary.md)

---

## Challenges (optional)

### Bronze
Change the demo app to print your name instead of `UtahInstaller`, then rebuild and run the manifest.

### Silver
Place **Entry**, **Sensor**, and **Actuator** in three slots and connect them in order.

### Gold
Open the WS Observer at **http://127.0.0.1:8765/static/observer.html**, click **Connect**, then run a build and watch messages appear live.

---

## When something goes wrong

| Problem | What to try |
|---------|-------------|
| `Python was not found` | Ask your grown-up to install Python from python.org |
| `pip` doesn't work | Use `py -m pip` instead |
| Build says file not found | Check spelling of `main.py` |
| Browser page won't load | Make sure `utah-install serve` is still running |

---

## What's next?

- **Grown-ups who don't code:** [For Everyone](../for-everyone/README.md)  
- **If you like coding:** [For Developers](../for-developers/README.md)  

You built something real today. That's engineer energy.
