# 人与 AI 共同实践和企业顾问项目

本仓库有两条工作线。打开相应的总图，就能看到已经作出的决定，以及还有哪些问题值得查。

- [人与 AI 共同实践](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/185)研究怎样发现问题、解决问题，让人掌握方向，也能把学到的判断用在别处。[首版研究方法论](docs/research/research-methods.md)说明怎样拆解目标和选择方法。[三层研究的总体设计](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/207)安排从一般理论到企业顾问、再到智能体的研究。
- [企业经营顾问](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1)研究怎样帮助老板改善经营。[信息条件版 1.0](skills/enterprise-discovery/SKILL.md)是内部候选，尚未通过交付验收。旧版 RC17 已停止修订。

## 在新对话里接手

在本仓库打开 Codex，发送 `$wayfinder` 和要继续的地图或议题链接。例如，继续研究人与 AI 怎么一起做事，可以发送这一行。

```text
$wayfinder https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/185
```

先读[协作规则](AGENTS.md)，按[议题管理](docs/agents/issue-tracker.md#wayfinder)查 GitHub 上的最新决定、指派和依赖。新工作从最新的 `origin/main` 开分支。已有同名分支时先看交接记录。

## 回看顾问产品的历史材料

- [早期独立研究](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/72)要求研究者在新对话里先完成并保存首稿，再读下面的旧研究、候选、试题和结果。复查这批工作时保留当时的限制。
- **验收与根因复查** 从[历版正文与判据索引](docs/advisor-history/README.md)找原文，从[上次诊断](docs/advisor-review/history.md)、[实际对照](docs/advisor-review/实际对照结果.md)和[逐轮原话](docs/advisor-review/对照原话.html)核实。HTML 文件下载后可在浏览器离线打开。
- **开发与复验** 从[正文](skills/enterprise-discovery/SKILL.md)、[说明](trial/先读我.txt)和[内部包](trial/企业经营问题顾问-信息条件版.zip)起步。新候选冻结后，后续各票从冻结票的同一提交取包，受测会话只拿交付物和当轮业务材料。
- **复核起点** 的固定提交为 [`e01c873`](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/e01c873595aa2e4c0e4b8e7f23510bcac1c565db)。在尚未修改候选的副本中运行 `python3 -B docs/advisor-review/verify.py`。预期为 142 个隔离会话、178 轮、217 次请求和 `SHA256SUMS verified`。这只检查归档完整性。[复核说明](docs/advisor-review/README.md)另有历史反例回放，命中旧错误时会返回 1。

## 不合并研究分支，怎样交接

按[议题管理规则](docs/agents/issue-tracker.md)把成果推送到本仓库的任务分支。解决评论写明结论、反例、限制、完整提交链接、文件路径、复核方法和是否具备下步条件。下游需要补证时先保留阻塞。解决后再关闭子票，重新读取地图，把决定和评论链接补到所属地图，保留其他人的更新。

后续任务在主干找不到上一票的新成果时，读该票解决评论。用 `git fetch --no-tags origin 完整提交号` 取回对象，再用 `git show 完整提交号:文件路径` 读取。要取整个目录，可运行 `git archive 完整提交号 目录路径 | tar -x -C 已创建的空目录`。只按需要取文件，无需合并上游分支。固定提交取不回来时先补交接，不能用旧版代替。
