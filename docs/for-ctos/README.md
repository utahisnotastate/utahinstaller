# UtahInstaller for CTOs

**For:** CTOs, VPs of Engineering, architects, and technical decision-makers  
**Time:** 25 minutes  
**Goal:** Evaluate fit, risk, TCO, and build vs buy for your organization

---

## Decision summary

UtahInstaller is a **Python deployment framework** that replaces monolithic binary bundling with **topological manifests** — machine-readable graphs of application logic. That architectural shift enables:

1. **Smaller update payloads** (node-level patches vs full reinstalls)  
2. **Auditable deployments** (manifests are structured, diffable artifacts)  
3. **Optional self-healing** (Pro: Lazarus daemon + Golden Master)  
4. **Lower integration friction** (zero-JS GUI for operators and PMs)

It is **not** a general substitute for container orchestration (Kubernetes) or mobile app stores. It excels at **desktop / edge / device-adjacent Python** distribution.

---

## Strategic fit matrix

| Your context | Fit | Notes |
|--------------|-----|-------|
| Python desktop utilities | **High** | Core use case |
| Hardware + Python control apps | **High** | Node Editor maps sensors/actuators |
| ML inference on edge devices | **Medium–High** | GPU/NPU hooks; weights via kinetic snapshots |
| Pure SaaS (browser-only) | **Low** | Use containers + CDN instead |
| Mobile (iOS/Android native) | **Low** | Not target platform |
| Regulated audit trails | **Medium–High** | Manifest diffing aids compliance |

---

## Architecture at executive level

```mermaid
flowchart LR
    subgraph Build["Build time"]
        SRC[Python source] --> TR[Transmuter]
        TR --> MAN[app.manifest]
        TR --> WRAP[OS wrapper]
    end

    subgraph Run["Run time"]
        MAN --> RT[Runtime stub ~50KB]
        RT --> APP[Application logic]
        GM[Golden Master] -.->|Pro: Lazarus| MAN
        PATCH[Formon OTA] -.->|Pro| MAN
    end

    subgraph Ops["Operations"]
        GUI[1-Click GUI]
        RELAY[FluxRelay WS]
        GUI --> TR
        TR --> RELAY
    end
```

**Key insight:** The heavy lifting moves from **install time** (copying blobs) to **describe time** (building an accurate graph once, then patching nodes surgically).

---

## Tutorial 1: 30-day evaluation plan

### Phase 1 — Week 1: Technical validation

| Day | Activity | Success criteria |
|-----|----------|------------------|
| 1–2 | Install Community edition on engineer laptops | `pytest` green, demo build runs |
| 3–4 | Build **your** app manifest | Parity with current PyInstaller/cx_Freeze output |
| 5 | Runtime test on clean VM | No dev dependencies required |

**Deliverable:** One-page engineer report: build time, artifact size, startup time.

### Phase 2 — Week 2: Operational validation

| Day | Activity | Success criteria |
|-----|----------|------------------|
| 1–2 | Deploy GUI builder to internal network | PM can trigger build unassisted |
| 3–4 | Integrate manifest build into CI | Artifact published per commit/tag |
| 5 | FluxRelay → log aggregator spike | Build events visible in ops dashboard |

**Deliverable:** Runbook draft for release engineering.

### Phase 3 — Week 3–4: Pro pilot (optional)

| Activity | Success criteria |
|----------|------------------|
| Host Golden Master on internal CDN | HTTPS + checksum validation |
| Enable Lazarus on 10% of beta machines | Measurable crash recovery |
| Ship one Formon patch to beta | No full reinstall required |

**Deliverable:** TCO worksheet (see below).

---

## Community vs Pro — procurement view

| Capability | Community (MIT) | Pro / Enterprise |
|------------|-----------------|------------------|
| License cost | $0 | Commercial (your pricing model) |
| Manifest engine | ✅ | ✅ |
| GUI + Node Editor | ✅ | ✅ |
| Lazarus self-healing | ❌ | ✅ |
| Formon OTA | ❌ | ✅ |
| Golden Master workflow | ❌ | ✅ |
| Priority support | Community | Contractual |
| SLA | Best effort | Negotiable |

**When Pro pays for itself:**

- Support ticket cost × reduced crash rate > license fee  
- Downtime cost on edge devices × faster OTA > license fee  
- Engineering hours saved on full redeploys > license fee  

---

## TCO worksheet (template)

| Line item | Legacy bundler | UtahInstaller Community | UtahInstaller Pro |
|-----------|----------------|-------------------------|-------------------|
| Avg update size | 150 MB | 150 MB initial / 5 KB patch | 5 KB patch (Formon) |
| Build time (CI) | 8 min | 2 min (measured on demo) | 2 min |
| Crash → fix cycle | 3 days (reinstall) | 3 days | Hours (Lazarus + OTA) |
| Operator training | CLI-only | GUI + CLI | GUI + CLI + runbooks |
| License | $0 | $0 | $____ / year |

Fill in your numbers in a spreadsheet; the patch-size delta is usually the dominant long-term savings.

---

## Risk register

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Python version mismatch on target | Medium | High | Pin version in platform hook metadata; test matrix |
| Golden Master CDN outage | Low | High | Local cache (built into Lazarus); fallback policy |
| Manifest corruption on disk | Low | Medium | Lazarus repair; checksum on Golden Master |
| Team unfamiliar with graph model | Medium | Low | Training + [For Developers](../for-developers/README.md) |
| Over-promising “uncrashable” to sales | Medium | High | Use “self-healing” language; define SLA scope |

---

## Security & compliance talking points

| Topic | Position |
|-------|----------|
| **Supply chain** | Manifests are inspectable; Golden Master checksum optional |
| **Secrets in manifests** | Do not embed credentials in source nodes; inject at runtime |
| **Network egress** | Lazarus fetches Golden Master over HTTPS; define allowlist |
| **SBOM alignment** | Node list maps to modules — export for SBOM tooling |
| **Data residency** | Golden Master hosting is under your control |

---

## Team enablement map

| Role | Primary doc | Training time |
|------|-------------|---------------|
| Engineers | [For Developers](../for-developers/README.md) | 2 hours |
| PM / App owner | [For App Owners](../for-app-owners/README.md) | 1 hour |
| Support / Ops | [For Enterprise](../for-enterprise/README.md) | 2 hours |
| Operators (non-technical) | [For Everyone](../for-everyone/README.md) | 30 min |

---

## Build vs buy framing

**Build (extend Community):** You have strong Python platform team, only need packaging, willing to own Lazarus-equivalent ops yourself.

**Buy (Pro):** Edge deployments, support costs are material, you need OTA + self-healing with vendor runbooks.

**Hybrid:** Community in dev/staging; Pro in production edge fleet.

---

## Questions to ask vendors (if evaluating UtahInstaller Pro commercially)

1. What is the SLA for Golden Master availability?  
2. How are Formon patches signed?  
3. Maximum fleet size per Golden Master endpoint?  
4. Telemetry opt-in / opt-out for Lazarus repair events?  
5. Exit strategy — can you export plain manifests and run Community-only?  

---

## Recommended decision outcomes

| Outcome | When |
|---------|------|
| **Adopt Community** | Internal tools, tolerant users, strong eng team |
| **Adopt Pro** | Paid product, edge hardware, support cost sensitivity |
| **Defer** | Pure web SaaS, no Python on device |
| **Pilot Pro** | Any regulated industry with OTA requirements |

---

## Next steps

- Engineering deep dive: [For Developers](../for-developers/README.md)  
- Enterprise rollout: [For Enterprise](../for-enterprise/README.md)  
- Product release planning: [For App Owners](../for-app-owners/README.md)  
- [FAQ](../faq.md)
