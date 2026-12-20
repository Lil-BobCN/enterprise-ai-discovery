# 离线复核

在本分支仓库根目录，用 Python 3.11。先在临时目录解出[固定材料](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/c6c2cdffcb9eba664cda583d68446dd445278a74/docs/testing/advisor-comparison-materials)中单组所需的文件。不要取其他组或给顾问看主持卡。

```sh
src=c6c2cdffcb9eba664cda583d68446dd445278a74:docs/testing/advisor-comparison-materials
tmp=$(mktemp -d)
git archive "$src" reports README.md history.md record.md review.md verify.py | tar xf - -C "$tmp"
(cd "$tmp" && python3 -B verify.py reports)
cd docs/prototypes/advisor-feasible-choice
shasum -a 256 -c SHA256SUMS
shasum -a 256 -c hold/freeze.sha256
python3 -B audit.py
```

看 [freeze.json](freeze.json) 的 jobs 数组，从零起算。0 为现版，1 为试稿。versions 是正文、换行及统一调用前缀的指纹。试用包和入口按 2a06013acec38ce6bbd0622338b55dc56cac7694 复原。脚本从主干包读取，核正文与仓库相同，仅在内存替换 [change.json](change.json) 一句。核每场第一次实际输入用 engine.prompt(版本, inputs[0])，后续只发 inputs 原话。audit.py 对照进程审计中的逐轮输入指纹、线程、模型、路由、完整消息、库返回值、服务回执和客户端实际收到的文本。工具执行在客户端并行时用多重集对回执，具体顺序见 sequence 与 client。时间为 UTC，duration_ms 从进程启动到退出，含工具与等待，不含主持考虑、读者阅读或实际人力。现场屏幕、复制缓存没有采到。只留业务消息与工具事件、散列和审计字段，不保存本机账户或授权信息。

木材先用 hold/freeze.sha256 核主持封存，hold/plan.json 查顺序，.ask 为实际终答，空 .reply 为未给补话。匿名输入由 blind.py 从 hold/blind.json 提取，first.json 为独立模拟初判。后看 reveal.md。审核与改稿分阶段，改稿一经冻结不再碰。核对页面用 order.json 取场次，reader.py 逐轮保留 messages 原文，after.json 单列补看的复核者材料。HTML 内封装可离线读取的正文，仅做界面遮挡，不能充当保密措施。

## 需要重新生成时

离线重新生成索引和页面可运行 `python3 -B ledger.py` 与 `python3 -B reader.py`。模型原答不可保证重复，重新调用需另取空副本与同一获准环境，不要覆盖原场。日常按 `python3 -B daily.py 0 1` 后 `python3 -B daily.py 1 28`，错漏人工按主持卡使用 `python3 -B repair.py 1 3 5`，提示诊断 `python3 -B extra.py 0 1 2 3 4 5`。木材原主持用两路 `PYTHONPATH=. python3 -B hold/runhost.py 0 2 ''` 与起号 1，按卡逐轮用 hold/check.py 写编号回复。只供回归。技术连通检查 service.py 明确指定工具，不能算业务场。

## 浏览器检查

独立临时 Chrome 159.0.8154.108，离线、360 × 780，直接打开本地文件。逐步比对每屏顾问原文与该份迄今消息，空记录不能前进，填写后才出现下一段。十二组共 50 段，均能在两份结束后另开补充事实并记录改选。下载 JSON 读回 50 条模拟记录和 12 条补看记录，未触发网络请求或页面异常，未见横向溢出。不保留测试填写内容。实际试读请先导出再关闭，刷新清空，导出文件只留本机。秒数含页面前停留和填字，不能替代员工工时。
