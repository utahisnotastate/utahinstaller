# 术语表

| 术语 | 通俗解释 |
|------|----------|
| **清单 (Manifest)** | 描述应用逻辑片段及连接关系的紧凑文件。 |
| **拓扑图 / DAG** | 带依赖箭头的部件地图，无环路。 |
| **Transmute / transmute** | 将源代码转为清单。 |
| **Runtime stub** | 约 50KB 的小程序，读取清单并加载应用。 |
| **节点 (Node)** | 图中一个逻辑单元（通常对应一个 Python 模块）。 |
| **入口点 (Entry point)** | 应用启动文件（通常为 `main.py`）。 |
| **Hook** | 构建时自动检查（如是否具备 GPU）。 |
| **Kinetic snapshot** | 保存的运行状态，便于续跑。 |
| **Golden Master** | 服务器上权威的清单正本。 |
| **Lazarus** | Pro：后台服务，用 Golden Master 修复损坏节点。 |
| **Formon injection** | Pro：仅更新变更节点的小型 OTA 补丁。 |
| **Utah-Flux** | 纯 CSS 界面，主页面无 JavaScript。 |
| **FluxRelay** | 服务端 WebSocket，广播构建事件。 |
| **节点编辑器** | 可视化放置组件并连线。 |
| **Community** | 免费开源版。 |
| **Pro / Enterprise** | 含 Lazarus 与 Formon OTA 的商业版。 |
