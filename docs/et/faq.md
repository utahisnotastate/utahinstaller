# Korduma kippuvad küsimused

## Üldine

### Kas pean oskama Pythonit?

- **Mitte-tehnilised kasutajad:** Ei. Kasuta veebiliidest ([Kõigile](for-everyone/README.md)).
- **Arendajad:** Jah.

### Kas UtahInstaller asendab PyInstallerit?

See pakub **manifesti graafe** suurte binaarsete pakkide asemel. Sobib hästi OTA uuenduste ja eneseparanduse jaoks.

### Kas see on tasuta?

**Community** on avatud lähtekood (MIT). **Pro** on ettevõtetele.

---

## Ehitamine ja käivitamine

### Mis on «sisenemispunkt»?

Peamine käivitusfail — tavaliselt `main.py`.

### Millised failid tekivad?

- `app.manifest` — loogika kaart  
- `utah_run.exe.bat` või `utah_run.sh` — käivitaja  

### Ehitus ebaõnnestus?

1. Kontrolli sisenemispunkti nime.  
2. Vaata ehituslogi.  
3. Arendajad: [Tõrkeotsing](for-developers/README.md#tõrkeotsing).

---

## Väljaanded

### Mida Lazarus teeb?

Taastab rikutud sõlmed Golden Masterist — sageli enne, kui kasutaja märkab.

### Kas saan uuendada ilma täisinstallita?

Jah, **Formon OTA** (Pro) abil.

---

## Kasutajaliides

### Miks pole JavaScripti?

Põhiliides kasutab **Utah-Flux** HTML-vorme ja CSS-i.

### Mis on sõlmede redaktor?

Visuaalne süsteemi koostamine komponentidest (andurid, GPU jne).
