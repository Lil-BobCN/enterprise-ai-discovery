# 真实 FDE 项目中，哪些信源改变了团队对业务问题的判断？

负责执行工作的人，往往能指出原始描述遗漏的动作。调度员说明自己看到货车晚点后会打电话，现场团队就把需求从十四项指标的仪表盘缩到一条提醒。数据质量工程师亲手做了一次抽查，团队才明白为什么她反对换文件格式。税务项目提供了另一面。系统能告诉团队会计师改过哪里，只有结合改动理由，才能区分产品错误、正常复核和不同的专业判断。[物流与数据质量项目，05:00–10:02](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=300s) · [税务项目，Turning preparer judgment into product improvements](https://openai.com/index/building-self-improving-tax-agents-with-codex/#turning-preparer-judgment-into-product-improvements)

本文对应 [Wayfinder 议题 #2](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/2)。既有报告已记录芯片工程师参与标注、建筑项目白板推演和叫车演示。本次补查三个工作场景，另核对一个反例。前两例来自**同一次演讲**。客户均未具名，无法确认是两家不同企业。税务案例有具名合作方。全文均为公开回顾；演讲稿、项目方复盘和正式更名公告各自能证明的内容不同。本次未取得当时的需求文档、操作录像、试点记录或逐项评测结果。[既有现场团队报告](evidence-field-teams.md) · [主办方演讲页及官方转录入口](https://ai.engineer/talks/1OMHGsUZiqA-forward-deployed-engineering-is-done-kepler) · [税务项目复盘](https://openai.com/index/building-self-improving-tax-agents-with-codex/)

## 一、货运调度：运营副总裁要求看十四项指标，调度员只说了周一先做什么

**原始描述与当时的判断。** 据前 Palantir 工程师兼 Kepler 创始人 Phil Levinson 在 AI Engineer World's Fair 2026 的回顾，一家运输与调度企业的运营副总裁拿出 47 页需求文档。客户要一个可下钻、带提醒的仪表盘，共十四项指标。团队最初照单界定范围，估算开发要三个月。Levinson 说，仅讨论范围就用了四个月。[主办方演讲及讲者身份](https://ai.engineer/talks/1OMHGsUZiqA-forward-deployed-engineering-is-done-kepler) · [录像，05:00–05:44](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=300s)

**改变判断的信源。** 一名工程师到现场，问调度员：“What's the first thing you do with this information Monday morning?” 调度员回答，先查哪些货车晚点，再打电话处理。需求文档能核实管理层想看到什么。调度员能核实自己收到信息后采取什么动作。改变判断的是工程团队。它把首要交付缩到能触发这一通电话的晚点提醒。[录像，05:28–05:58](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=328s)

**结果与边界。** 讲者说团队四小时内做出了 Slack 提醒。三个月是原方案估时，四个月是前期讨论时长，四小时是实施提醒的自报用时。公开材料没有原文档、调度员的后续确认或晚点处置时长。其余十三项指标是否服务别的岗位仍未知。**下一项核验**是抽一单晚点，核对谁收到提醒、谁有权调度、何时采取行动，再找原文档的其他使用者核实被移出的指标。[录像，05:14–06:13](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=314s)

## 二、数据质量抽查：文件能否双击打开，决定迁移能否获准

**原始描述与当时的判断。** 据同一讲者回顾，团队每天向客户的 S3 存储交付约 1 TB 数据。大量 CSV 文件给处理流程带来压力。工程团队认为，换成 Parquet 格式能降低成本和计算量。客户的数据质量工程师持续约一年反对迁移。她说新格式不好用，团队一直不明白具体阻力。[录像，08:28–09:27](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=508s)

**改变判断的信源。** 团队到现场观察她从头到尾做一次抽查。她把 CSV 从 S3 下载到 Windows 电脑，双击打开就能核对数据。换成 Parquet 后，她在当时的工作环境中缺少同样方便的查看方式。她能核实抽查怎样完成。工程团队据此补上迁移必须保留的一项工作能力，当晚做出查看器。据讲者回忆，这名工程师随后两天内批准迁移。现场观察改变了团队对阻力的理解，查看器改变了使用者对迁移的判断。[录像，09:14–10:02](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=554s)

**结果与边界。** 讲者回忆处理时间约从 17 小时降到 2 小时，陈述时带有不确定语气。客户名、计时日志、上线范围及抽查质量均未公开。**下一项核验**是让同一岗位用新查看器完成一次包含已知异常的抽查，记录能否发现异常，并把这项结果和处理耗时分开。[录像，09:27–10:02](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=567s)

## 三、税务申报：会计师修正了字段，团队还要辨认修正代表什么

**项目与原始问题。** OpenAI 于 2026 年 12 月 8 日发表工程复盘，介绍 OpenAI FDE 与研究人员、Thrive Holdings 工程师以及 Crete 会计师网络共建 Tax AI。Crete（2026 年 9 月更名为 Current）经营三十多家会计事务所。会计师指出，报税季中准备税表是显著瓶颈。项目报道说，中大型申报仅数据录入每份可耗时八小时。首轮部署先处理 W-2、1099 等较简单材料，再逐步扩展到 K-1、出租房产附表等复杂申报。[Current 更名公告，2026-09-21](https://www.current.co/news/crete-professionals-alliance-rebrands-as-current) · [OpenAI 工程复盘](https://openai.com/index/building-self-improving-tax-agents-with-codex/)

**改变判断的信源。** 生产中的字段修改本身不能说明模型犯错。OpenAI 团队指出，修改可能是提取遗漏、字段映射问题、产品尚不支持、税务判断，或正常复核噪声。会计师的专业解释与生产轨迹——输入文件、提取字段、来源依据、下游提交和最终修正——共同构成团队归因失败的信源。团队的判断由“有修正就修模型”转为先分组重复差异，再审阅是否是可执行的产品失败。模糊或不适合自动化的情形回到产品团队复核。[复盘中的早期问题、三步改进环和歧义处理说明](https://openai.com/index/building-self-improving-tax-agents-with-codex/)

**具体修正与结果。** 出租房产案例中，系统可能漏掉“公平出租天数”等字段，也可能误处理“其他费用”或混淆多个房产。复盘说明，重复的会计师改正被归并成失败类型，转为目标评测；代表性原始文件和预期值再交给 Codex 分析代码、提出修改，并运行目标及回归评测。项目方报告，出租房产流程约六周达到 90% 精确率和召回率；这需要大量工程监督。报告也说，修正机制记录系统建议、会计师修改和最终申报值。全季试点处理 7,000 份税表；项目方报称平均节省约三分之一准备时间、吞吐量增加约 50%。这些均为项目方报告，页面未给出独立测量资料。**下一项核验**是查一条脱敏生产轨迹，确认具体修改如何被解释、如何变成评测，以及评测分母和基线如何定义。[复盘中的 Rental property example、三步处理及指标说明](https://openai.com/index/building-self-improving-tax-agents-with-codex/)

**证据边界。** 这篇一手项目复盘提供了流程描述、示意图和汇总指标，却没有披露真实纳税申报材料或完整的会计师反馈。文中的“公平出租天数”是反复缺失的示例，并非可独立核验的一张表单。虽有多个作者来自 Thrive 与 OpenAI，文字仍是合作方的事后公开回顾，不能等同于内部原始记录或独立审计。它补充的关键信息是：信源也可以由产品生成的可追溯过程构成，但只有会计师解释才能把修改差异变成可信的失败判断。

## 反例：一次快速交付能解决眼前问题，还能证明什么？

Levinson 还讲过一个未具名客户的数据保留任务。他把脚本当作临时修补。十二个月后，脚本已在客户多处运行，团队继续为它维护了数年。改变判断的人是脚本作者。新信息来自后续使用范围与维护责任。讲者没有说明是谁批准扩用、如何发现使用范围，或客户是否曾要求正式产品化。**下一项核验**是对照首次交付时约定的负责人、后来新增的使用方和实际维护记录。这给物流案例划出了边界：一次现场交付可以证明某项动作有了解法，长期采用与维护责任需要后续证据。[录像，16:40–17:41](https://www.youtube.com/watch?v=1OMHGsUZiqA&t=1000s)

## 哪些信息条件值得复用

以下是从案例推导的**待验证推进标准**。表中提出的核验动作尚未在本项目的老板对话中试用。

| 要推进的问题判断 | 当前节点要补的信息条件 | 哪种反例会使判断停在当前节点 |
| --- | --- | --- |
| 能否把管理层提出的功能缩小？ | 拿最近一件工作，找执行者指出触发信号、随后动作及接手人；再向受影响岗位核实删除项的用途。 | 调度员只用一项指标；其他岗位仍可能靠余下指标安排运力。需分别核实。 |
| 能否把“反对变更”写成一个具体阻碍？ | 请使用者用当前工具做一次，再用替代工具重复，检查必要步骤能否完成。 | 查看器能打开文件，实际抽查仍可能漏掉异常。审批与工作效果要分别核实。 |
| 能否把一次人工修改计作产品错误？ | 把原始输出、修改理由、当时可见的材料和有资格裁决的人对应起来。 | 两名会计师可能对同一资料作出不同且可辩护的判断；差异先保留为待核实。 |
| 能否宣布现场问题已解决？ | 把“做出工具”“使用者完成工作”“一段时间后谁维护”分别记录。 | 临时脚本实际运行多年。即使后来的使用范围扩大，也要另查业务结果与维护成本。 |

**材料定位与去重。** 调度、抽查、临时脚本按三项任务记录，供应方口述来源只有 Phil Levinson 一人。其演讲讨论 Palantir 早期实践与 Kepler，主办方的[带时间戳转录](https://ai.engineer/api/data/transcript?format=json&slug=how-forward-deployed-engineering-is-done-redacted-username-kepler)有专名遮蔽及错听。本次直接核对该转录与录像入口，未凭转录推定匿名客户或三项任务逐一归属哪家公司。税务项目只计一次；Current 的公告仅核实更名，未独立确认 OpenAI 复盘中的结果。工程复盘中的图示与示例可定位，原始申报材料和反馈流未公开。既有报告中的欧洲芯片企业、Cavanagh／Thomas Cavanagh Construction 和本次项目分别记录。[既有报告](evidence-field-teams.md) · [Current 公告](https://www.current.co/news/crete-professionals-alliance-rebrands-as-current) · [OpenAI 项目复盘](https://openai.com/index/building-self-improving-tax-agents-with-codex/)
