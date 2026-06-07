# 用語集

| 用語 | わかりやすい説明 |
|------|------------------|
| **マニフェスト (Manifest)** | アプリの論理部品と接続を記述したコンパクトなファイル。 |
| **トポロジカルグラフ / DAG** | 依存関係の矢印付き部品マップ。ループなし。 |
| **Transmute / 変換** | ソースコードをマニフェストに変えること。 |
| **Runtime stub** | マニフェストを読み込む小さなプログラム（約50KB）。 |
| **ノード (Node)** | グラフ内の1つの論理単位。 |
| **エントリポイント** | 起動ファイル（通常 `main.py`）。 |
| **Hook** | ビルド時の自動チェック（GPU の有無など）。 |
| **Kinetic snapshot** | 続きから再開するための状態保存。 |
| **Golden Master** | サーバー上の公式マニフェスト正本。 |
| **Lazarus** | Pro：Golden Master で壊れたノードを修復。 |
| **Formon injection** | Pro：変更ノードだけの小さな OTA パッチ。 |
| **Utah-Flux** | JavaScript なしの CSS ベース UI。 |
| **FluxRelay** | ビルドイベントを配信する WebSocket。 |
| **ノードエディタ** | コンポーネントを配置して接続する画面。 |
| **Community** | 無料オープンソース版。 |
| **Pro / Enterprise** | Lazarus と Formon OTA を含む商用版。 |
