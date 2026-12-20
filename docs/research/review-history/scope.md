# 从哪里找回以前的测试

过去的模拟散落在不同分支里。在主干上只查一套题，会漏掉早期改稿、后来复验和只在议题里留下的更正。下面的数字是找材料的范围，不能用来算顾问答对了多少次。

- [议题索引](issues.tsv)取自 2026 年 12 月 20 日复审建图后、开始发布研究结论前的 GitHub 快照。取编号早于复审图的 110 张议题和 275 条评论，排除三条拉取请求。逐题核对取得的评论数与 GitHub 当时返回的条数一致，包含暂停说明。查找正文和评论中独立出现的 40 位十六进制串，并和下列提交比对。没有匹配的也列出，供查错。原话、短提交号和后续更正请沿标题所在行的网址读。议题文字会随协作变化。
- [分支快照](remotes.txt)记录复审前 88 个远端分支的末次提交，排除默认分支别名。沿祖先共找到 335 个不同提交。[文件索引](paths.tsv)列出这些提交在 docs 下 prototypes、advisor-review、advisor-history 和 research 四个目录中的文件。按路径和内容编号共同去重，6,690 个路径，6,904 个路径与内容的组合，6,873 份不同文件内容。保留原件、代码、审阅、摘要和重复存放的材料。一行可能含整批对话，也可能只是一道题的某轮记录。最后一列是能取到这份内容的任一固定提交，不能据它推断首发时间或实际采用版本。
- 在有上述提交及历史的仓库执行 `python3 -B docs/research/review-history/inventory.py --check` 可重建核对文件索引。逐行取件可用 `git show 提交:路径`，用 `git rev-parse 提交:路径` 核对文件内容编号。缺对象要先取回固定版本。只统计已归档可定位的材料，无法排除未存档的会话、其他工作区或只在屏幕上显示的内容。

## 按议题找回的例外

[信源试用版](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/21#issuecomment-7656371625)的本地提交 `71d37cac263150ff3fbbb109ad17c4cbc9173b50` 有 `docs/prototypes/enterprise-discovery-retest.md`，含模拟输入、原话节选和判定。[补查与单文件对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/37#issuecomment-7662086664)的两份本地提交 `2c159458072ef6fac85bf445bff0ca2b8125aa21` 和 `5852d3a2919ccc03411bfb274b89144eb5ac723d` 也能取到。后者的 `docs/prototypes/source-use/replay.html` 中有 17 场模拟，首答和追问分开。三份提交都不在上述远端快照内，不能假设另一台机器上有。用 `git cat-file -t 提交` 先检查本地是否有对象。

[维修店的历史指针](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/57#issuecomment-7724077560)列出的完整提交无法取回。从远端分支查到[同题报告和对话入口](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2b2fa2dc6037fb70f458ef2b5e9065fc106ac709/docs/prototypes/advisor-trace.md)，同为 2b2fa2d 开头，余下字符不同。本轮引用实际读到的版本，无法断言二者逐字一致。还有一条指向英国政府项目的外部提交，未混入本仓库测试。
