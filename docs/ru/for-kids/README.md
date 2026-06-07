# UtahInstaller для детей

**Возраст:** около 8–14 (с взрослым) · **Время:** 15 мин

---

## Что мы делаем?

Представь робота из LEGO. UtahInstaller пишет **рецепт** (манифест), чтобы друг мог запустить ту же программу у себя.

1. Пишешь маленькую программу на Python.  
2. UtahInstaller делает рецепт.  
3. Крошечный помощник читает рецепт и запускает приложение.

---

## Урок 1: Привет

```powershell
cd c:\code\UtahInstaller
py -m pip install -e ".[dev]"
py examples\demo_app\main.py
```

Увидишь: `Manifested: Hello, UtahInstaller!`

---

## Урок 2: Рецепт

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
py -m utahinstaller.cli run dist\app.manifest
```

Ищи: `"status": "transmuted"`.

---

## Урок 3: Веб-сборщик

```powershell
py -m utahinstaller.cli serve
```

Открой **http://127.0.0.1:8765** → **[1-CLICK: MANIFEST BUILD]**.

---

## Урок 4: Редактор узлов

**http://127.0.0.1:8765/?view=editor**

1. **Slot 1** → **Entry Point**  
2. **Slot 2** → **Sensor**  
3. Галочка **1 → 2**  
4. **MANIFEST GRAPH**

[Глоссарий](../glossary.md) · Далее: [Для всех](../for-everyone/README.md)
