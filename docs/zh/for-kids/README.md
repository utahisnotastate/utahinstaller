# UtahInstaller 儿童指南

**年龄：** 约 8–14 岁（需家长或老师陪同）  
**时间：** 15 分钟

---

## 我们要做什么？

想象你用乐高搭了一个机器人。UtahInstaller 会写一张**食谱卡**（清单），让朋友也能在自己的电脑上运行同一程序。

1. 写一小段 Python 程序。  
2. UtahInstaller 生成食谱卡。  
3. 小助手读取食谱并启动应用。

---

## 教程 1：跟电脑打招呼

```powershell
cd c:\code\UtahInstaller
py -m pip install -e ".[dev]"
py examples\demo_app\main.py
```

应看到：`Manifested: Hello, UtahInstaller!`

---

## 教程 2：做成食谱卡

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
py -m utahinstaller.cli run dist\app.manifest
```

找 `"status": "transmuted"` 和 `"nodes": 2`。

---

## 教程 3：网页一键构建

```powershell
py -m utahinstaller.cli serve
```

打开 **http://127.0.0.1:8765**，点击 **[1-CLICK: MANIFEST BUILD]**。

---

## 教程 4：节点编辑器

**http://127.0.0.1:8765/?view=editor**

1. 点 **Slot 1** → 选 **Entry Point**  
2. 点 **Slot 2** → 选 **Sensor**  
3. 勾选 **1 → 2**  
4. 点 **MANIFEST GRAPH**

[术语表](../glossary.md) · 下一步：[人人指南](../for-everyone/README.md)
