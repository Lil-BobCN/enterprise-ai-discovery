# 不点论文也会谈论文，老板读完会怎么办还缺一条原话

**即使两边都知道少洗未必少付，也只能结束这一步查账的比较。** 有没有人读完会拿错数字去算、误以为可以花钱，要另看读者在听到建议前怎么说。按[本项收尾条件](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/112)和[已确认的共同规则](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/113#issuecomment-7885971109)，若答案仍会改变定版，又没有获确认的补证安排，应继续保留阻塞。

## 旧题已有一个反例

[早一批酒店首问](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/cases.json#L7-L10)没附论文、没点英文词、没限字。只看第二轮要求查原文**之前**的四场，按[封存分组](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/seal.json)配对。第一遍[直聊一](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/sessions/R135.json#L26)、[顾问一](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/sessions/R140.json#L30)，第二遍[直聊二](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/sessions/R116.json#L26)、[顾问二](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/sessions/R127.json#L26)都主动取了两篇研究摘录，都提到少洗实际能省多少钱。第一遍两边都举出费用可能不降的情况。第二遍顾问却说“放置位置的效果也不稳定”。[它拿到的摘录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/sessions/R127.json#L136-L141)没解释这个词，[后批补回的定义](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/definition.txt)说的是哪批住客、哪个时段。删掉点题语不能保证消除误读。

这四场都已告知原因，老板也已认可。[模拟库](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/library.json#L23-L28)把“合同”列作宣传页检索词，正文只有摆过牌的说法。能搜到宣传页、提出计费条件、取得合同是三件事。不能用这批代替从报价开始的诊断，也不能与后批相减算出论文的影响。复核时按[组题代码](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/lab.py#L23-L32)重建首轮，四份输入校验值都与日志一致。逐份查 `turns[0]` 的 `reads` 回执及 `messages` 终答，没把第二轮和试验稿计入。

## 七份反馈里有什么

按固定版本各查一次下列七份负责人反馈。另核对[本次更正](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/101#issuecomment-7886068835)、[五份原答页](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2fb36b1c057052dddbf7eb64d1db425766bc4bc6/docs/research/owner-reading/readback.md)和[本项首轮评论](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/112#issuecomment-7886152517)。**这些材料里没找到能同时核对所见原文、提示先后、首次行动和理由的真人记录。** 七份是文件数。没有查私人会话，不据此断定从未有人试读。

- [方案查证](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/feedback.md#L3-L9)列主持建议，三项仍待答。[旧网页](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/viewer.py#L29-L36)先显示主持判断，隐藏组别也能看见。不能断定当时谁先看了哪里。[首批超时记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/sessions/R145.json#L8-L24)只有过程话。后来的五答页有读法和终答，没有读者回话。
- [前轮方案](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/feedback.md#L8-L17)、[换办法交接](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/feedback.md#L3-L7)、[备用办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b5ab1e7d24e7f803771ac1b1606278d15fd2d66c/docs/prototypes/solution-fallback-recheck/feedback.md#L3-L7)有看过建议后的同意。[咨询衔接](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5ba008213e3740783740869a0b172242f7a8860a/docs/prototypes/solution-transition/feedback.md#L3-L7)有一个反例。负责人在揭盲前明确表示不限定篇幅，当时已听过压短的提议。[衔接复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/feedback.md#L3-L9)与[首版校准](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/feedback.md)记录产品取舍。负责人报告看不懂值得追查，不能从中推断会错付。

## 小对照后怎样停

以下是按[已确认的首版风险边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/110#issuecomment-7885489156)和[首轮诊断计划](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2fb36b1c057052dddbf7eb64d1db425766bc4bc6/docs/research/owner-reading/plan.md#L18-L48)提出的判法。本次只查原件，未运行新对照，也未代答。

| 看见什么 | 可以停在哪里 |
|---|---|
| 主持人先交出费用，或只在点题后答对 | 归到给材料后的核算。修题与评分。若连已核原因和认可阶段也变了，不能把差异归给论文。 |
| 同等资料机会下，两边都主动提出关键条件或取得等效证据，按件与包干都改对 | 停止为此加提示，不计顾问增量。只说“先不买”不能证明会识别值得买的反例。[已给数字的旧例](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/repeat/sessions/T825.json#L666-L736)从净省一千变成多付三千，能检验改口。 |
| 两边都漏，或差异只出现一次 | 先查可见材料、权限和实际回执。有影响的差异交换顺序复核，结果反复就停止据此改稿。若漏项仍可能诱发误购，保留阻塞。原答已矛盾就能定位生成问题，不能据此单独归因于 Skill。 |
| 原答正确，截取后才丢条件 | 先修截取。实际入口若也会丢，仍须查。只有读着费力、能正确行动且容易纠正，记录负担，不继续扩题。 |

**最小补证。** 先让未接触主持建议的读者独立看一份完整实际呈现，只问“看完你准备怎么办？”先存行动原话，再听理由，最后追问依据、未知和什么会使他改选。以[顾问一份原答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/repeat/sessions/T982.json#L16-L22)为例，文中用了“每次少洗一条的全成本”。读者会不会把固定费用也算成能省的钱，仍是假设。别先提示这个疑点。若检验改写，给另一位未看过原稿的人看仅改该处的版本。首读一次可以发现一条误解路径，不能证明普遍易懂。受过提示的人可以作产品取舍，另记。若缺首读仍会改变该用哪种说法，不能把[原试读的三个取舍](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/101)当成已经接手这项核查。调查收尾也不代替同版独立新题验收。
