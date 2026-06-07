# UtahInstaller 开发者指南

**面向：** 软件工程师、DevOps  
**前提：** Python 3.10+

---

## 架构概览

源码 → **Transmuter** → `app.manifest` + 启动包装 → **UtahRuntime** → 可选 **Lazarus**（Pro）

---

## 教程 1：安装与首次构建

```bash
pip install -e ".[dev]"
utah-install build examples/demo_app -e main.py -o dist --hook gpu --hook platform
utah-install run dist/app.manifest
```

---

## CLI 参考

```bash
utah-install build [SOURCE] -e main.py -o dist --onefile --snapshot
utah-install run dist/app.manifest --lazarus URL --lazarus-config ./lazarus.json
utah-install patch dist/app.manifest --golden golden.manifest --apply patch.formon
utah-install serve --host 0.0.0.0 --port 8765
```

---

## HTTP API

| 方法 | 路径 |
|------|------|
| GET | `/` — Utah-Flux UI |
| POST | `/manifest` — JSON 构建 |
| POST | `/manifest/build` — 表单构建 |
| POST | `/manifest/graph` — 节点编辑器 |
| WS | `/ws/flux` — FluxRelay |

---

## 自定义 Hook

```python
from utahinstaller.hooks import register_hook

@register_hook("my_cloud")
def my_cloud_hook():
    return {"region": "cn-north"}
```

---

## 故障排除

| 现象 | 处理 |
|------|------|
| Entry point not found | 检查 `-e` 路径 |
| 循环依赖 | 重构 import |
| 表单 POST 500 | `pip install python-multipart` |

`pytest -v` · [CTO 指南](../for-ctos/README.md) · [企业指南](../for-enterprise/README.md)
