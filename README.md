# 企业经营问题顾问

> **人与 AI 共同实践研究**　[从这里接手](docs/prompts/start-practice-research.md) · [研究总地图](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/185) · [第一轮结论](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/186#issuecomment-7982394358)。下方保留顾问项目早期的开工记录，当前任务与进度请查对应地图。

**从[信息条件版工作地图 #72](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/72)选任务，从最新的 `origin/main` 开分支。** 首项是 [#73 研究怎样验收](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/73)。先弄清老板照着答复会不会做错决定，再考虑怎样改顾问。

当前的[信息条件版 1.0](skills/enterprise-discovery/SKILL.md)是内部候选，尚未通过交付验收。RC17 修订已停止。[总地图 #1](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1)保留历次决定。任务状态、阻塞和结论以 GitHub 为准。

## 在本地 IDE 开工

在仓库根目录打开终端。先抓取远端主干。在分支选择器中以 `origin/main` 为起点，按子任务给出的分支名新建分支。也可以把下段直接交给 IDE 里的智能体。

> 读本仓库的 AGENTS.md、GLOSSARY.md、相关架构决策和 GitHub 地图 #72。找一个开放、未指派且无阻塞的子任务，先核对本票和前置结论。若 #73 仍可认领，优先选它。告诉我选了哪张票，按票面分支名从最新 origin/main 开分支，核实无人抢先认领后用 gh 指派给我并回读确认。只执行这一票。保留原件，按票面提交证据、评论并回填地图，不自动合并或启动下一票。

### 用命令行认领第一张票

以下示例需要 Git、已登录本仓库的 GitHub CLI 和 Python 3.11 或更高版本。查询脚本只读，不替你认领。若 #73 已有人接手，按脚本列出的编号打开对应子票，改用该票分支名。

```sh
git fetch origin refs/heads/main:refs/remotes/origin/main
python3 -B scripts/wayfinder_ready.py
gh issue view 73 --json state,assignees,blockedBy,body,comments
```

确认票仍开放、无人认领、没有未关闭的依赖，且已具备前置材料。工作区干净时可这样开分支并认领。若已在 IDE 建好本票分支，跳过第一行。

```sh
git switch --no-track -c research/advisor-acceptance origin/main
gh issue edit 73 --add-assignee @me
gh issue view 73 --json state,assignees,blockedBy
```

若当前工作区还有别的改动，可改用 `git worktree add --no-track -b research/advisor-acceptance ../advisor-73 origin/main`，然后在 IDE 打开新目录执行认领命令。多人同时认领时先协调，保留他人的指派。已有同名分支时先查现有进度，不要覆盖。

## 按任务取材料

- **独立研究 #74、#75、#76** 各自用干净上下文，按票面要求先封存首稿。调度者负责核对依赖。独立研究者在此之前不读下面的旧研究、候选、试题和结果。
- **验收与根因复查** 从[历版正文与判据索引](docs/advisor-history/README.md)找原文，从[上次诊断](docs/advisor-review/history.md)、[实际对照](docs/advisor-review/实际对照结果.md)和[逐轮原话](docs/advisor-review/对照原话.html)核实。HTML 文件下载后可在浏览器离线打开。
- **开发与复验** 从[正文](skills/enterprise-discovery/SKILL.md)、[说明](trial/先读我.txt)和[内部包](trial/企业经营问题顾问-信息条件版.zip)起步。新候选冻结后，后续各票从冻结票的同一提交取包，受测会话只拿交付物和当轮业务材料。
- **复核起点** 的固定提交为 [`e01c873`](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/e01c873595aa2e4c0e4b8e7f23510bcac1c565db)。在尚未修改候选的副本中运行 `python3 -B docs/advisor-review/verify.py`。预期为 142 个隔离会话、178 轮、217 次请求和 `SHA256SUMS verified`。这只检查归档完整性。[复核说明](docs/advisor-review/README.md)另有历史反例回放，命中旧错误时会返回 1。

## 不合并研究分支，怎样交接

按[议题管理规则](docs/agents/issue-tracker.md)把成果推送到本仓库的任务分支。解决评论写明结论、反例、限制、完整提交链接、文件路径、复核方法和是否具备下步条件。下游需要补证时先保留阻塞。解决后再关闭子票，重新读取地图，把决定和评论链接补到 #72，保留其他人的更新。

后续任务在主干找不到上一票的新成果时，读该票解决评论。用 `git fetch --no-tags origin 完整提交号` 取回对象，再用 `git show 完整提交号:文件路径` 读取。要取整个目录，可运行 `git archive 完整提交号 目录路径 | tar -x -C 已创建的空目录`。只按需要取文件，无需合并上游分支。固定提交取不回来时先补交接，不能用旧版代替。
