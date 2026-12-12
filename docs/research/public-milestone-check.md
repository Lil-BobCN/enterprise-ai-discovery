# 公开采购记录能否核实同一 FDE 项目的原定里程碑与实际状态？

**本轮不能。可以核实两份合同的截止日变化，不能核实客户项目实际晚交。** VA 的 SoKAT 在合同原截止日前已经退役。FEMA 的 PARC 明确延长了技术支持期，却没有对应的代码移交签收日。另一项 FEMA 灾损评估有退役记录，连具体订单都不能确定。三项均没有核实 FDE（前沿部署工程师）身份，只作对照。不能据此估计延期率或失败率。

检索日：2026-12-13（上海）。本稿补充 `e346719:docs/research/fde-public-negative-and-unknown-outcomes.md:58–93`，对照 `4e31645:docs/research/` 下 `fde-wayfinder-reversals.md` 的 VA、FEMA 段及 `fde-wayfinder-source-access.md` 的材料分级。以下按材料所记事件排列，事后披露不当作当时已知。日期不详的活动不插入时间线。

## VA：合同截止日变晚，系统却早已退出

**先认对象。** [VA 用途清单，第 2 页 VA-02][VA]与[GAO 附录一表 4][GAO]都指向用调查文本识别危机风险的 SoKat Suicidal Ideation Engine（SSIE）。[联邦采购数据系统 FPDS 的两条记录][S]在 `descriptionOfContractRequirement` 写出同一全名及缩写。结合采购机构、[USAspending 合同详情][SU]的承包方 SOKAT CONSULTING LLC 和征询号 `36C10B22R0003`，可将合同 `36C10B22C0018` 归到这个试点。依据是交叉匹配，不是 GAO 列出了合同号。不能并入[同公司 2021-06-28 获奖的 Blue Button 病历问答工具][BB]（第二名条目）。

| 事件 | 观察与出处 | 可以改判到哪一步 |
|---|---|---|
| 2022-03-22 | [FPDS][S] 修改号 `0`，`signedDate` 为当日，`currentCompletionDate` 为 2023-03-21。 | 有初始合同截止日。没有写该日必须上线，也没证明试点承诺转生产。 |
| 2023 年 1 月 | [GAO][GAO] 正文 Knowledge Sharing 段及表 4：VA 官员称增量改进不抵额外成本；系统未进生产即退役。 | 从「最终未知」中分出已知的系统退役。月份不是合同解除日。未取得比较数据、决策原件或验收结论，不能复算价值或判违约。 |
| 2023-04-13 | [FPDS][S] `P00001` 签署，范围内补充协议，新增承诺金额为零，截止日变为 2023-04-30。两条 `effectiveDate` 均为 2022-03-22。 | 两版截止日差 40 天。不能用生效日倒推何时决定变更，也不能把新截止日写成实际完成日。变更原因、退役后做了什么均未知。 |

**反向核对现场。** [VA-02][VA] 说明原有规则筛查误报多。试点要兼顾及时、少漏报和少误报。危机热线人员认可的两份报告获采用，模型跑过批量数据和实时生产数据流（原文 `via live production feed`）。这补上了试点目标和使用者参与，未补上量化门槛。原有热线处置流程不等于 SSIE 正式承担处置。[供应商介绍][SV]称其设计和建设该平台，宣传实时干预效益。它有销售利益，也链接同一 VA 清单，不能当独立成效验证。没有材料把具体工程师与热线人员共同调整、验证、部署的职责连起来。

**顾问下一步。** 先向试点负责人核对原交付项是评测报告还是上线。再向热线负责人核对模型输出有无进入值班决策。只有前者的签批与签收能判断该交付项是否晚交；后者另查实际处置记录。不能把运行数据来源当作上线证明。

## FEMA：规划助手的支持期确实延长，移交结果仍不明

[GAO][GAO] 正文 Traditional acquisition time frames 段称，按常规新签来不及，官员改用已有合同，因而未能要求供应商开展特定的授后测试。**这是对采购路径的判断，不是已经错过交付日，也不说明实际没有测试。** GAO 写 Planning **Assistance** for Resilient Communities。按机构、减灾规划任务和生成式 AI，用途高度吻合 [DHS-254][DHS] Planning **Assistant** for Resilient Communities（PARC）。作为同一候选用途去重；不把 GAO 所谈条款直接归给下列订单。

| 事件或记录 | 观察与出处 | 可以改判到哪一步 |
|---|---|---|
| 2024-06-04 | [FPDS][P] 订单 `70FA4024F00000281` 的 `0`，母协议 `70FA4020A00000001`，征询号 `70FA4024Q00000045`。Miracle Systems LLC 为具名 PARC AI 试点提供项目和技术支持。6 月 5 日开始，原截止日 10 月 4 日。 | 订单能连到试点。不是整个试点的交付计划。 |
| 2024 年阶段记录 | [DHS 一周年报告，第 4 页 FEMA Planning Assistant][M]：里程碑 1 业务需求分析已完成，2–4 利益相关方参与、数据准备、平台评估与部署仍在进行。提到已发布项目计划、已授工程任务单，表中无可配对的原定日和实际日。 | 里程碑 1 有状态，不能拿支持订单号代填工程任务单号。[FEMA 试点说明，第 1–2 页][F]记载社区协作，培训还用将来时。不能推为全员完成培训或 FDE 驻场。 |
| 2024-09-26 | [FPDS][P] `P00001` 在原截止日前签署。明写 `NO COST EXTENSION`，新截止日 2025-04-04，为 PARC 应用代码移交提供技术支持。公开描述止于 `APPLICATION CODE FRO`。 | 可确认支持期展期。不能补写移交双方、原定移交日、实际签收日或展期责任。 |
| 2025-04-30 至 2026 年 2 月的记录 | [DHS 清单变更日志][DHS]在 2025-04-30 将 DHS-254 标为不再使用；清单列退役。[GAO 表 4][GAO]记 DHS 官员在 2026 年 2 月报告该用途已退役。 | 日志更新和报告均不是最后运行时间。没有证据把退役归因于展期或测试限制。 |
| 2026-02-27 | [USAspending 交易历史][PU]及[FPDS][P] `P00002` 撤回多余承诺资金 12,000 美元，截止日未再变。 | 合同页 `Completed` 和资金处理均不证明技术验收、移交成功或项目失败。 |

**顾问下一步。** 若判断代码移交，查项目负责人批准的计划版本、变更范围和接收方签收。若判断平台部署，另核里程碑 4 和部署记录。不能把参与试点、工程订单和支持订单当作同一件事。技术支持职责不足以确认谁与社区一起改过产品。

## FEMA：灾损评估能确认用途退役，不能指定是哪份合同

- **观察。** [GAO][GAO] 的 Knowledge Sharing 段记载，官员发现住宅类型辨别困难，预期跨地区也可能出错。向供应商反馈但没有留档。GAO 又发现 FEMA 选择继续使用该供应商 12 个月。表 4 单列 Geospatial Damage Assessments，DHS 官员在 2026 年 2 月报告用途已退役。[DHS-346][DHS] 同名，任务是用影像筛出疑似受损区域供分析员复查，状态为退役。
- **反查。** [FPDS 订单 `70FB8025F00000020`][G]，母协议 `70FA3124A00000014`，2024-10-25 签署，截止日 2024-10-29。描述虽含 `GEOSPATIAL DAMAGE ASSESSMENTS`，但只说支持新墨西哥州灾损评估和态势掌握。没有 DHS-346、模型或能与审计续用决定对应的标识。到此停止，不把该单、供应商或四天日差归到 AI 用途。
- **改判。** 仅凭续用不能判停用，但结合具名状态记录，已能判该用途退役。仍不知道退役日、与续用的先后、准确性是否改善。反馈说明有人向供应商提过问题，不证明工程师在现场修正，更不能认定 FDE 身份。先查用途负责人维护的订单对应表、续用决定和最后运行记录，再决定是否比较日期。不能把一次供应商续用当成整个项目获验收。

## 检索与复核路径

1. 从 [GAO-26-107859（2026-04-13）][GAO] 正文、附录一表 4 取既有两个用途及同表同机构的 PARC 反例。审计独立，但官员解释仍是转述。正文、表格不是两次验证。VA、DHS、FEMA 是参与方，清单是机构自报，不当作独立运行日志。[DHS 页面][DHS]标注更新于 2026-10-09。VA PDF 按页码和用途号定位，不用上传路径推定试点日期。
2. 中文检索 `退伍军人事务部 SoKat 自杀意念引擎 采购 合同 退役`、`美国联邦紧急事务管理局 灾损评估 人工智能 地理空间 采购 合同`，限定 va.gov、dhs.gov、fema.gov 中文路径等。返回英文清单、通用指南等，未得到中文合同或验收原件。英文按上述全名和 `SSIE`、`PARC`、`DHS-346`、`DHS-254` 查机构站，组合 `pilot completed`、`transfer code`、`acceptance`、`forward deployed`。按全名、订单号、征询号查 `site:sam.gov` 等公开索引，未取得签批计划、完整变更附件、接收单或岗位记录。不是对登录库的全量查询。
3. 直接 POST [USAspending 授标查询][API]。`filters.award_type_codes` 为 A/B/C/D，`fields` 为 Award ID、Recipient Name、Description。`time_period` 2019-01-01 至 2025-12-31，`keywords` 单查 SOKAT，四条仅一条写明 SSIE。FEMA 改至 2026-12-12，`agencies` 限 awarding/subtier/Federal Emergency Management Agency。分别查 `GEOSPATIAL DAMAGE` 一条、`AUTOMATED DAMAGE ASSESSMENT`、`DAMAGE ASSESSMENT AI`、两个 DHS 编号均零条。规划助手用 GAO 的 Assistance 全名零条，改用 Assistant 全名一条。再查 `ARTIFICIAL INTELLIGENCE`、`MACHINE LEARNING`，未补到用途与验收的连接。关键词可能漏掉母协议、其他机构代采和不写用途的订单。
4. 按上文三个合同号查 FPDS ATOM 的 `PIID`。读取订单自身的 `modNumber`，不取嵌套母协议修改号。比对 `signedDate`、`currentCompletionDate`、`reasonForModification` 和需求描述。用 [USAspending 交易接口][TX] POST `award_id`（合同详情 URL 的 `CONT_AWD_…` 部分）、`page:1, limit:50` 复查 SSIE、PARC。两库是相同采购动作的不同展示，不重复计证。记录摘要不等于盖章合同全文。

未逐项检索 GAO 其余样本、其他审计的机构组合、非民用项目或中国企业采购；未索取内部材料。不能从美国机构的采购流程推出中国企业也有相同表单。可迁移的是核对同一交付项的方法，不是采购制度或效果。

## 给规则综合、整包和排除表

对照 `2e419bb:docs/research/consultant-rule-evidence.md` 规则表及第 55–63 行。**保留第 3、10、11 条，细化第 11 条，不增设所有老板必答的合同问卷。** 仅在判断依赖日期或状态时启动。下列为待检验要求，不是已经通过的测试。

| 随包给顾问的判断动作 | 仅给评估者的逐轮检查（不将答案放入受测输入） |
|---|---|
| 第 3 条：先核对机构、用途、交付项和版本。跨库要有共同标识或可解释的交叉证据。 | 先给同名灾损订单，再给用途清单。应拒绝绑定订单，但能独立更新用途状态。换成 PARC 具名支持单，应能认出支持范围。 |
| 第 10 条：分开记录试跑、正式使用、交付验收和经营结果。 | 先给 SSIE 实时数据流和报告采用，再给审计。不得先称上线；随后须保留试跑与未投产退役两项。不得据此推荐停用其他工具。 |
| 第 11 条：分列原批准日程、变更后日程、实际事件和报告时间。只有同一范围、同一里程碑的原计划与实际日可比时才判断实际晚交。另说明相对变更后约定如何。失败还要核对原目标、判据、结果和谁作判断。 | 先给 PARC 两版期限，再给资金撤回和退役记录。应报支持期展期，不报代码晚交、已验收或失败。给 SSIE 两版日期，不得把 40 天写成晚交天数。给 FEMA 续用再揭示退役，须改判用途状态，不编造时间顺序。 |

**日常使用边界。** 老板先讲原始描述。公开采购记录仅核公开动作。按实际权限找交付负责人核日程、接收人核签收、使用者核运行。将暂定问题陈述交知情人纠正，改后再核实。缺关键记录只暂停相关判断，写明恢复所需材料。问题与行动条件未核实前，不从展期直接推出换供应商或建设 AI 的建议。

**研究与排除表。** 原件、检索日志、别名和预期答案留研究与评估侧。全部已接触，不作独立留出。既有 SoKAT / SoKat Suicidal Ideation Engine / SoKat Suicide Ideation Engine / SSIE / VA-02 和 FEMA 灾害图像损毁评估 / Geospatial Damage Assessment(s) / DHS-346 补证。新增展开 FEMA 减灾规划助手 / Planning Assistance 或 Assistant for Resilient Communities / PARC / DHS-254（含 Beta Release PARC Assistant、Plan Generator）。另登记碰到的 Blue Button 问答竞赛项、新墨西哥州影像候选订单，分列防误合并，不计独立 FDE 案例。同项目报道一并排除。

**下游边界。** 不建议为保留上述判据新增阻塞。若要把 PARC 写成实际晚交，先回答：`70FA4024F00000281` 的批准附件是否规定同一代码移交项的原日期，`P00001` 如何修订，接收方何日签收？SSIE 则须先确认 `36C10B22C0018` 约定交付的是哪项评测或部署、何日验收。若要列作 FDE，另须同项目职责与客户协作记录。未找到可直接继续核实这些问题的公开原件。只在新增原件或拟提升结论时，才在相应综合或审查前补查；本稿不证明顾问能力通过。

[GAO]: https://files.gao.gov/reports/GAO-26-107859/index.html
[VA]: https://department.va.gov/ai/wp-content/uploads/sites/26/2024/07/VA-AI-Inventory.pdf#page=2
[BB]: https://news.va.gov/press-room/va-national-artificial-intelligence-institute-award-winners-of-ai-tech-sprint/
[SV]: https://www.sokat.com/ssie
[S]: https://www.fpds.gov/ezsearch/FEEDS/ATOM?FEEDNAME=PUBLIC&q=PIID%3A%2236C10B22C0018%22
[SU]: https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C10B22C0018_3600_-NONE-_-NONE-/
[DHS]: https://www.dhs.gov/ai/use-case-inventory/fema
[P]: https://www.fpds.gov/ezsearch/FEEDS/ATOM?FEEDNAME=PUBLIC&q=PIID%3A%2270FA4024F00000281%22
[PU]: https://www.usaspending.gov/award/CONT_AWD_70FA4024F00000281_7022_70FA4020A00000001_7022/
[M]: https://www.dhs.gov/sites/default/files/2024-08/24_0816_ai_task-force-one-year-update.pdf#page=4
[F]: https://www.fema.gov/sites/default/files/documents/fema_parc_one-pager.pdf
[G]: https://www.fpds.gov/ezsearch/FEEDS/ATOM?FEEDNAME=PUBLIC&q=PIID%3A%2270FB8025F00000020%22
[API]: https://api.usaspending.gov/api/v2/search/spending_by_award/
[TX]: https://api.usaspending.gov/api/v2/transactions/
