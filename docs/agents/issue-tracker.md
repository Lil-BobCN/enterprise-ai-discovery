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
