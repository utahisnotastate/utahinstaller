# Usein kysytyt kysymykset

## Yleistä

### Tarvitsenko Python-osaamista?

- **Ei-tekniset:** Ei. Käytä verkkokäyttöliittymää ([Kaikille](for-everyone/README.md)).
- **Kehittäjät:** Kyllä.

### Korvaako UtahInstaller PyInstallerin?

Se tarjoaa **manifestigraafit** suurten binääripakettien sijaan. Sopii OTA-päivityksiin ja itsekorjaukseen.

### Onko ilmainen?

**Community** on avointa lähdekoodia (MIT). **Pro** on yrityksille.

---

## Build ja ajo

### Mikä on entry point?

Pääkäynnistystiedosto — yleensä `main.py`.

### Mitä tiedostoja syntyy?

- `app.manifest` — logiikkakartta  
- `utah_run.exe.bat` tai `utah_run.sh` — käynnistin  

### Build epäonnistui?

1. Tarkista entry point.  
2. Katso build-loki.  
3. Kehittäjät: [Vianetsintä](for-developers/README.md#vianetsintä).

---

## Versiot

### Mitä Lazarus tekee?

Palauttaa vioittuneet solmut Golden Masterista.

### Voinko päivittää ilman täysasennusta?

Kyllä, **Formon OTA** (Pro).

---

## Käyttöliittymä

### Miksi ei JavaScriptiä?

Pääkäyttöliittymä käyttää **Utah-Flux** HTML-lomakkeita ja CSS:ää.

### Mihin solmu-editori on?

Visuaaliseen järjestelmän suunnitteluun (anturit, GPU jne.).
