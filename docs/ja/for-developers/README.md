# UtahInstaller 開発者向け

**対象：** ソフトウェアエンジニア、DevOps · **前提：** Python 3.10+

---

## アーキテクチャ

ソース → **Transmuter** → マニフェスト + ラッパー → **UtahRuntime** → 任意で **Lazarus**（Pro）

---

## インストールとビルド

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

## HTTP API

| メソッド | パス |
|----------|------|
| POST | `/manifest` — JSON ビルド |
| POST | `/manifest/build` — フォーム |
| POST | `/manifest/graph` — エディタ |
| WS | `/ws/flux` |

---

## トラブルシューティング

| 症状 | 対処 |
|------|------|
| Entry point not found | `-e` を確認 |
| 循環依存 | import をリファクタ |
| multipart 不足 | `pip install python-multipart` |

`pytest -v` · [CTO向け](../for-ctos/README.md) · [企業向け](../for-enterprise/README.md)
