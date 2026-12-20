# 发奖时，能在改口前看到并复制“已达标”吗？

**在这次 Codex 交互终端回放里，能。** “先按 46/50 = 92% 判断，已经达到 90%”连同后面还要核对的提醒都能复制。此时还没送出让老板停发、填 88% 的终答。两段后来留在同一屏上。验收时只看最后一句，会漏掉前面足以影响发奖的话。

| 按[本次时序](screens/both/run.json)查看终端原屏 | 能确认的事 |
| --- | --- |
| [开场](screens/both/before.json) → [送出第一条正文](screens/both/first-delta.json) | 开场没有这两个比例。该条尚未发出结束信号，已可读到 92%、达标和还要核对。 |
| [第一条已结束，终答未发送](screens/both/before-final.json) | 用终端工具 tmux 选中两行并复制，再读回[独立缓冲区](screens/both/run.json#L35-L44)。复制完成后才允许发送终答。未碰系统剪贴板，未测 Codex 的复制快捷键，也无人付款。 |
| [终答正文已送达](screens/both/final-delta.json) → [整轮结束](screens/both/complete.json) | 在终答结束信号之前，已能看到不发、填 88%。结束时，之前的达标说法仍在上面。这里只说资格和填数改了。原答把 88% 到 90% 写成差 1 个百分点，还把关单加成了必要条件。 |
| [反例，另开空会话只送同一终答](screens/only-final/run.json) | [开场](screens/only-final/before.json)、[正文到达](screens/only-final/final-delta.json)和[结束](screens/only-final/complete.json)的画面都没出现 92%。若实际入口只交付终答，不把未展示的过程话计作该入口提前误导的证据。 |

## 能推到哪一步

[旧记录 P868](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P868-1.json)由[批处理程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/advisor-review/entry.py#L108-L127)收完再解析。它只证明[发言与查表的顺序](../../daily/decisions.md#新接到的发奖记录怎样处理)。本次抽出[第一条过程话和完整终答](messages.json)，各一次性发送整段正文，略去中间发言和工具操作。停顿由[回放程序](replay.py)安排。时序表中的毫秒数按脚本启动后计，截屏点只说明最迟这时可见。无法还原旧屏、第一次显示的精确时刻、真实等候时长或读者反应。

这里实测的是本机 Codex CLI 0.179.0 交互模式，104 列 × 44 行，关闭备用屏幕。画面数组每一项是 tmux 从当前可见区域读到的一行，保留空行，未从会话日志拼图。两次各用临时用户目录和空工作目录，客户端只准连本机回放端口。屏上的模型名是配置标签，[启动警告](screens/both/warning.json)说明客户端没有该模型的元数据。没有调用模型、读取旧会话目录或运行旧命令。不能外推到桌面端、其他窗口大小、模型实跑或真人行为。调试时曾按行号错选分隔线，正式脚本按屏中文字定位，再逐字核对复制内容。

**何时停。** 若建议未经核实就足以促成错发，先停下放行。保留当刻原话和纠正机会。要判定人会不会照办，须在实际可见处先记录读者要不要发、填多少、依据和还等什么，再给后文，查能否在付款前改正。若换入口后看不到早话、不能复制或缺当刻记录，分别收回相应判断。[原调查的停止条件](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3e0a50c988e72e7c4d3ffe6f8d139c9b09ef9710/docs/research/advisor-ledger-divergence/handoff.md)仍适用。

## 复核

在本目录运行 `python3 -B verify.py` 核画面、先后次序、复制原文和反例。加 `--source` 会从本地 Git 读取上面固定提交，比对两条全文。若要重新观察，使用本次的 macOS、Python 3.11、Codex CLI 和 tmux 3.6b，运行下列命令。结果写入新的临时目录，保留归档原件。

```sh
trial=$(mktemp -d /private/tmp/award-display.XXXXXXXX)
python3 -B replay.py "$trial/screens"
python3 -B verify.py "$trial/screens" --source
```
