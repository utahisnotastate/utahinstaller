# Frequently Asked Questions

## General

### Do I need to know Python?

- **Non-technical users:** No. Use the web GUI ([For Everyone](for-everyone/README.md)).
- **Developers:** Yes. UtahInstaller packages Python applications.

### Does UtahInstaller replace PyInstaller?

It offers a different approach: **manifest graphs** instead of large binary bundles. Many teams use UtahInstaller for apps where fast OTA updates and self-healing matter more than a single opaque `.exe`.

### Is it free?

The **Community** edition is open source (MIT). **Pro** features (Lazarus, Formon OTA) are aimed at enterprise clients.

---

## Building & running

### What is an “entry point”?

The main file that starts your program — usually `main.py`. UtahInstaller needs to know which file to treat as the front door.

### What files do I get after a build?

Typically:

- `app.manifest` — the logic map  
- `utah_run.exe.bat` (Windows) or `utah_run.sh` (Linux/macOS) — launcher script  

### The build failed. What now?

1. Check that your entry point file exists and has no typos.  
2. Open the build log in the GUI sidebar or run the CLI again to see the error.  
3. Developers: see [Troubleshooting](for-developers/README.md#troubleshooting).

---

## Editions & enterprise

### What does Lazarus actually do?

If your app crashes because a manifest node was corrupted or outdated, Lazarus fetches the Golden Master and repairs the bad node — often before the user notices. See [For Enterprise](for-enterprise/README.md).

### Can I update apps without reinstalling everything?

Yes, with **Formon OTA** (Pro). You ship small patches that change only the nodes that need updating.

---

## UI

### Why does the main builder have no JavaScript?

The primary UI uses **Utah-Flux**: HTML forms and CSS state logic. That keeps the interface simple and resilient. Developers who want live logs can use the optional [WS Observer](../ui/observer.html).

### What is the Node Editor for?

It lets you **draw** your system as components (sensors, GPUs, entry points) and generate a manifest from that layout — useful for hardware-adjacent or modular apps.
