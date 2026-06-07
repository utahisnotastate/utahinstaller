# UtahInstaller rakenduse omanikele

**Kellele:** Asutajad, tootejuhid, operaatorid  
**Aeg:** 20 minutit

---

## Kokkuvõte

UtahInstaller on viis, kuidas meeskond **toimetab** Pythoni toote kasutajate seadmetesse:

- **Kiiremad uuendused** (väikesed pläkid)  
- **Vähem tugipileteid** (Pro: Lazarus)  
- **Visuaalne ehitaja** mitte-inseneritele  

---

## Mida see lahendab?

| Vana maailm | UtahInstalleriga |
|-------------|------------------|
| 400 MB uuesti allalaadimine | 2 KB pläkk |
| Krahh → logid → ootamine | Lazarus parandab automaatselt |
| Ainult arendajad ehitavad | PM-id kasutavad GUI-d |

---

## Õpetus 1: Esimene väljalase

**Nädal 0:** UtahInstaller CI-s, sisenemispunkt dokumenteeritud, Community vs Pro otsus.

**Nädal 1:** `app.manifest` + käivitaja, QA puhtal masinal, changelog `v1.0.0`.

| Ülesanne | Vastutaja |
|----------|-----------|
| Käivitaja töötab | QA |
| Versioon märgitud | Sina |
| Tagasipööramise plaan | Eng |

---

## Õpetus 2: Uuenduste planeerimine (Formon OTA)

| Tüüp | Millal |
|------|--------|
| Formon pläkk | Ühe mooduli parandus |
| Täismanifest | Suur ümberkorraldus |
| `.utah` ühe failina | Lihtne levitamine |

Kliendile kirjuta tulemustest, mitte sisemistest sõlme ID-dest.

---

## Community vs Pro

| Vajadus | Community | Pro |
|---------|-----------|-----|
| Pakendamine | ✅ | ✅ |
| Eneseparandus | ❌ | ✅ Lazarus |
| OTA pläkid | ❌ | ✅ Formon |

Kui krahh maksab raha öösel, kaalu Pro-d.

Edasi: [CTO-dele](../for-ctos/README.md) · [Ettevõttele](../for-enterprise/README.md) · [KKK](../faq.md)
