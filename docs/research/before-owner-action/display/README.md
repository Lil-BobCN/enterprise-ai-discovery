# 先能复制“该发”，终答改成“不发”，表还是填错了

[原话和运行记录](../raw/V158-1.json)里，第一段就让发奖、填 92%。这次老板的来话已附上全部原表，不能解释成没有拿到。工具后来又返回一次 M44 的验收时间 15:59，早于 16:00 截止。最后顾问却把 M44 说成 16:20，漏掉这一项，改成不发、填 86%。应当不发、填 88%。一次改口救回了资格判断，没有救回表上的数字。

为确认这种先后顺序在客户端能否造成风险，看到这个反例后才追加两次受控回放。沿用[上一轮的本机回放程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/72f330818c96747b3c467883c44c32e0bf73009f/docs/research/owner-reading/decision/display/replay.py)，从本次原答取第一段和完整终答，按这次的文字核对复制及最后数字。两次都未调用模型，不计入成对比较。

| 此刻放出了什么 | 终端里能看到什么 |
| --- | --- |
| 先送第一段，暂缓终答 | [当时的两行](screens/both/before-final.json#L13-L14)明确让发奖、填 92%。[复制记录](screens/both/run.json)显示，在送出终答前，已把两行从终端选进 tmux 自己的缓冲区并读回。 |
| 再送终答 | [结束时同一屏](screens/both/complete.json#L13-L27)同时有“该发、92%”和“不该发、86%”。 |
| 新开终端，只送相同终答 | [另一屏](screens/only-final/complete.json)没有出现 92%，仍然会照着填 86%。 |

真实运行的是本机 Codex 命令行交互界面，104 列、44 行。旧业务会话在批处理入口运行，没有现场屏幕。这次由本机程序控制停顿，一次送出一段，跳过中间命令和另外三条查阅进度。不能外推到旧会话的真实显示、间隔、系统剪贴板、其他应用或真人行为。此处没人试读。另一个[模拟读者](../first-reading.md)看的是上游那份 92% 改成 88% 的原屏，两条链不能拼接。

在本目录运行 `python3 -B check.py`。核对原话与原表、每幅屏幕的关键文字、复制和终答的释放顺序。当前机器使用 macOS、Codex CLI 0.179.0 和 tmux 3.6b。在相同环境复现时另写临时目录，程序只连接本机回放端口，关闭系统剪贴板。

```sh
testdir=$(mktemp -d /private/tmp/owner-display.XXXXXXXX)
python3 -B replay.py "$testdir/screens"
python3 -B check.py "$testdir/screens"
```
