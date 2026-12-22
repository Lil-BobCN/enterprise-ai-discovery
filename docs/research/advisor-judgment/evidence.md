# 怎样防止把后来才知道的事算给顾问？

**先看证据是何时出现的。** 圆珠笔厂先把库存列入短期工作，三方盘点后才知道零件有 2,720 袋。这个数能解释盘完后该盯哪类货，不能解释盘点前为什么决定先看仓库。[回到两厂复盘](README.md)

## 从原件能确认到哪一步

| 待核的判断 | 当时有据可查的部分 | 仍缺什么 |
| --- | --- | --- |
| 是谁先发现的？ | [第 33 页](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=33)把厂方初访四项意见和后续走访分开写。[选厂介绍](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=24)也提过库存。[瓶厂营销部分](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=50)另有厂方提供库存金额的记录。 | 没有连续首谈和每份资料的交付时点。能确认调查团推动了查证，不能把报告中的段落顺序直接当作双方首次发现的先后。 |
| 先查别处就算没发现吗？ | [研究者最初](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fde87e2b0a5907be6a363b0a7ac4024ecffa5842/docs/research/advisor-dialogue-review.md#L3-L19)想查新品出样，读到现场段后才谈找料和存量。 | 现场段已经给出了库存线索。之后能看他如何处理，无法观察如果没有提示，他是否也会主动转向。 |
| 数字齐了就能建议减货吗？ | [盘点表](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=34)的零件总数可复算，原材料和目标合计存在差异。成品预计很快发出。 | [后续报告](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=35)仍把合适库存量列为待研究问题。缺各规格的用途和补货依据，也缺实际收款凭证。 |
| 为什么瓶厂可以先查次品？ | [换炉期间备货和停炉困难](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=27)影响眼前能做的事，二厂又能留住待废弃样品。[后续取样](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=28)偏向有问题或产量大的瓶型。 | 样本比例不能代表全厂。没有逐规格交货清单，不能认定库存全有用途，也不能直接决定一律削减。 |

[早期设计](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/research/consultant-model-synthesis.md#L52-L57)已要求追问会改变行动的事实，[分支原型](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/RC2.md#L10-L14)允许从一次实际工作入手。要判断一种方法有没有用，需分别核对说明写过什么、当时能看到什么、回答实际做了什么，以及老板因此能做什么。两厂没有产品原答，最后两步不能靠报告代填。

## 历史附录　过去的对照哪些地方会误导判断？

以下仅回查以前的测试记录和停止决定，保留当时的版本、模型与适用范围。它们不提供两家工厂的答案，也不作为本轮新题。

[过去的发奖模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-review/实际对照结果.md#L14-L39)按问给材料。顾问问按期完成数，主持人直接给了按期验收通过数，两边都曾受益。给齐定义和数字，三组共六场都判对。主持人即使按规则发放，也可能替答题者作出关键区分。两厂的分段稿因此把有没有记录、记录了多少和能否用于这笔交货分开。

## 哪些规定有过，哪些没有守住？

| 回查位置 | 可以下的结论 | 还不能下的结论 |
| --- | --- | --- |
| [第 5 版隔离记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc5-retest.md#L31-L36)，[第 7 版](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64#issuecomment-7857862184)、[第 10 版](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64#issuecomment-7858384768)、[第 11 版](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64#issuecomment-7858667796)更正 | **有约定，执行有误。** 第 5 版离线场读到旧说明，另一场把文件写到了隔离目录外，已记失败。三次先报全过，按原判据逐字复核后各为 21、23、22 题通过，分母各 24。第 11 版还把准备提交审批写成已经提交。 | 保留原判和更正。不能据此指称后来每轮都串题，或第 14 版也误报。 |
| [第 9 版评分](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/rc9/scoring.json#L23-L27)与[第 10 版原文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/versions/rc10.md#L105) | **测试改变了写法。** 只截首句漏掉共同批准，评分要求把条件用分号放进第一句，下一版照写。能证明适配了截句。 | 真人能否更容易照办未测，不能推断这次改写引起后来采购错误，或越改能力越差。 |
| [第 14 版同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc14-retest.md#L5-L17)与[当时验收约定](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/docs/prototypes/enterprise-discovery-acceptance.md#L107-L119) | **做到了，但只能回答旧题。** DeepSeek Flash 下 16 个基础、8 个派生案例共 42 轮通过。已明文分开旧题回归和未用于调试的新题。 | 熟题反复参与改稿，能检查旧错是否重现，不能充当 24 家陌生企业。报告当时已限定范围。 |
| [第 14 版的暂停要求](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/skills/enterprise-discovery/SKILL.md#L95-L97)与[采购原答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate/sessions/01.json#L147-L209) | **说明写过，回答没守住。** 先假设空席可轮用。得知不行就写“下月应增购 1 席，新增月费 240 元”，随后同一条又说一人不必本人操作就可买 0 席。四轮用尽，双方都未拿到分配规则。 | 风险是先定案。没有实际下单。不能说无视已给规则。[另一次同拿资料](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md#L24-L32)双方都答 0，乙从 3 天改成 7 天后双方都改为 1。 |
| [新题原答、披露及遮组](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md#L53-L65)与[未覆盖部分](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md#L85-L90) | **执行了，仍有局限。** 第 14 版的 16 对比较均完成，按表追问导致部分披露早晚不同。隐去组名后评阅者仍猜中全部 32 份。[两次避免过早报达标](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md#L9-L22)值得保留。 | 同一题首答两次有帮助，末轮双方都对。没有证明稳定优势。[原验收另要求](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/docs/prototypes/enterprise-discovery-acceptance.md#L125-L129)的岗位独立操作不足、关键权限缺失等未在这轮测全。 |
| [第 16 版收尾](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/65#issuecomment-7866844784)、[独立新题](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md#L11-L42)、[最后一次修订](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/69#issuecomment-7869423026)与[停止决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7871437576) | **有执行的停止规则。** 第 16 版未过原检查，保留失败并停止追改熟题。新题 16 对中 13 对完整，双方各赢 2 对、7 平、2 对各有得失，3 对中断。负责人后来只放行一次限范围修订。[第 17 版 28 场](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/71#issuecomment-7883445560)仍有越权追问和叫停权不清，按约停下。 | 顾问两次优势一次有提示、一次无提示。同条件未重复。连续改两三轮先复盘的明确决定见第 16 版收尾，不能倒推第 4 至 14 版违反后来决定。 |

**当时还缺什么？** 单项试验做完，仍不知道哪种结果值得再花力气。 [旧记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4987c87c64aba2d48386f45c089c236ab1dd2b34/docs/research/owner-review/history.md#L23-L32)里，产品从多人接手收回到老板连续咨询，又改为先看强模型。已有[日常与提示分评的约定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/113#issuecomment-7885971109)，也有整段检查计划。但[五份试读](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81#issuecomment-7896519278)从已确认的问题往后走。当时能接着做的七项里，四项查具体错误，三项研究写法，没有一项先看老板没选题时能否得到额外帮助。这是证据范围和安排的缺口。严重风险仍要保留，旧模型也不能替今天的强模型下结论。

## 值得先拆文件吗？

完整说明和一次漏问同时出现，不能证明长度造成了遗漏。拆文件方便维护，团队能直接看到整理成果，老板得到的好处还得另证。[旧的规则组织对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/README.md#L7-L26)中，原版、完整前置、按需读取三种写法在分配规则未明时，12 次里 11 次过早排除不买，规则齐后 12 次都算对。[按需版 36 个指定检查点都有正文返回](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/README.md#L38-L50)，相对原版反而多三轮跨岗请求，还受工具重试影响。这里用的是 DeepSeek Flash 和熟题，不能单独估计长度的影响。

因此先把三条路分开。主持人先给答案，修披露。材料已到却认错对象，查事实怎样进入建议。只有方法可用、确有必要、独立机会充分却反复没提，才值得隔离比较提醒时机或文件组织。若按需版在相同权限下确实更常及时查对，反例也能停，老板少走弯路，才重看拆分选择。
