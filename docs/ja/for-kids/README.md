# UtahInstaller 子ども向け

**年齢：** 8〜14歳頃（大人と一緒） · **時間：** 15分

---

## 何をするの？

LEGO でロボットを作ったと想像して。UtahInstaller は**レシピカード**（マニフェスト）を書いて、友だちも同じプログラムを動かせるようにするよ。

1. 小さな Python プログラムを書く。  
2. UtahInstaller がレシピを作る。  
3. 小さなヘルパーがレシピを読んでアプリを起動。

---

## レッスン 1：あいさつ

```powershell
cd c:\code\UtahInstaller
py -m pip install -e ".[dev]"
py examples\demo_app\main.py
```

`Manifested: Hello, UtahInstaller!` が出たら成功！

---

## レッスン 2：レシピカード

```powershell
py -m utahinstaller.cli build examples\demo_app -e main.py -o dist
py -m utahinstaller.cli run dist\app.manifest
```

`"status": "transmuted"` を探そう。

---

## レッスン 3：Web ビルダー

```powershell
py -m utahinstaller.cli serve
```

**http://127.0.0.1:8765** を開いて **[1-CLICK: MANIFEST BUILD]** をクリック。

---

## レッスン 4：ノードエディタ

**http://127.0.0.1:8765/?view=editor**

1. **Slot 1** → **Entry Point**  
2. **Slot 2** → **Sensor**  
3. **1 → 2** にチェック  
4. **MANIFEST GRAPH**

[用語集](../glossary.md) · 次：[みんな向け](../for-everyone/README.md)
