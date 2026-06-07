# UtahInstaller CTO 指南

**面向：** CTO、工程副总裁、架构师  
**时间：** 25 分钟

---

## 决策摘要

UtahInstaller 用**拓扑清单**替代单体二进制打包，带来：

1. 更小的更新包  
2. 可审计的部署产物  
3. 可选自愈（Pro：Lazarus + Golden Master）  
4. 更低集成摩擦（零 JS GUI）

**不能替代** Kubernetes 或应用商店。擅长**桌面 / 边缘 Python** 分发。

---

## 战略匹配

| 场景 | 匹配度 |
|------|--------|
| Python 桌面工具 | 高 |
| 硬件 + Python 控制 | 高 |
| 纯浏览器 SaaS | 低 |
| 边缘 ML 推理 | 中高 |

---

## 30 天评估计划

**第 1 周：** 技术验证（清单构建、干净 VM 运行）。  
**第 2 周：** 运营验证（内网 GUI、CI、FluxRelay）。  
**第 3–4 周：** Pro 试点（Golden Master、Lazarus、Formon）。

---

## Community vs Pro

| 能力 | Community | Pro |
|------|-----------|-----|
| 清单 + GUI | ✅ | ✅ |
| Lazarus | ❌ | ✅ |
| Formon OTA | ❌ | ✅ |
| 许可 | $0 | 商业合同 |

[开发者指南](../for-developers/README.md) · [企业指南](../for-enterprise/README.md)
