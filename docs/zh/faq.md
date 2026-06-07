# 常见问题

## 一般问题

### 需要会 Python 吗？

- **非技术用户：** 不需要。使用网页界面（[人人指南](for-everyone/README.md)）。
- **开发者：** 需要。UtahInstaller 打包 Python 应用。

### UtahInstaller 能替代 PyInstaller 吗？

思路不同：用**清单图**代替大型二进制包，更适合 OTA 与自愈场景。

### 免费吗？

**Community** 为开源（MIT）。**Pro** 面向企业。

---

## 构建与运行

### 什么是入口点？

程序主文件，通常是 `main.py`。

### 构建后有哪些文件？

- `app.manifest` — 逻辑地图  
- `utah_run.exe.bat` 或 `utah_run.sh` — 启动脚本  

### 构建失败怎么办？

1. 检查入口点文件名。  
2. 查看构建日志。  
3. 开发者请参阅[故障排除](for-developers/README.md#故障排除)。

---

## 版本与企业功能

### Lazarus 做什么？

从 Golden Master 恢复损坏的清单节点，用户往往察觉不到。

### 能否不全量重装就更新？

可以，使用 **Formon OTA**（Pro）。

---

## 界面

### 为什么主界面没有 JavaScript？

主 UI 使用 **Utah-Flux**（HTML 表单 + CSS 状态机）。

### 节点编辑器有什么用？

用组件（传感器、GPU 等）**绘制**系统并生成清单。
