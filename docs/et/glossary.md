# Sõnastik

| Termin | Selgitus |
|--------|----------|
| **Manifest** | Kompaktne fail, mis kirjeldab rakendust loogika osade ja seoste loendina. |
| **Topoloogiline graaf / DAG** | Osade kaart, kus nooled näitavad sõltuvusi. Tsükleid pole. |
| **Transmute / transmutatsioon** | Lähtekoodi muutmine manifestiks. |
| **Runtime stub** | Väike programm (~50 KB), mis laeb manifesti ja rakenduse mällu. |
| **Sõlm (node)** | Üks loogika tükk graafis (tavaliselt üks Pythoni moodul). |
| **Sisenemispunkt** | Fail, kust rakendus käivitub (tavaliselt `main.py`). |
| **Hook** | Automaatne kontroll ehituse ajal (nt GPU olemasolu). |
| **Kinetic snapshot** | Salvestatud rakenduse olek jätkamiseks. |
| **Golden Master** | Ametlik usaldusväärne manifest serveris. |
| **Lazarus** | Pro: taustprotsess, mis parandab sõlmed Golden Masteri abil. |
| **Formon injection** | Pro: väike OTA-pläkk üksikutele sõlmedele. |
| **Utah-Flux** | CSS-põhine kasutajaliides ilma JavaScriptita. |
| **FluxRelay** | Serveripoolne WebSocket ehitussündmuste edastamiseks. |
| **Sõlmede redaktor** | Visuaalne komponentide paigutus ja ühendamine. |
| **Community** | Tasuta avatud lähtekood. |
| **Pro / Enterprise** | Tasuline Lazarus ja Formon OTA. |
