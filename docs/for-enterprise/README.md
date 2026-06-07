# UtahInstaller for Enterprise Clients

**For:** Enterprise operators, SREs, support engineers, and client-side IT deploying Pro features  
**Time:** 35 minutes  
**Prerequisites:** Completed at least one Community build; Pro license (Lazarus + Formon)

---

## What you get in Enterprise / Pro

| Feature | Business value | Module |
|---------|----------------|--------|
| **Lazarus Daemon** | Auto-repair corrupted manifest nodes from Golden Master | `pro/lazarus_daemon.py` |
| **Formon OTA** | Ship KB-scale patches instead of full reinstalls | `pro/formon.py` |
| **Golden Master** | Single source of truth for production manifests | Hosted by you |
| **FluxRelay** | Audit build events in your SIEM | `controller/flux_relay.py` |

---

## Enterprise architecture

```
                    ┌─────────────────────┐
                    │  Golden Master CDN   │
                    │  (your HTTPS host)   │
                    └──────────┬──────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         ▼                     ▼                     ▼
   ┌───────────┐         ┌───────────┐         ┌───────────┐
   │ Device A  │         │ Device B  │         │ Device C  │
   │ Lazarus ◄─┼─ heal ──┼─ Lazarus  │         │ Lazarus   │
   │ Runtime   │         │ Runtime   │         │ Runtime   │
   └───────────┘         └───────────┘         └───────────┘
         ▲                     ▲                     ▲
         └──────────────── Formon OTA patch ───────┘
                           (your release server)
```

---

## Tutorial 1: Golden Master setup

### Step 1 — Produce the authoritative manifest

```bash
utah-install build . -e main.py -o release/production --hook platform --hook gpu
```

### Step 2 — Publish to your CDN

Upload `release/production/app.manifest` to:

```
https://cdn.yourcompany.com/products/acme/v1.4.0/app.manifest
```

### Step 3 — Compute checksum (recommended)

```bash
# Linux/macOS
shasum -a 256 app.manifest

# Windows PowerShell
Get-FileHash app.manifest -Algorithm SHA256
```

Record the hex digest for `lazarus.json`.

### Step 4 — Version pinning

Store manifests per release:

```
/products/acme/v1.4.0/app.manifest
/products/acme/v1.4.1/app.manifest
```

Never overwrite an existing version URL — Lazarus clients may depend on it.

---

## Tutorial 2: Lazarus client configuration

### Option A — `lazarus.json` beside manifest (recommended for fleets)

Create `dist/lazarus.json`:

```json
{
    "enabled": true,
    "golden_url": "https://cdn.yourcompany.com/products/acme/v1.4.0/app.manifest",
    "checksum": "abc123...your_sha256_hex",
    "poll_interval": 5.0,
    "max_repair_attempts": 3
}
```

Deploy alongside `app.manifest` on each device.

### Option B — CLI flag (ad-hoc / debugging)

```bash
utah-install run dist/app.manifest \
  --lazarus https://cdn.yourcompany.com/products/acme/v1.4.0/app.manifest
```

### Option C — Explicit config path

```bash
utah-install run dist/app.manifest --lazarus-config /etc/acme/lazarus.json
```

### What Lazarus does at runtime

1. **Background poll** — compares local manifest hash to Golden Master (every `poll_interval` seconds).  
2. **On crash** — infers affected node from traceback, fetches Golden Master, repairs node, retries (up to `max_repair_attempts`).  
3. **Offline** — uses cached Golden Master in `.lazarus_cache/golden.manifest`.

### Fleet deployment checklist

| Step | Action |
|------|--------|
| 1 | Push `app.manifest` + `lazarus.json` + launcher to device |
| 2 | Verify HTTPS egress to Golden Master URL |
| 3 | Confirm checksum matches published manifest |
| 4 | Simulate corruption (see Tutorial 4) |
| 5 | Log Lazarus repair events in your agent |

---

## Tutorial 3: Formon OTA release workflow

### Step 1 — Build new golden manifest (v1.4.1)

```bash
utah-install build . -e main.py -o release/v1.4.1
```

### Step 2 — Generate patch bundle against v1.4.0

```bash
utah-install patch release/v1.4.0/app.manifest \
  --golden release/v1.4.1/app.manifest
```

Output: `release/v1.4.0/app.formon` (or similar path).

### Step 3 — Publish patch to OTA server

```
https://ota.yourcompany.com/acme/patches/v1.4.0-to-v1.4.1.formon
```

### Step 4 — Apply on device

```bash
utah-install patch dist/app.manifest --apply /path/to/update.formon
```

Or integrate apply step into your device management agent.

### Release cadence recommendation

| Change scope | Delivery |
|--------------|----------|
| Single module bugfix | Formon only |
| New dependency | Full manifest + optional Lazarus sync |
| Breaking schema change | Full manifest + forced restart + comms |

---

## Tutorial 4: Validation & DR drills

### Drill 1 — Corrupted manifest recovery

```bash
# Backup first
cp dist/app.manifest dist/app.manifest.bak

# Corrupt file (test only)
echo "corrupt" >> dist/app.manifest

# Run with Lazarus — should repair or use cache
utah-install run dist/app.manifest --lazarus-config dist/lazarus.json
```

**Pass criteria:** App starts; repair logged; manifest hash matches Golden Master after heal.

### Drill 2 — CDN unavailable

1. Block `cdn.yourcompany.com` in firewall.  
2. Run app — should use `.lazarus_cache/golden.manifest`.  
3. Restore connectivity — next poll syncs.

### Drill 3 — OTA rollback

1. Keep `v1.4.0` Golden Master URL live.  
2. Apply forward patch to v1.4.1.  
3. Re-apply reverse patch or redeploy v1.4.0 manifest.  
4. Document time-to-rollback for SLA report.

---

## Tutorial 5: Monitoring with FluxRelay

### Connect observer

Open `http://<build-server>:8765/static/observer.html` → **Connect**.

### Wire to your pipeline

WebSocket endpoint: `ws://<build-server>:8765/ws/flux`

Events:

| Event | Use |
|-------|-----|
| `build_start` | CI dashboard marker |
| `build_complete` | Trigger artifact promotion |
| `build_error` | PagerDuty alert |
| `graph_build_complete` | Node editor audit trail |

### SIEM field mapping (example)

```json
{
  "event": "build_complete",
  "result.nodes": 12,
  "result.platform": "windows",
  "source": "utahinstaller.flux_relay"
}
```

---

## Support runbook (L1 → L3)

### L1 — User says “app won’t start”

1. Ask user to run launcher (`utah_run.exe.bat`).  
2. Collect `dist/` folder listing — is `app.manifest` present?  
3. Check `lazarus.json` — is `enabled` true? Is URL reachable?  
4. Escalate if manifest size is 0 bytes or obviously truncated.

### L2 — Repeated crashes after repair

1. Compare local manifest SHA256 to Golden Master.  
2. Check `max_repair_attempts` not exhausted (logs).  
3. Push fresh manifest + clear `.lazarus_cache/`.  
4. If patch-related, verify Formon bundle version matches device baseline.

### L3 — Engineering escalation

1. Inspect node metadata for `lazarus_repaired` / `formon_patch` timestamps.  
2. Reproduce with `utah-install run` and `PYTHONLOGGING=DEBUG`.  
3. File defect with traceback + manifest versions (not full manifest if sensitive).

---

## SLA language (customer-facing templates)

**Patch delivery:**

> Critical Formon patches within 4 business hours of root-cause confirmation. Full manifest refreshes within 24 hours.

**Availability:**

> Golden Master endpoints maintain 99.9% monthly uptime. Clients degrade gracefully to cached manifests.

**Support:**

> Lazarus auto-repair covers manifest corruption and version drift for covered releases. Application logic defects follow standard defect SLAs.

Adjust numbers to your contract.

---

## Security requirements checklist

| Requirement | Implementation |
|-------------|----------------|
| TLS 1.2+ for Golden Master | CDN / load balancer config |
| Manifest integrity | SHA256 in `lazarus.json` |
| Patch authenticity | Sign `.formon` bundles (extend in your pipeline) |
| Least privilege on device | Launcher runs as standard user where possible |
| Audit logging | FluxRelay + Lazarus repair log shipping |
| Secret exclusion | No API keys in manifest nodes |

---

## Onboarding timeline (enterprise client)

| Week | Milestone |
|------|-----------|
| 1 | Community build in staging; GUI training for ops |
| 2 | Golden Master hosted; 5-device Lazarus pilot |
| 3 | First Formon OTA to pilot fleet |
| 4 | FluxRelay integrated; support runbook certified |
| 5+ | Production rollout by region / segment |

---

## Account team contacts (template)

| Role | Responsibility |
|------|----------------|
| Customer Success | Onboarding, training schedule |
| Solutions Architect | Golden Master + CDN design |
| Support Lead | Runbook + escalation |
| Your IT | Device agent integration |

---

## Related documentation

- Executive evaluation: [For CTOs](../for-ctos/README.md)  
- Engineering reference: [For Developers](../for-developers/README.md)  
- Product releases: [For App Owners](../for-app-owners/README.md)  
- [Glossary](../glossary.md) · [FAQ](../faq.md)
