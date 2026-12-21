# 怎样知道没有漏掉旧题的更正？

**2026 年 12 月 21 日北京时间 20 时 09 分开始核对，认领后、写回前共 156 条议题、344 条议题评论。** [回到全量清单](README.md)。数字是查漏用的，不能表示产品进度。本次解决评论、地图回填及后续更新另计。

| 从哪次清点接着查 | 议题 | 评论 | 怎样对上 |
| --- | ---: | ---: | --- |
| [重排前清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4987c87c64aba2d48386f45c089c236ab1dd2b34/docs/research/owner-review/inventory.md)里的原有议题 | 131 | 319 | 旧表有 131 个不同入口，当时 315 条评论。四条新增见下。 |
| 旧表之外、[上次交接](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b59d92561daee3befe76dc66225fa13898a7fb01/docs/research/issue-tracker-handoff.md)已经覆盖的工作 | 20 | 23 | 衡量顾问价值及其六个子题、整段咨询和交付地图、校准目标及其十一个子题。合并审阅的最终决定也已计入。 |
| 后来的全库修订 | 5 | 2 | 临时地图和四个子题。已有改前说明及两种开场的决定。 |
| 合计 | 156 | 344 | 开放 24 条，关闭 132 条。八张地图中七张开放。四个拉取请求已排除。 |

## 两次清点之间究竟多了什么

1. **从 315 条往后查旧题。** [定版为何继续等](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81#issuecomment-7900209059)、[总图工作顺序](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7900209101)、[杭州两厂已读](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7908905314)和[再补八组委托](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7911058074)分别影响整合、是否恢复和新题排除。前三条上次交接已列，最后一条在交接后出现。
2. **从交接时 151 条议题、340 条评论往后查。** 多了临时地图和四个子题。评论新增[首版定稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/155#issuecomment-7909664856)、[改前说法](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/157#issuecomment-7910177834)、[两种开场与选材决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/157#issuecomment-7910474985)、[八组已读材料](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7911058074)，其中最后一条与上面同一条，只计一次。上次已包含合并审阅第一轮。
3. **同一条评论也会被编辑。** 本次记录每条当前正文和评论的指纹，以评论网址定位，15 条评论的更新时间与创建时间不同。旧交接只给总数和部分原件，无法从总数还原每次历史编辑。用实时全文与旧表逐项比对，未把更新时间当成新增条数。
4. **逐项区分关闭和完成。** [专家评阅](pending.md#record-9)、[真实老板招募](pending.md#record-10)、[真人纠错试用](pending.md#record-11)、[企业授权](pending.md#record-13)在 GitHub 关闭原因为“已完成”，解决评论均明确暂缓。[企业同期原件](pending.md#record-16)和三项并入检查的原因为“不计划”。[八项的条件及承接](pending.md)以原评论为准，未改关闭原因。四项旧制作任务保留原工程标签，不算可认领的 Wayfinder 议题。
5. **逐处核模型。** [查清问题](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/72)、[选择办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/88)、[衡量顾问价值](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/135)、[整段咨询和交付](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/141)、[负责人审阅](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/140)、[同入口新题对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/84)和[交付审查](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/85)的当前正文都已写入 GPT 6.3 Astra 和 High。[今后的模型与强度](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/143#issuecomment-7903177583)取代旧文的待定说法，保留历史入口、Low、max 和其他旧配置。没有换算成绩或运行产品。

## 依赖怎样核

GitHub 原生父子关系共 151 条，阻塞关系共 174 条，含已关闭的前置。逐条核对子题与父题、阻塞与被阻塞两个方向。[本次逐条核对](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/160)只直接挡着[旧工作的去留](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/158)，其后才是[总图和旧题双向验收](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/159)。[负责人审阅](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/140)仍直接挡住七项旧工作和[小范围提议](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/142)。四项风险挡住[整合定版](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81)，整合后才是[完整咨询](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/82)、[逐步核实](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/83)和[同入口新题对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/84)，三项都交给[交付审查](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/85)。原生关系没有把负责人同意的范围写全，不能据“无阻塞”自行开测。

## 怎么复查

- [逐项快照](snapshot.json)按议题保存网址、题名、分类页入口、旧表归属、状态、关闭原因、标签、指派、父题、直接前置、正文指纹和所有评论的网址、时间及指纹。未复制对话原件。正文和评论指纹使用 GitHub REST 返回的正文原串，按 UTF-8 计算 SHA-256。
- 在本目录运行 `python3 check.py` 可离线查重、逐条核对分类入口、题名、评论归属及本组文档链接。运行 `python3 check.py --live` 用已登录的 GitHub CLI 重新分页读取本仓库的议题、评论和关系，列出相对写回前快照的差异。加入清单入口本身会改变正文，结题也会改变状态和评论。差异应回查原件，脚本不写 GitHub。
- 开工时还提取了议题正文和评论内指向本仓库的完整 Markdown 链接。议题和评论归属均可对上。带固定提交的链接按提交和路径去重，用本机 Git 对象核到 930 个目标中的 928 个。其余两个均来自[同一条维修店旧评论](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/57#issuecomment-7724077560)，旧提交在 GitHub 也查不到。已从分支、后续复核和 GitHub 文件内容核对[正确报告](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2b2fa2dc6037fb70f458ef2b5e9065fc106ac709/docs/prototypes/advisor-trace.md)。[更正和本地材料的限制](changes.md)另列。此检查不保证所有外站、附件、历史相对路径或页内位置都可访问。
