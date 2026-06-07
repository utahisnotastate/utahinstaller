# UtahInstaller yritysasiakkaille

**Kenelle:** SRE, tuki, asiakkaan IT (Pro) · **Aika:** 35 min

---

## Pro-ominaisuudet

| Ominaisuus | Arvo |
|------------|------|
| **Lazarus** | Korjaa solmut Golden Masterista |
| **Formon OTA** | KB-kokoiset korjaukset |
| **Golden Master** | Totuuden lähde CDN:llä |
| **FluxRelay** | Build-tapahtumat SIEM:iin |

---

## Golden Master

```bash
utah-install build . -e main.py -o release/production
```

Julkaise: `https://cdn.yritys.com/tuote/v1.4.0/app.manifest`  
Tallenna SHA256 `lazarus.json`-tiedostoon.

---

## Lazarus-asiakas

```json
{
    "enabled": true,
    "golden_url": "https://cdn.yritys.com/tuote/v1.4.0/app.manifest",
    "checksum": "sha256_hex",
    "poll_interval": 5.0
}
```

---

## Formon OTA

```bash
utah-install patch old/app.manifest --golden new/app.manifest
utah-install patch dist/app.manifest --apply update.formon
```

Tuki L1: manifest olemassa? L2: SHA256-tarkistus. L3: metadatan analyysi.

[CTO:lle](../for-ctos/README.md) · [UKK](../faq.md)
