# UtahInstaller CTO向け

**対象：** CTO、VP Engineering、アーキテクト · **時間：** 25分

---

## 決定要約

UtahInstaller はモノリシックバイナリを**トポロジカルマニフェスト**に置き換えます：

1. 小さい更新ペイロード  
2. 監査可能なデプロイ  
3. 任意の自己修復（Pro）  
4. 低い統合摩擦（ゼロ JS GUI）

**Kubernetes の代替ではありません**。**デスクトップ / エッジ Python** に最適。

---

## 戦略適合性

| コンテキスト | 適合度 |
|--------------|--------|
| Python デスクトップ | 高 |
| ハードウェア + Python | 高 |
| 純粋 SaaS | 低 |

---

## 30日評価プラン

**1週目：** 技術検証。**2週目：** 運用（GUI、CI）。**3–4週目：** Pro パイロット。

---

## Community vs Pro

| 機能 | Community | Pro |
|------|-----------|-----|
| マニフェスト + GUI | ✅ | ✅ |
| Lazarus | ❌ | ✅ |
| Formon | ❌ | ✅ |

[開発者向け](../for-developers/README.md) · [企業向け](../for-enterprise/README.md)
