# UtahInstaller для разработчиков

**Для кого:** Инженеры, DevOps · **Требования:** Python 3.10+

---

## Архитектура

Исходники → **Transmuter** → манифест + обёртка → **UtahRuntime** → опционально **Lazarus**.

---

## Установка и сборка

```bash
pip install -e ".[dev]"
utah-install build examples/demo_app -e main.py -o dist --hook gpu --hook platform
utah-install run dist/app.manifest
```

---

## CLI

```bash
utah-install build [SOURCE] -e main.py -o dist --onefile --snapshot
utah-install run dist/app.manifest --lazarus URL --lazarus-config ./lazarus.json
utah-install patch dist/app.manifest --golden golden.manifest --apply patch.formon
utah-install serve --port 8765
```

---

## API

| Метод | Путь |
|-------|------|
| POST | `/manifest` — JSON-сборка |
| POST | `/manifest/build` — форма |
| POST | `/manifest/graph` — редактор |
| WS | `/ws/flux` |

---

## Устранение неполадок

| Симптом | Решение |
|---------|---------|
| Entry point not found | Проверьте `-e` |
| Циклические зависимости | Рефакторинг import |
| multipart | `pip install python-multipart` |

`pytest -v` · [Для CTO](../for-ctos/README.md) · [Enterprise](../for-enterprise/README.md)
