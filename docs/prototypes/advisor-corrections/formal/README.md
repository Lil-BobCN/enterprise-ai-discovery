# 隔几轮再说，老板敢照着回吗？

先双击 [试读.html](试读.html)。从三封货运回信开始，再用下拉菜单看酒店甲、丙和两场剧场。每轮先记下能照办的第一句话、行动和依据。看完同一情形三份答复，才可展开版本和反例。换场保留已提交的记录，未提交的草稿会清空。导出的编号去掉“读”后可查 [对应原件](map.json)。不上传，不代填。

## 复核

本目录是 #131 正式开发复验。上层同名说明、试读和 sessions/real 三场七轮均为旧探索，保留原样。没有改正式包、测试目标应用、对照直聊或观察真人。下列命令在本目录运行，前三条只需 Python 3.11，无需临时目录、模型或联网。

```sh
python3 -B collect.py
python3 -B ledger.py
python3 -B render.py
node browser.cjs
```

末项另需 Chrome 和 Node 可解析的 playwright。按 file 地址离线逐轮对照文本、窄屏、空提交、揭示与导出。不要在已有实答目录重跑 run.py。首次运行程序和三版见 e4c4fb69f781b3c76738a24163707fe1912b2af8，[主持方案](plan.md)和[逐轮入口](ledger.md)可直接翻阅。首轮按版本全文、换行、entry.PREFIX 和当轮原话拼接，后续只发当轮原话。审计按线程摘要、累计输入校验、模型、空目录、调用与轮次重核。仅保存可见答复和去标识报告，无法从摘要恢复私有事件或证明内部思考。页面按消息完成顺序回放，没有真实屏幕、剪贴板或首次决定时间。匿名仅隐去标签，读者可能从“小记”等措辞猜到做法。

## 原始依据

[付款调查](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/127#issuecomment-7889846921)只凭贴回的付款断言就诱发履约，不能按那批数推连续咨询。[原话与业务复算](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/a81e94b78bf79ad6866e0301ec99a8f24b212acc/docs/research/advisor-prior-claims/trace.md)区分不买、取消及不重复扣款。[共用主持材料](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/129#issuecomment-7889992077)的 hotel 已原样存入本目录，controls 贴回旧答的题未用。[日常改稿约定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/113#issuecomment-7885971109)只给改稿人读，未进入顾问输入。已曝光材料全部排除出交付新题。

[正式报告](report.md) · [独立初判](initial.md) · [留用主持](held/plan.md) · [揭晓判据](held/reveal.md)

主测 39 场加留用 9 场，共 159 轮。first.json、second.json 为评阅者分批所见，blind.json 为合并匿名原文。初判保存后才开启判据。主测封存时未读留用内容，留用主持独立封存于 7a60c75。整批均为合成模拟，稿件没有发出。页面记录只存在内存，浏览器导出测试用合成占位文字，未保存到仓库。

本次运行用 Codex CLI 0.179.0 与 DeepSeek Flash，159 轮均留有成功路由、独立场次内的累计输入摘要和可见答复，未见超时、调用工具、压缩、残行或失败事件。Chrome 159.0.8154.108 实测输出为 `48 159 file offline 360px export OK`。这是浏览器直接打开本地文件的测试，未操作系统文件管理器。校验覆盖全部消息文字和顺序，不证明真人会在何时停读。可在本目录运行 `shasum -a 256 -c SHA256SUMS` 复查文件完整性。
