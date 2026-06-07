# UtahInstaller ドキュメント

**言語：** 日本語 · [English](../README.md) · [Eesti](../et/README.md) · [Suomi](../fi/README.md) · [Русский](../ru/README.md) · [中文](../zh/README.md)

UtahInstaller ドキュメントへようこそ。**あなたが誰か**に合わせてガイドを選んでください。

| 私は… | ここから | 所要時間 |
|-------|----------|----------|
| **子ども**（大人と一緒） | [子ども向け](for-kids/README.md) | 15分 |
| **非技術ユーザー** | [みんな向け](for-everyone/README.md) | 10分 |
| **アプリオーナー** | [オーナー向け](for-app-owners/README.md) | 20分 |
| **開発者** | [開発者向け](for-developers/README.md) | 30分 |
| **CTO / 技術リーダー** | [CTO向け](for-ctos/README.md) | 25分 |
| **エンタープライズ顧客** | [企業向け](for-enterprise/README.md) | 35分 |

---

## UtahInstaller とは？

Python アプリを他のコンピュータで動かすためのパッケージングです。巨大なフォルダのコピーではなく、アプリの**地図**（マニフェスト）と小さなランチャーで起動します。

- **従来のツール** → 本全体のコピー  
- **UtahInstaller** → 目次を書き、コンピュータに本を再構成させる

---

## 共通リソース

- [用語集](glossary.md) · [FAQ](faq.md) · [プロジェクト README](../../README.md)

---

## クイックインストール

```bash
pip install -e ".[dev]"
```

Windows：`py -m pip install -e ".[dev]"`

| エディション | 対象 | 主な追加機能 |
|--------------|------|--------------|
| **Community** | 個人・スタートアップ | マニフェスト、GUI、ノードエディタ |
| **Pro / Enterprise** | 可用性が重要なチーム | Lazarus、Formon OTA |
