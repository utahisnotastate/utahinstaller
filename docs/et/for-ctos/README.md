# UtahInstaller CTO-dele

**Kellele:** CTO-d, VP Engineering, arhitektid  
**Aeg:** 25 minutit

---

## Otsuse kokkuvõte

UtahInstaller asendab monoliitse binaarse pakkimise **topoloogiliste manifestidega**. Võimaldab:

1. Väiksemaid uuenduskoormusi  
2. Auditeeritavaid juurutusi  
3. Valikulist eneseparandust (Pro)  
4. Madalat integratsioonihõõrdumist (null-JS GUI)

**Ei asenda** Kubernetesit ega mobiilirakenduste poode. Sobib **laua- ja servaseadmete** Pythonile.

---

## Strateegiline sobivus

| Kontekst | Sobivus |
|----------|---------|
| Pythoni töölauautiilid | Kõrge |
| Riistvara + Python | Kõrge |
| Serva ML | Keskmine–kõrge |
| Puhas SaaS | Madal |

---

## 30-päeva hindamisplaan

**Nädal 1:** Community paigaldus, oma rakenduse manifest, puhas VM.  
**Nädal 2:** GUI sisevõrgus, CI integratsioon, FluxRelay logidesse.  
**Nädal 3–4 (Pro):** Golden Master, Lazarus piloot, Formon pläkk.

---

## Community vs Pro

| Võimekus | Community | Pro |
|----------|-----------|-----|
| Manifest + GUI | ✅ | ✅ |
| Lazarus | ❌ | ✅ |
| Formon OTA | ❌ | ✅ |
| Litsents | $0 | Kaubanduslik |

---

## Riskid

| Risk | Leevendus |
|------|-----------|
| Pythoni versiooni lahknevus | Testmaatriks |
| CDN katkestus | Kohalik Lazarus vahemälu |
| Üle lubamise müügis | Kasuta «eneseparandav», mitte «kokkuvõimatu» |

Edasi: [Arendajatele](../for-developers/README.md) · [Ettevõttele](../for-enterprise/README.md)
