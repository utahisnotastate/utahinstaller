# UtahInstaller ettevõtte klientidele

**Kellele:** SRE, tugi, kliendi IT (Pro)  
**Aeg:** 35 minutit

---

## Enterprise / Pro võimalused

| Funktsioon | Väärtus |
|------------|---------|
| **Lazarus** | Parandab sõlmed Golden Masterist |
| **Formon OTA** | KB-skaala pläkid |
| **Golden Master** | Tõe allikas serveris |
| **FluxRelay** | Ehitussündmused SIEM-is |

---

## Õpetus 1: Golden Master

```bash
utah-install build . -e main.py -o release/production --hook platform --hook gpu
```

Laadi üles: `https://cdn.sinufirma.com/toode/v1.4.0/app.manifest`

Arvuta SHA256 ja salvesta `lazarus.json`-i. Ära kirjuta üle vana versiooni URL-i.

---

## Õpetus 2: Lazarus klient

`dist/lazarus.json`:

```json
{
    "enabled": true,
    "golden_url": "https://cdn.sinufirma.com/toode/v1.4.0/app.manifest",
    "checksum": "sha256_hex",
    "poll_interval": 5.0,
    "max_repair_attempts": 3
}
```

Käivitus: `utah-install run dist/app.manifest --lazarus-config dist/lazarus.json`

---

## Õpetus 3: Formon OTA

```bash
utah-install patch v1.4.0/app.manifest --golden v1.4.1/app.manifest
utah-install patch dist/app.manifest --apply update.formon
```

---

## Tugi (L1 → L3)

**L1:** Kas `app.manifest` on olemas? Kas Lazarus URL töötab?  
**L2:** Võrdle SHA256 Golden Masteriga.  
**L3:** Inspekteeri `lazarus_repaired` / `formon_patch` metadatasid.

Edasi: [CTO-dele](../for-ctos/README.md) · [Arendajatele](../for-developers/README.md) · [KKK](../faq.md)
