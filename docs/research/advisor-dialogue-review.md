# 仓库里有 2,720 袋零件，下一单的笔就一定装得齐吗？

**对话里的顾问可以先帮老板判断，眼下该查哪笔交货。要算能配齐多少支笔，还得分清哪些零件能留给这单。** 建议保留[首版责任](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/148#issuecomment-7904899499)，把减负看得更具体。少查几笔之后，还能不能发现会耽误交货的缺件？

## 圆珠笔厂的哪条证据改变了判断？

[初访记载](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=33)只有厂方意见的转述，提到模具设计缺人、管理、营销和网站。只看这四条，[独立复核的初判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fde87e2b0a5907be6a363b0a7ac4024ecffa5842/docs/research/advisor-dialogue-review.md)想查新品出样会卡在哪儿，没想到库存。“先缓招专人”说早了，连厂方是否正准备招人都不知道。

调查组发现取放困难、没盘点，主张先查库存。厂方说订单有起伏，得留货，两名管料员也忙不过来。[调查组、当地人员和厂方一起盘点](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=34)，发现成品 120 袋预计很快发出，零件却有 2,720 袋。[第四次走访](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=35)，顾问改用厂方更完整的计划。厂里整理了零件，开始逐日记出入库。报告提到有半成品缺配件，仍没定下该留多少库存。

**初判想只查一种常用料，这就不够了。** 这家厂[做约百种笔，自制零件，另购笔芯](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=32)。要保近期交货，先查快开工的那单还差什么。

## 换成对话，老板现在能用上什么？

**以下是推演。** 老板没选题时，先听一笔平常订单从定规格到交货的经过，留意哪里在等、等什么。拿到盘点表后，顾问可以这样回应。

> 您担心减了库存接不住新单，咱们先不定减多少。那 120 袋成品预计快发了，先不动。两位管料员不用为这一单重盘全厂。我怕把别的订单要用的也算进来。备料表写的是库里总共有多少，还是扣掉预留后剩多少？

假设要装 100 支笔，每支用一个笔芯，其他件都齐。库里有 100 个合用的笔芯，若 30 个已留给更早的订单，用料前也补不到，这单最多配 **70 支**。反过来，若表里的 100 已经扣过预留，这单能配 **100 支**。再减一次，反而会报出并不存在的缺口。

- **对话里能做。** 记录齐全且获准查阅，顾问就自己[按零件清单算能配几套](https://learn.microsoft.com/en-us/dynamics365/business-central/inventory-how-availability-overview)，核对[其他订单占用](https://learn.microsoft.com/en-us/dynamics365/business-central/production-how-to-plan-for-new-demand)，省去上面那一问。只留袋数、没记型号，就算不出来。
- **厂里才能核的部分。** 排产员对用料日、预留和补齐时间，懂装配的人核不同型号能否替用。记录不可靠时，库管到货架前核标签、数量和能否取出。资料不能外传，就在厂内按同一办法判断。能按时配齐，放下这单缺料的担心。赶不上，先核哪笔交货受影响。

## 怎样算帮到了老板？

**合格**是让老板知道为何先查这里、哪一点能纠正、纠正后能免掉什么。**不足**是从一单能配齐推到全厂可以减库存，或让员工重建整本账却说替老板省了事。老板要停就留下判断、未知和重看条件，不再追问。有理由暂停不算流失。

**还看不出来**谁最早发现库存问题、厂方是否更放心、究竟省了谁多少时间。没有从老板只说“帮我看看”到改变经营决定的连续记录，也没有证据证明现版比直接聊天多帮了这一步。

<details>
<summary>展开核对原件、反例和受影响的旧判断</summary>

### 哪些话有记录，哪些只是今天的推演？

选段者看过地图摘要。另一位未参与三路初稿的复核者没有读摘要，按[初判所列的四个停读位置](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fde87e2b0a5907be6a363b0a7ac4024ecffa5842/docs/research/advisor-dialogue-review.md)逐段写下判断。固定后，才核后文、三路解释、旧答和现版。已知任务要辨认谁先提出线索、怎样减负。选段和判断都不能当成产品无提示发现的证据。

杭州项目由政府组织，[选厂条件包括愿意配合](https://openjicareport.jica.go.jp/pdf/11681970_09.PDF#page=4)。这是事后报告，未见老板逐字原话。[轻工业简易诊断](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=21)已包括问卷和车间观察，[选厂介绍第 24–25 页](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=24)也提到库存。第 33 页把占地和取放困难写在后续调查里，不能凭写作顺序断定发现时间。若厂方事前已打算查零件积压，选中这个问题的功劳就归厂方。能确认的是调查组推动查库存，后来采纳了厂方计划。没有记录显示顾问说过上面的安抚话，也不知道厂方究竟花了多少工时。

### 顾问拿到原表，能先替厂方排除什么？

复算[中文第 33–35 页表 7.7-3 及前后说明](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=34)。零件 1,100＋670＋950＝2,720 袋，分层数相符。但中文前文把日耗 14 袋记在原材料上，后文借它估零件约能用 190 天，原材料又写日耗 40 袋。[日文第 49、51–53 页](https://openjicareport.jica.go.jp/pdf/11681939_10.PDF#page=49)和[英文第 142、144–146 页](https://openjicareport.jica.go.jp/pdf/11681954_04.pdf#page=142)首处只说材料。三种文字算同一份依据。未核同种件的实际消耗前，不采信 190 天，也不能断言厂方报错。

原材料 350＋433＝783 袋，合计栏写 793。四类目标相加为 1,550 袋，表列 1,750。即便按 793 减至 200 袋，每袋 330 元，差额也是 195,690 元，表列 13 万元。**这些矛盾挡住了全厂减多少的结论，不妨碍先查一单能不能配齐。** 目标减值 85.1 万元不能照用。处置和销售能否收回约 50 万元，[中文写成卖掉后的估计](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=35)，[英文写成已能收回](https://openjicareport.jica.go.jp/pdf/11681954_04.pdf#page=146)，未见收款凭证。比较补齐出售与回收时，还要按[两种去向会改变的收支](https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/relevant-costs.html)扣除补件等新增支出。

### 三路证据各能改动哪一处？

- [顾问职业｜初到一家陌生企业，哪些线索可以跨行业发现，哪些要懂行才看得出？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/150#issuecomment-7905691976)　[职业框架第 7 页](https://www.cmc-global.org/sites/default/files/public/icmci_cmc002_competence_framework_version_4.0_1.pdf#page=7)要求从全局选重点，让客户参与选择。职业研究提醒先看记录有没有留下重要差别。这里把“能否守约”落实到按日期查配套。100 个笔芯是算例，没证据说工厂用过所引软件或当时缺的是笔芯。
- [真实委托｜从初谈到现场，哪条新证据改变了顾问和老板的判断？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/151#issuecomment-7905832445)　[另一家玻璃瓶厂](https://openjicareport.jica.go.jp/pdf/11681970_10.PDF#page=27)换炉期间要备货，停炉减产难，双方先查厂方已经提出的生产不合格。初判想先比较同批装箱前后的损坏，看到后文后把它往后放。若全厂要为停产期保供，一单查得再清楚也不够，得分规格对那段时间所有承诺与可用量。
- [客户价值｜调查还没结束，顾问怎样让老板愿意继续，也敢指出顾问看错了？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/152#issuecomment-7905874976)　与真实委托研究都引用[英国顾问 Andrews 的同一次回忆，第 23–27 页](https://uhra.herts.ac.uk/id/eprint/17032/1/0920827%20Andrews%20Rachelle%20final%20version%20of%20submission.pdf#page=23)，只算一案。经理先纠正“见过”不等于“合作过”。初判想追问上次谈到哪一步。实际顾问先让他提问，解释谁运营服务，经理才邀请她了解生意。收到小结后他又纠正一块业务的利润估计。缺原信和账本，[顾问也不知道他为何敞开谈](https://uhra.herts.ac.uk/id/eprint/17032/1/0920827%20Andrews%20Rachelle%20final%20version%20of%20submission.pdf#page=55)。[另有企业嫌顾问问得太浅](https://assets.publishing.service.gov.uk/media/5a7f75ceed915d74e622a973/bis-15-129-growth-vouchers-programme-phase-one-qualitative-assessment.pdf#page=56)。一位创业者[暂停数月，返回后才分段做计划](https://www.nmsbdc.org/wp-content/uploads/2021/05/NMSBDC_Annual_Report_2015_2016.pdf#page=11)。不能把返回归功于分段，也不能从沉默推断不满。

### 哪些旧判断要细看？

沿用[第一阶段逐项复核](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1344d8762deb3840b4dd2524b599f8f6928ddde0/docs/research/advisor-discovery-review.md#L106-L128)的证据范围。以下是本次建议补看的地方，其他项没有新依据改判。

| 旧判断 | 这次多看什么 |
| --- | --- |
| 第 1、15 项，找方向和用专业知识 | [早期设计](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/research/consultant-model-synthesis.md#L52-L57)和[旧分支说明](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/RC2.md#L10-L14)允许先还原一次工作。要另看顾问凭什么挑中一处，哪个行业差别让他换查法。[图文店开场](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/freeze.py#L10)已说急单，[旧顾问和直接聊天都想到加班](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/early.json#L18-L33)。只能证明两者提过核实余量的办法。 |
| 第 4、10、17 项，查证占用、依据够不够、再查值不值 | 省掉全厂重盘有价值，但一单若和别单共用零件，就要查净剩多少。已有可靠可用数便不再重算。若还要员工逐笔重建，先估能否赶上决定、会挤掉什么。 |
| 第 9 项，纠正后撤回 | [吐司店模拟老板](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L163-L203)先说报损，自己翻炉次表纠正了“多烤”。旧顾问撤回原因和减产建议，又等老板核一遍改写。[当时评阅认可纠正](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/U-review.md#L13)。按[负责人确认的要求](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/54#issuecomment-7751986748)，已明确的事实可直接采纳，改写中尚未核实的判断另核。能改口和减轻负担分开看。 |

吐司是 [WorkBuddy 的 Hy4 flash 旧模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L1-L5)。[同题直接聊天](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L345-L371)改称排产过量，炉次表只证明按计划烤了。[版本对应](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/versions.json#L12-L31)能复核这一次差别，不能推断稳定优势。图文店是另一批[单轮模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/protocol.md#L1-L7)，[分组另见原表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/key.json#L18-L33)。

[现版开头](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L8-L20)仍没说清老板选不出题时怎样挑中一处。已写明[沿同一件事查](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L29-L41)、[内部核实](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L43-L52)、[采纳更正](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L62-L68)和[计入核查占用](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L74-L78)。沿用[老板认可整体问题且愿意继续才选办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/110#issuecomment-7885489156)的约定。旧模拟没有检验现版。本文供[阶段讨论｜了解一家陌生企业时，首版顾问能独立判断什么，何时需要请人核实？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/154)取舍，未改目标、改产品或启动测试。

</details>
