# UtahInstaller 人人指南

**面向：** 无需读代码即可打包或运行应用  
**时间：** 10 分钟

---

## UtahInstaller 能帮您做什么

提供**网页控制台**，一键打包 Python 应用。

开始前请向技术人员确认：

1. 已安装 UtahInstaller  
2. 应用文件夹路径  
3. 入口点文件名（通常为 `main.py`）

---

## 教程 1：一键构建

```powershell
py -m utahinstaller.cli serve --source C:\路径\到\您的应用
```

浏览器打开 **http://127.0.0.1:8765**

| 设置 | 建议 |
|------|------|
| Entry Point | 保持 `main.py` |
| GPU/NPU Hook | 保持勾选 |
| Platform Hook | 保持勾选 |

点击 **[1-CLICK: MANIFEST BUILD]**。输出在 `dist` 文件夹。

---

## 教程 2：节点编辑器

**http://127.0.0.1:8765/?view=editor**

选槽位 → 点击调色板中的组件 → 勾选连线 → **MANIFEST GRAPH**

---

## 速查表

| 我想… | 操作 |
|-------|------|
| 打包应用 | 控制台 → 一键构建 |
| 按组件设计 | `/?view=editor` |
| 获取帮助 | [常见问题](../faq.md) |

构建时请勿关闭终端窗口。
