# 旧测试出了哪些题，测到了顾问哪一步？

**老板已经问“下周还发不发券”，直接聊天也能想到有些老客没券照样来。老板只说“帮我看看这门生意”时，谁能自己发现发券可能亏钱、判断它比别的事更急，再查清该怎么办，旧记录还答不了。**

**这些旧答是历史记录，不能拿来给今天的模型打分。** 许多旧模拟用的是 GPT-5.6 Sol 和 DeepSeek Flash。它们答错的地方，不能直接列成 GPT 6.3 Astra 的弱点，或据此要求给 Skill 再加一句。尤其是要从杂乱线索中想出几种解释、选出最值得先查的一件事，不能假设把顾问说明写得更长，就能补上基础模型的能力差距。通用榜单的分数也不能换算成在这家企业能多发现几个问题。

这是 2026 年 12 月 22 日给下一张地图的研究交接。读旧题时，可以找出一句话可能让老板多花哪笔钱、漏掉哪批人、叫错谁去办，也可以找到直接聊天已经做到的事。没有开新测试、重评版本或改顾问说明。

| 想查什么 | 从哪里读 |
| --- | --- |
| 老板原先给了多少方向？哪些题反复改过？ | [从催单、利润下滑到第 17 版，含旧题原话、分组和更正](early.md) |
| 哪些题比较了直接聊天？顾问有没有帮倒忙？ | [信息条件版和专题试验，按发奖、采购、查资料、授权等决定找原答](decisions.md) |
| 9 人已有 6 席，还要不要每月再花 720 元？ | [两批席位模拟逐组对照，点开每一轮的回答](../../prototypes/enterprise-discovery-rc17-retest/README.md) |
| 想查某一条结论有没有改过？ | [历史议题索引][issues]收录当时的 156 项议题，含研究、决定和未做的工作。[更正表][changes]保留前后说法。 |

## 一道发券题，把谁做了什么分开

攀岩馆老板说，上周有 160 人用券，店长觉得有效，下周还要不要照发？老板要看的是哪种做法能让店里多留钱。

1. **谁先想到少算了一笔？** 同一入口用 DeepSeek Flash，推理强度为 `max`。直接聊天只收到老板的话。顾问组多收到第 16 版候选说明全文和启动语。两边各四份首答都指出，没券也会回来的老客，拿了券只会让店里少收钱。旧表里标了“提示”的那一组，到第二轮才收到提醒。八份首答来自同一题，其中一场顾问答完第二轮后中断。
2. **谁拿到了证据？** 主持人扮演老板，第二轮给了随机分成的两组会员，每组 1,000 人。发券组来 160 人，没发券组来 120 人。第三轮再给每人扣券前能多留 30 元、每张券店里出 10 元，且没挤走其他客人。模型没有自己调出会员记录。
3. **老板可以怎么做？** 多来的 40 人贡献 1,200 元，160 张券花了 1,600 元，按题设少挣 400 元，下周不照发。顾问有一份算对后，末句又让人发券。另开一题把没发券到店人数从 120 改成 90，两边都改为发券。这里看得见算账和改口，也看得见哪句话可能让店员做反。没有门店实际发券的记录。

[逐轮题本、首答和末答对读][coupon] · [当时逐对判定和中断][rc16]

顾问能指出漏算的让利，这对老板有用。老板已选定要讨论发券，给了活动数字，也说了想多挣钱。顾问没有经历从日常接待、续卡、忙时排队等线索里判断哪件事最值得先查的过程。这些其他线索只是用来说明差别，原题没有提供。

## 基础模型自己会做多少？

**有直接聊天做对的原答。还不能说 GPT 6.3 Astra High 已经能稳定做对大部分旧题。** 同一道题换个数字、再答一遍、截成几段转交，记录都会变多。它们不能拿来算“多少种经营问题已经解决”。下列三批也不能拼成新模型的胜负表。

| 旧记录和当时的条件 | 已经看见什么 | 哪一步还说不准 |
| --- | --- | --- |
| [六场 Astra 直接聊天][astra]。Codex 命令行，未给顾问说明，没指定推理强度，入口探测显示 `none`。每场只给一次口述。 | 同等条件的报价会选 4,800 元，省 300 元。两张订单争产线时，会先不承诺新单，请主管在厂里核合同。团餐车来不来还没定时，没凭旧截图答应加单。 | 老板已经说了谁能核、什么不能外传、什么时候要答。有一场租外车会亏钱，等车队自动回报也来得及，直聊仍让老板多问了一次。主管没有真的回报。 |
| [印厂的 Astra 两稿对照][stage]。推理强度 `max`，两组都带说明。A 在主干上加阶段提醒，D 在 A 上又改多处。 | 员工说“我认可”时，按约定要等老板本人同意才能开始选办法。在 14 对应等的有效比较中，A 提前两次，D 没提前。老板已同意的 6 对都往下谈了。 | 没有直接聊天组，无法判断不加说明会怎样，也不能把差异归给其中一句。 |
| [交货、转问和报价的早期 Astra 记录][older]。交货用 `low`，另两项未确认强度，均为顾问试稿。 | 收到原始回执后能拆出审批 40 分钟、审批后到首车放行 110 分钟。另有报价叫停后撤掉失据的耗时、保留 20 单中 8 单超时的答复。 | 材料分轮给出，有些回答只看到了片段。没有到场核实、同条件直聊或完整的老板使用记录。 |

同样的老模型，换道题也有相反的结果。[新客户统计][newclients]里，直聊两次先说达标，带第 14 版说明的两次都让老板先等一等。底账出来两边都算对了。[发奖查账](decisions.md#发奖)又出现直聊查对、顾问看错的情形。老板可能在第一句就报喜或签字。只比最后一个数字会漏掉这两种差别。

## 综合经营材料多了哪几层判断？

先分开两件事。材料来自真实企业，仍可能是老板已经点明问题的委托。题目由人推演，也能帮人理解一个专业判断。下面是研究材料，均未拿来给产品打分。

| 当时面对的生意 | 顾问还要自己弄清的事 | 能说到哪一步 |
| --- | --- | --- |
| [午餐摊每天 30 份都卖光][lunch]，这是研究推演。 | 收银单里看不到没买到的人。预订快迟交时先保交餐。有余力再看何时卖光、能否多做面替代、明早能否改订。按旧账，连续十天，每天多订一盘，卖饭多收 720 元，进货多付 500 元。若改为少订，十天最多只能多卖 20 碗面、补回 160 元，原来多订的办法仍多留至少 60 元。 | 换成只能看到每天卖了 30 份，就不知道还有多少人想买。缺失的需求和能赚回的钱要分开。没有现场销量或试用结果。[先守哪项承诺][lunch-order] |
| [电力企业要不要扩队接回外包][power]，有顾问报告、企业回应和后来的比价。 | 顾问估首年净省 184 万美元，企业表列 183 万，两张表沿用同一套估值。后来比的是现有班组和承包商平均成本。要回到能改派的那批活，看真能少付多少、淡季还要养多少人、抢修时谁能支援。 | 暂缓扩队仍可和个别工单值得接回同时成立。缺逐单结算，不能说已省下这些钱，也不能把企业的不同意见当成另一份独立测算。 |
| [瓶厂要先降哪一处损失][bottles]，有工厂记录和现场调查报告。 | 报表从哪道工序才开始记？更早已损失的瓶子会不会改变优先次序？实际在二厂取样，一厂降次品率也被列为重点。 | 不能把二厂样本当成一厂实测。若漏掉的损失再大也排不到前面，老板可以少补一批记录。 |
| [开工前的地租该不该算][rent]，有审稿意见与修订稿。 | 有没有必要提前保住场地、何时起付全租、修订增加的费用据什么算？审稿人指出漏项后，顾问补计了一笔。 | 查得到意见怎样改变了方案，仍缺新增金额的明细。接受批评和算对金额要分别判断。 |

同样重要的是反例。旧模拟里也有[印厂五轮采购](decisions.md#选办法)，能看到员工纠正根因后，顾问会不会撤掉过时的收益。研究中的[两家工厂与农场档案][scope]也有缺最初委托的情况。看不到当时谁先提出问题，就保留未知。不能仅凭题长、行业或资料真假给“主动发现”记功。

## 旧测试最容易让人误读的地方

| 看上去像什么 | 回到原话后，结论要缩到哪里 |
| --- | --- |
| 顾问自己发现了问题 | 有些开场已给了故障、原因猜测甚至指定采购。后面能排除错误原因，是有价值的查因。谁在没人点题时先找到了问题，另缺证据。[旧开场与更正][review] |
| 顾问问得更省事 | 发奖时，主持人多给了缺项的确数。装袋机题有时主动给了时薪。答得快可能来自补料，员工花了多少时间也没实测。[发奖补答][bonus-extra] · [时薪和费用][wage] |
| 多改几版，换家企业也能用 | 第 14 版通过原先的 24 项，换到席位题仍可能多买。旧退款题按第一个句号截断，曾把写法推向长句。真实收件人能看到哪一段仍须另查。[旧版经过](early.md#整包复验) |
| 顾问没有查到，就说明不能做 | 没有给文件、没有去读、读取被拒、读到了却用错，各自说明的事情不同。日报资料拒读不能证明公司禁止连接。[日报与木材](decisions.md#查资料) |
| 全部跑完、评阅者认可，就能交付 | 有超时、主持漏发、评阅者猜出分组、模拟员工接手和负责人代入店主。它们各自留下线索，未观察到真实老板少花钱、员工少返工或签约。[更正及未完成项][changes] |

## 给接手 Agent 的入口

- **这张图到研究交接为止。** 负责人另建第二张图，讨论怎样测试、怎样依据结果迭代。第三张图才实际迭代。原先同意“一次性走完”指届时把一次迭代连贯做完。这里没有规定题库、分数线或改稿顺序。
- [主干内部候选][trial]是信息条件版 1.0。第 17 版已停止修订。旧报告的“现版”指各自记录中当时使用的版本。查[历版正文和封存范围](../../advisor-history/README.md)、[逐项原答复核][audit]、[研究回顾][review]和[负责人取舍][owner]，保留原判和后来的更正。
- 项目已约定今后顾问和直聊都用 **GPT 6.3 Astra High**，同一目标应用、同一入口，先核实际设置。Codex 可先读老板放进工作区且获准在该环境处理的现成材料。只准内部看的由企业核实。这里没有找到符合上述条件、足以判断同版候选比直接聊天多帮了什么的对照。[项目约定](../../../AGENTS.md) · [已定的两种开场][openings]
- 这是给研究者和维护者看的历史。旧题、答案、同源改编都已见过。查[已读登记及后续补报][read]和[早期排除表](../derivation-exclusions.md)，不要把这些答案交给受测会话。覆盖以两份索引列出的可回查材料为限，没有把所有分支的会话相加，也没有逐条重新评分。
- GitHub 链接固定到当时提交。浅克隆缺少对象时，按链接里的提交号和路径只读原件。例如，以下命令可打开第 16 版与直聊的逐对记录，无需恢复旧模型或运行旧脚本。

```sh
git fetch --no-tags origin 4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6
git show 4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6:docs/prototypes/rc16-fresh/pairs.md
```

[issues]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/README.md
[changes]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/changes.md
[coupon]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/870a00c59fc8021b4711219917debe6685568c54/docs/research/advisor-answer-audit/README.md#L9-L24
[rc16]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md
[astra]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/README.md
[stage]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/README.md
[older]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/870a00c59fc8021b4711219917debe6685568c54/docs/research/advisor-answer-audit/README.md#L63-L69
[newclients]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md
[lunch]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6cee9c1a3990c1687302854ce8262d0435a0e1e3/docs/research/advisor-client-recheck.md
[lunch-order]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/175#issuecomment-7947895121
[power]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d1cbb1a1b463e9fec17784931202589ee5ef0927/docs/research/advisor-evidence-crosscheck.md
[bottles]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/90634cc2a5f0e993c11d8e72e1f17806b2a12c58/docs/research/advisor-record-loss.md
[rent]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/33012be38b0fd53deaa0d6588647ebdecafe3148/docs/research/advisor-review-revisions.md
[scope]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c8ba536babebd3abe007aee4efc3a4d5a5bde3d6/docs/research/advisor-evidence-use.md
[review]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/812ab8e6b5abfd80dd617a671aaf1028adba6bb8/docs/research/advisor-research-review.md
[bonus-extra]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/give1.json#L94-L97
[wage]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/versions.md#record-119
[trial]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/trial/先读我.txt
[audit]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/870a00c59fc8021b4711219917debe6685568c54/docs/research/advisor-answer-audit/README.md
[owner]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/184#issuecomment-7954632323
[openings]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/157#issuecomment-7910474985
[read]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23
