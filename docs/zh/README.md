# UtahInstaller 文档

**语言：** 简体中文 · [English](../README.md) · [Eesti](../et/README.md) · [Suomi](../fi/README.md) · [Русский](../ru/README.md) · [日本語](../ja/README.md)

欢迎使用 UtahInstaller 文档。请根据**您的身份**选择指南。

| 我是… | 从这里开始 | 所需时间 |
|-------|------------|----------|
| **儿童**（需成人协助） | [儿童指南](for-kids/README.md) | 15 分钟 |
| **非技术用户** | [人人指南](for-everyone/README.md) | 10 分钟 |
| **应用负责人** | [负责人指南](for-app-owners/README.md) | 20 分钟 |
| **开发者** | [开发者指南](for-developers/README.md) | 30 分钟 |
| **CTO / 技术领导** | [CTO 指南](for-ctos/README.md) | 25 分钟 |
| **企业客户** | [企业指南](for-enterprise/README.md) | 35 分钟 |

---

## 什么是 UtahInstaller？

UtahInstaller 将 Python 应用打包，使其能在其他计算机上运行，**无需**复制一大堆神秘文件。它构建应用的**地图**（清单 manifest），并由小型启动器按图加载。

- **旧工具** → 复印整本书并装订  
- **UtahInstaller** → 写目录，教计算机按目录重建全书

---

## 共享资源

- [术语表](glossary.md) · [常见问题](faq.md) · [项目 README](../../README.md)

---

## 快速安装

```bash
pip install -e ".[dev]"
```

Windows：`py -m pip install -e ".[dev]"`

| 版本 | 适用对象 | 主要附加功能 |
|------|----------|--------------|
| **Community** | 个人、初创、学习 | 清单引擎、GUI、节点编辑器 |
| **Pro / Enterprise** | 需要高可用团队 | Lazarus 自愈、Formon OTA |
