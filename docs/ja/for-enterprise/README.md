# UtahInstaller エンタープライズ顧客向け

**対象：** SRE、サポート、顧客側 IT（Pro） · **時間：** 35分

---

## Pro 機能

| 機能 | ビジネス価値 |
|------|--------------|
| **Lazarus** | Golden Master でノード自動修復 |
| **Formon OTA** | KB 規模パッチ、全再インストール不要 |
| **Golden Master** | 本番マニフェストの単一真実源 |
| **FluxRelay** | SIEM へのビルドイベント |

---

## Golden Master 設定

```bash
utah-install build . -e main.py -o release/production --hook platform --hook gpu
```

公開：`https://cdn.yourcompany.com/product/v1.4.0/app.manifest`

SHA256 を `lazarus.json` に記録。既存バージョン URL は上書きしない。

---

## Lazarus クライアント

```json
{
    "enabled": true,
    "golden_url": "https://cdn.yourcompany.com/product/v1.4.0/app.manifest",
    "checksum": "sha256_hex",
    "poll_interval": 5.0,
    "max_repair_attempts": 3
}
```

`app.manifest` と一緒にデプロイ。実行：`utah-install run dist/app.manifest --lazarus-config dist/lazarus.json`

---

## Formon OTA

```bash
utah-install patch v1.4.0/app.manifest --golden v1.4.1/app.manifest
utah-install patch dist/app.manifest --apply update.formon
```

サポート L1→L3：マニフェスト存在、SHA256 一致、メタデータ確認。

[CTO向け](../for-ctos/README.md) · [FAQ](../faq.md)
