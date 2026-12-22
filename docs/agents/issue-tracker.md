# 议题管理

议题和规格都保存在本仓库的 GitHub Issues 中。使用 `gh` 操作。在新会话首次创建议题前，运行 `gh repo view --json nameWithOwner`，核对其与本地 `origin` 指向同一个仓库。

## 议题操作

- **发布议题或规格**。用 `gh issue create --title "<标题>" --body-file "<正文文件>"`。
- **读取议题**。用 `gh issue view <编号> --json number,title,body,labels,comments`。
- **列出议题**。用 `gh issue list --state open --json number,title,body,labels,comments`。按需要调整 `--label` 或 `--state`。
- **更新分流标签**。用 `gh issue edit <编号> --add-label "<标签>"` 或 `--remove-label "<标签>"`。标签含义见 [分流标签](triage-labels.md)。
- **评论或关闭议题**。用 `gh issue comment <编号> --body-file "<评论文件>"`。关闭前先用评论写明原因，再运行 `gh issue close <编号>`。

## 子议题和阻塞关系

- **子议题**。创建时用 `gh issue create --parent <父议题编号>`。关联已有议题时，用 `gh issue edit <父议题编号> --add-sub-issue <子议题编号>`。GitHub 无法创建子议题关系时，在子议题正文顶部写 `Part of #<父议题编号>`。
- **阻塞关系**。创建时用 `gh issue create --blocked-by <阻塞议题编号>`。更新已有议题时，用 `gh issue edit <议题编号> --add-blocked-by <阻塞议题编号>`。GitHub 无法创建原生依赖时，在正文顶部写 `Blocked by: #<阻塞议题编号>`。
- **检查阻塞**。用 `gh issue view <议题编号> --json blockedBy --jq '[.blockedBy.nodes[] | select(.state == "OPEN")] | length'` 统计仍未关闭的原生阻塞议题。有正文里的阻塞引用时，逐一核对。所有阻塞议题关闭后，才能开始当前议题。

## Pull requests as a triage surface

**PRs as a request surface: no.**

这个选项启用后，外部拉取请求沿用议题的分流标签和状态。用 `gh pr view <编号> --comments` 和 `gh pr diff <编号>` 读取，用 `gh pr comment`、`gh pr edit` 和 `gh pr close` 更新。处理仅给出编号的条目时，先尝试读取拉取请求，再尝试读取议题。

## Wayfinder

- **工作地图**。以带 `wayfinder:map` 标签的议题保存工作笔记、已做决定和待澄清问题。每个子任务使用一个子议题。无法建立子议题关系时，在工作地图的任务列表中添加子议题链接。
- **子议题类型**。用 `wayfinder:<type>` 记录类型，取值为 `research`、`prototype`、`grilling` 或 `task`。
- **选取并认领**。从工作地图的未关闭子议题中选取无阻塞、未分配的议题。开工前用 `gh issue edit <编号> --add-assignee @me` 认领。
- **解决**。先在子议题评论中写明答案，再关闭子议题。随后把结论和子议题链接补到工作地图的已做决定中。

### 怎样让负责人读懂

沿用 Wayfinder 的结构、标签、指派、依赖和结题顺序。提到其他议题时，让读者看到有意义的标题，编号留在链接地址或命令里。

**地图的五个栏目保持原名和顺序。**

| 栏目 | 写给负责人看的内容 |
| --- | --- |
| `## Destination` | 用一两句话说明目标和怎样才算达到目标。 |
| `## Notes` | 交代这张图与最终交付的关系、协作约定和关键限制。开放的工作从 GitHub 子议题和依赖关系查，不在这里另抄一份。 |
| `## Decisions so far` | 每个已解决的议题一行，用标题链接到解决评论。一句话说明发现了什么，因而要采取、保留或暂停哪种做法。 |
| `## Not yet specified` | 属于目标范围、暂时还说不清具体要查什么的事。能明确成题后移到子议题。 |
| `## Out of scope` | 本轮明确不做的事及原因。若已有议题在讨论后被划出范围，按 Wayfinder 在这里链接，不列入已做决定。 |

例如，一项花店模拟的地图索引可以写成下面这样。

> [换了方案，顾问还能算对下一笔账、说清谁要批准吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/102#issuecomment-7883442862)　五份模拟答复中有四份漏说要等店长批准，新的提醒写法还要再测。

**子议题的标题和正文写问题，评论写进展和答案。**

- 标题写出要查明的问题或要作的决定，类型放在标签里。正文沿用 `## Question`。先说明什么情况让人拿不准、不同答案会怎样改变下一步，再写必要的范围、材料和检验条件。
- 进度或解决评论先说这次查明了什么。以上面的花店为例，解释为什么能换方案、店员读完准备怎么做、哪种改法已经选定但效果还没验证。分清观察、推测和负责人决定。需要负责人取舍时，说明选择、推荐和代价。
- 说清证据范围、反例和没解决的事。保留原话、固定版本和复核办法的链接。数字写明统计对象和条件，例如“至少 45 项”不能简写成“45 项”。
- 引用实验时，先说明老板要做什么决定，给错建议会损失什么。让读者在原话入口就能看出哪组直接聊天、哪组用了哪版 Skill、各组当时知道什么、哪一步怎样算对或错。没有直聊组就明说。分开写实际结果、事后想到的风险和没有验证的部分。[席位采购的两批模拟](../prototypes/enterprise-discovery-rc17-retest/README.md)可以用来对照。
- 整理历史记录时保留原问题、验收要求、原始评论和更正。补充说明要链接到当时的解决评论，若后续已改判，再链接到新决定。并行更新前重读最新内容，写完回读，核对链接、状态、指派和依赖。

发出前检查读者能否分清“研究做完了”“问题解决了”和“允许交付了”。一项测试即使全部跑完，也可能得出暂不交付的结论。不要用已关闭议题的比例表示产品完成度。
