# UtahInstaller для корпоративных клиентов

**Для кого:** SRE, поддержка, IT клиента (Pro) · **Время:** 35 мин

---

## Возможности Pro

| Функция | Ценность |
|---------|----------|
| **Lazarus** | Чинит узлы по Golden Master |
| **Formon OTA** | Патчи размером в КБ |
| **Golden Master** | Эталон на CDN |
| **FluxRelay** | События сборки в SIEM |

---

## Golden Master

```bash
utah-install build . -e main.py -o release/production
```

Опубликуйте: `https://cdn.company.com/product/v1.4.0/app.manifest`  
Сохраните SHA256 в `lazarus.json`. Не перезаписывайте старые URL версий.

---

## Клиент Lazarus

```json
{
    "enabled": true,
    "golden_url": "https://cdn.company.com/product/v1.4.0/app.manifest",
    "checksum": "sha256_hex",
    "poll_interval": 5.0,
    "max_repair_attempts": 3
}
```

Запуск: `utah-install run dist/app.manifest --lazarus-config dist/lazarus.json`

---

## Formon OTA

```bash
utah-install patch v1.4.0/app.manifest --golden v1.4.1/app.manifest
utah-install patch dist/app.manifest --apply update.formon
```

Поддержка L1 → L3: наличие манифеста, SHA256, метаданные патчей.

[Для CTO](../for-ctos/README.md) · [FAQ](../faq.md)
