# 做别的事时，人怎么会想到重查已经作出的判断？

**一块因速度太慢落选的采集板，后来又被选上了。** 团队在另一个项目里发现，配套软件里的多处等待拖慢了采集。这条发现碰到了当初放弃它的理由。回到原来的项目，还得再问一句，现在到底要多快才够用？

我们想弄清，没人说“回去重算”时，人怎么意识到一件旧事又值得查。两份工作记录能追到哪些判断被重查、哪些仍然成立。另有录像记录了人看到线索后，自己翻回哪一页。**还没有一份材料能从头到尾证明，同一个人认定事情已解决，隔了几个月，没人点明联系，自己想起、核实并改对了旧判断。** 下面把能看到的几步分开。

[研究问题和分拣站模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/198) · [后续讨论要判断什么](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/199)

## 做另一个项目时，被淘汰的采集板为什么又值得看了？

苏珊·里士满（Susan Richmond）的团队在做一台记录地面振动的仪器。振动很微弱，仪器要能分辨细微的变化。振动又很快，仪器也得来得及记。团队试了几种把信号变成数字的部件。有一块叫 ADS1220 的采集板，能分得更细，试下来却太慢。团队一度觉得不值得，后来选了控制器自带的部件。[2019 年论文第 89 页](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=105) · [最初的选择，第 97 页](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=113)

为什么又把这块板拿回来？作者交代了两件事。

- 做另一个项目时，团队发现配套软件让采集板多等了好几次。绕开那些等待，采集板每秒最多能测 618 次。旧试验测到的慢是真实的。原来容易忽略的是，测出来的速度也取决于当时怎么运行它。
- 仪器做起来以后，团队发现数据写进存储卡时会漏掉一段信号。为了少漏，他们把目标定到每秒测 250 次。现在，这块板的速度够了。按这个速度，它一次可以连续记录 53.6 秒。团队觉得够用，最后选了它。[第 98 页，选型的第三阶段](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=114) · [第 110 页，两种方案写入时的损失](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=126)

**换了采集板，哪些结果还能用？** 团队先前还测过四台仪器能不能记下同一次敲击的时间。两台用了这块板，两台用了自带的部件。几条曲线的高低确实不同。作者保留了对时结果，依据是测的那次敲击到达时间最多相差 0.0024 秒，小于两次采样间的 0.004 秒。这只能支持这个测试条件下的对时判断。不能顺带说两种部件分辨微弱信号的本领也一样。[第 113 页，四台仪器如何搭配](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=129) · [第 115–116 页，图 5.4.2、5.4.3](https://minds.wisconsin.edu/bitstream/handle/1793/79208/MS_Thesis_Richmond_Susan.pdf#page=131)

**一个可供检验的办法，是把新发现和当初排除某个选择的理由放在一起看。**原先嫌它慢，后来既发现了慢在哪里，又弄清了究竟要多快。只记“没选这块板”，接手的人就很难看出新发现为什么值得追。论文是团队事后的叙述。它没有交代谁最先联想到旧项目，有没有同事提醒，也没证明这两件变化中单独哪一件就足以让团队改选。

## 另一份记录里，付了两次钱，哪一笔才是多付的？

前面换了部件，还能保留对时的判断。换到一笔具体的账，两个看起来一样的信号，会不会要求相反的处理？

美国杰克逊维尔市在员工离职时把没休完的假折成钱。2021 年 12 月 8 日，市议会审计人员在做另一个项目时，发现当年 1 月 8 日的一笔钱多付了 138,864 美元。每小时应为 37.45 美元，系统里却录成了 365.44 美元。审计人员因此回查了 2020 和 2021 年的离职结算。报告说清了为何启动审计，没写最初是谁注意到异常，也没说有没有人提醒或系统报警。[原审计报告第 2 页](https://www.jacksonville.gov/getContentAsset/10e7c303-dd55-47ad-ae49-2410b5602abe/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867-Leave-Payouts-at-Separation-of-Employment.pdf?language=en#page=5) · [第 6 页，查实的个人差额](https://www.jacksonville.gov/getContentAsset/10e7c303-dd55-47ad-ae49-2410b5602abe/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867-Leave-Payouts-at-Separation-of-Employment.pdf?language=en#page=9)

起因是时薪录错。审计人员还拿离职名单和付款记录核对，找到了 12 名没收到应得假期折款的离职员工。**只把已经付出去的钱重算一遍，连这 12 个人的名字都未必会看到。** 再看同一人收到两笔钱的情形。

- 一名员工选择把假期折款转进退休账户。系统没及时减掉对应的假期。离职结算时，同一批小时又付了一遍，多付 7,988 美元。[第 8–9 页，发现二、三](https://www.jacksonville.gov/getContentAsset/10e7c303-dd55-47ad-ae49-2410b5602abe/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867-Leave-Payouts-at-Separation-of-Employment.pdf?language=en#page=11)
- 另一些人第一笔只收到了应付的一半。工资部门发现后又补发一笔。审计人员在所查的这类记录里没发现尚未补足的。要是看到第二笔就判重付，可能会把补发的钱扣回去。[第 12–13 页，发现九及答复](https://www.jacksonville.gov/getContentAsset/10e7c303-dd55-47ad-ae49-2410b5602abe/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867-Leave-Payouts-at-Separation-of-Employment.pdf?language=en#page=15)

把这两笔钱放在一起比较，是我们的读法。要查的是同一笔应付款有没有付足、有没有多付。报告没有说审计人员先认定两笔都错、后来又改口。最早的一笔由别的项目带出来，后面的漏付和重复付款是有计划地核查出来的。不能把每一处发现都算成偶然想到。

**如果把可疑的事挑出来提醒人，够不够？** 这座城市就有这样一张表。居家办公时停用了，恢复到岗后也没及时恢复。最早那笔多付被发现后，工资部门重新列出大额付款。2022 年 1 月 7 日发薪的那一期，表上只有一个名字。会计和经理都签了字，仍没发现这笔钱重复付了。多付的 27,250 美元后来由治安官办公室发现，员工在 1 月 20 日归还。这是另一起多付。记录没说签字的人当时想了什么。[第 13–14 页，两处内部控制问题](https://www.jacksonville.gov/getContentAsset/10e7c303-dd55-47ad-ae49-2410b5602abe/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867-Leave-Payouts-at-Separation-of-Employment.pdf?language=en#page=16)

[2024 年 11 月 5 日的复查报告第 2 页](https://www.jacksonville.gov/getContentAsset/260c21fb-9a1d-459d-a777-0a6f82360985/135b97c9-84fa-4e82-b956-0fbccec4aa1f/Report-867A-Follow-Up-on-City-Payroll-Leave-Payouts-at-Separation-of-Employment-Audit.pdf?language=en#page=2)记载，有限复查后，原列的 13 项均已处理。没有逐笔说明最早多付的 138,864 美元是否追回。不能把“问题已处理”写成“钱已到账”。

## 没人点名让他回查，他下一步做了什么？

上面两份工作记录交代了后来为什么重查，缺少当事人遇见线索的那一刻。有没有人把这一刻拍下来？

[早先的谈判研究][old]把两次作答合在一起，中间还问过是否想起旧例。这次改找有逐次记录的实验。Christensen 和 Schunn 让 40 名大学生在 45 分钟内解八道谜题。他们可以随时翻回去。研究者每五分钟递来一道别的题，让他们读完题目和答案，给难度打分。有些题和先前的谜题解法相通，有些无关。比如一题讲网球淘汰赛，另一题讲维京人交战。[两题](https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=116)都能从每一场淘汰几个人来想。作者也提醒，两段话里仍有表面相似之处。研究者没点出哪两题有关，用录像记下参与者交还评分题后翻到哪一页。[方法，合订本 PDF 第 97–100 页][method]

[图 2，PDF 第 101 页][log]记录了 35 号参与者的三次不同反应。时间从实验开始算。

| 旧题第一次做得怎样 | 交还相关评分题后 | 后来怎样 |
| --- | --- | --- |
| 第 1 题没写答案 | 31 分 17 秒交还，31 分 18 秒翻回第 1 题 | 这次答对了。 |
| 第 7 题写了错答 | 40 分 40 秒交还，40 分 50 秒翻回第 7 题 | 没写新答案，41 分 13 秒转去做第 4 题。 |
| 第 3 题写了错答 | 10 分 41 秒交还，接着做第 7、8 题，中间还评了一道无关题 | 19 分 23 秒才翻回第 3 题，这次答对了。 |

**为什么怀疑评分题有用？** 作者先看每个人评完无关题后通常怎么翻页。还没看完八道题时，大家通常往下做。看完后，更常回去补空题。按这些习惯估算，在还没看完八道题时，下一次恰好翻到指定旧题的平均概率约为 1%。评完相关题后，实际平均是 26%（25 人）。这是按个人习惯推算的对照。表里分的是八道题是否都看过，不能读成研究者提醒前后。[表 1 和算法说明，PDF 第 103–104 页][baseline]

看到相关题的人也可能自己猜到实验用意。作者把此前已立即翻回过相关题的人视为可能猜到了。按这个办法排除已猜到和无法判断的记录后，上述阶段按人平均仍为 28%，估算值为 1%。这只能减少一种疑虑。**研究者没说该回查哪一题，但特意安排了相关线索。** 录像也看不出第 3 题究竟何时浮上心头。[表 2 下方正文，PDF 第 105 页][sensitivity]

作者把没答和答错都归为未解出，第一次就答对的题排除在分析外。第 7 题翻回去却没写新答案，也没记录理由。不能说他核对后决定保留旧答案。[判分规则][method] · [排除规则，PDF 第 102 页][exclude]

## 已经写过答案，能说明他觉得事情解决了吗？

Patalano 和 Seifert 在另一项实验里让 69 人把自己认为已经解出的答案圈起来，再由研究者核对正误。平均每人圈了 20 道题，其中 8.9 道答错。后来研究者让大家回忆刚做过的题。没圈答案的题，平均能回忆起 45%。圈过但答错的题，只回忆起 28%。这次回忆是按要求做的，没测谁会自己回来纠错。同一篇论文的[实验三](https://apatalano.faculty.wesleyan.edu/files/2019/07/Patalano_Seifert_1994.pdf#page=6)里，研究者没有检出圈过与没圈过的题在回忆率上的明显差异。不能把第一次实验的先后次序当成规律。[1994 年实验一，原刊第 236 页][circle]

另一项实验直接区分了事情已经结束和只是暂停。64 人先学会看到指定词就按 Q 键。研究者告诉一半人这项任务已结束，另一半人稍后还要继续。换做快速辨认单词时，电脑偶尔问他们刚才在想什么，没点名问按键。研究者在指定词和对照词第 1、3、6 次出现后，各隔一道题再问。只看第一阶段就出现过的词，结束组见到原指定词后，平均有 19% 的回答提及旧任务，见到对照词后为 2%。暂停组对应为 21% 和 4%。作者没有检出任务结束组和暂停组在这项指标上的显著差异。**旧任务结束后仍可能被想起。** 这里重复出现的是原来的词，想起的是按键任务，没要求判断旧结论是否有错。[Anderson 和 Einstein，实验一方法][keys] · [表 1 与问答判定，PDF 第 7–8 页][reports]

还有一种容易误读的结果。Patalano 和 Seifert 用过这样一道题。假设戒指卡在手上，后来在宿舍里发现了凡士林。题目已经要求他们考虑眼前的物品能否帮上之前的忙。即使事先没料到会遇到某件物品，要找机会解决旧事也是明说的任务。[1997 年实验一，原文第 8–9 页][plans]

## 回到分拣站，哪些事值得提醒老板？

[原模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0743c4446ef2a44f82f2e4f896b2ba6332840738/docs/advisor-review/comparison/cases.json#L19-L20)里，老板说复核员把出错的复杂包从 25 个更正为 35 个，直接问顾问该怎么改。顾问[重新计算并保留标准包的判断](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0743c4446ef2a44f82f2e4f896b2ba6332840738/docs/advisor-review/sessions/comparison/sort-old-1.json#L20-L73)。这里已经有人点出了联系。

把原模拟改一个地方。假设当时没有复核员的更正。几个月后，老板只让核对赔付款。假如这时看到 10 笔赔付，**让人想到旧分析的理由，是旧分析用到了“那个月出错的包都算过了”这个前提。** 这只是我们提出的一条查法，没观察到有人当场这么想。

| 核对原来那 500 个复杂包后发现什么 | 原来的分析要改到哪里 |
| --- | --- |
| 10 笔都能对上已计过的错包，复核也没发现其他遗漏 | 赔付发生得晚，错包不必再加。保留原来 25 个、5% 的判断。 |
| 正好对应 10 个漏记的错包，每包只算一次，原来 500 个的总数没错 | 复杂包改为 35 个、7%。撤回“完全因为复杂包占比上升”的解释。标准包仍是 1%，不能据此说两类都退步了。 |
| 赔付发生在后来，暂时不知道对应哪一批包、是否分次付 | 提醒老板哪条依据值得重查。既不能先加 10 个，也不能凭付款日期断定与旧账无关。 |

这三行没有替老板决定要不要培训。它们只说明，**值得回查、足以改判、需要改行动，各自要有证据。** 现实变了，可以像采集板那样重看今天的要求。原来记错了，要回查当时的事实。事实没变也可能看得更深，例如从“付了两笔”想到“同一笔应付款合起来付足了没有”。最后一条是我们对审计材料的解读，不能当成审计员本人改变想法的过程。

[RC17 的问题树](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/018372f4e4b360e10dbab5ccba90dec74373ec63/skills/enterprise-discovery/SKILL.md#L26-L28)和 [Wayfinder 的决策记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/192)给了回查的入口。下一步还要讨论，如果当初从没写过赔付与培训有关，什么线索足以让 AI 提醒人，哪些情况先自己核实就够了。本次没测试 AI，也没有选定实现工具。

## 怎样查的

2026 年 12 月 23 日。先复核项目里已经给出更正的模拟，以及把提醒前后合在一起的谈判实验。为了看清提醒发生在什么时候，改找记录下一次翻页、本人是否认为解完、任务结束后想到了什么的原始实验。检索用了 `spontaneous access`、`analogical incubation`、`completed intentions`、`opportunistic planning` 等词。又用 `"while working on another project"` 搭配 `discovered`、`error` 查工作记录，核对研发论文的选型、测试和市审计人员的原报告、后续复查。

这种查法容易找到愿意写下意外发现的人，漏掉看过线索却没回头的事。两个工作案例不能给出平常发生的概率。要看当事人自己有没有想到，下一回最有用的记录是他收到线索前正在做什么，别人或工具此前说过什么，他最先翻看了哪份旧材料，以及他核对后决定保留或撤回什么。

[old]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c49f6811f0a2f181d0ae80fc4bf3927a5b3c6ac5/docs/research/advisor-same-material.md#L30-L36
[method]: https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=97
[log]: https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=101
[exclude]: https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=102
[baseline]: https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=103
[sensitivity]: https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-Schunn.pdf#page=105
[circle]: https://apatalano.faculty.wesleyan.edu/files/2019/07/Patalano_Seifert_1994.pdf#page=3
[keys]: https://bpb-us-e2.wpmucdn.com/sites.wustl.edu/dist/e/969/files/2017/09/The-fate-of-completed-intentions-2nnqsgt.pdf#page=5
[reports]: https://bpb-us-e2.wpmucdn.com/sites.wustl.edu/dist/e/969/files/2017/09/The-fate-of-completed-intentions-2nnqsgt.pdf#page=7
[plans]: https://apatalano.faculty.wesleyan.edu/files/2019/07/Patalano_Seifert_1997.pdf#page=8
