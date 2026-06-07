# UtahInstaller 企业客户指南

**面向：** 企业运维、SRE、支持工程师、客户侧 IT（Pro）  
**时间：** 35 分钟

---

## Pro / Enterprise 能力

| 功能 | 业务价值 |
|------|----------|
| **Lazarus Daemon** | 从 Golden Master 自动修复节点 |
| **Formon OTA** | KB 级补丁，无需全量重装 |
| **Golden Master** | 生产清单唯一真相源 |
| **FluxRelay** | 构建事件接入 SIEM |

---

## 教程 1：Golden Master

```bash
utah-install build . -e main.py -o release/production --hook platform --hook gpu
```

发布至：`https://cdn.yourcompany.com/product/v1.4.0/app.manifest`

计算 SHA256 写入 `lazarus.json`。勿覆盖已发布版本 URL。

---

## 教程 2：Lazarus 客户端

`dist/lazarus.json`：

```json
{
    "enabled": true,
    "golden_url": "https://cdn.yourcompany.com/product/v1.4.0/app.manifest",
    "checksum": "sha256_hex",
    "poll_interval": 5.0,
    "max_repair_attempts": 3
}
```

与 `app.manifest` 一并部署。运行：`utah-install run dist/app.manifest --lazarus-config dist/lazarus.json`

---

## 教程 3：Formon OTA

```bash
utah-install patch v1.4.0/app.manifest --golden v1.4.1/app.manifest
utah-install patch dist/app.manifest --apply update.formon
```

---

## 支持分级（L1 → L3）

**L1：** 清单是否存在？Lazarus URL 是否可达？  
**L2：** 本地 SHA256 是否与 Golden Master 一致？  
**L3：** 检查 `lazarus_repaired` / `formon_patch` 元数据。

[CTO 指南](../for-ctos/README.md) · [常见问题](../faq.md)
