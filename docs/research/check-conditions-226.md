# 一项演练没通过，维基媒体为什么允许先跳过，又要求切换前补测？

维基媒体准备把编辑工作从弗吉尼亚州转到得克萨斯州。演练时，两地还没准备好互传更新。一项检查因此没通过。我们猜团队会等条件齐备再测，检查规则照旧。**后半句猜错了。团队把一次演练拆开安排。早期可以先跳过这一项，正式切换前必须补测。** 这样既能提早找出别的问题，又能在切回原地还来得及准备时，查清更新能不能传回去。

这改变了[对原问题的判断](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/226)。如果只看后来做没做检查，就会漏掉负责人改变了哪些选择。还要看谁能决定先做哪部分，谁坚持保留哪项要求，以及决定发生在结果出来之前还是之后。

## 两人先商定新安排，Goubert 改了手册，三个多小时后才补测

2023 年 2 月 14 日，演练负责人 Clément Goubert [通知各方](https://lists.wikimedia.org/hyperkitty/list/wikitech-l@lists.wikimedia.org/thread/QXNSWHT7G2TUZRTYKLOGJR7IHEAHXWK7/)，3 月 1 日切出，4 月 26 日计划切回。团队要检验常用地点出大问题时能否继续服务，也要给当地留出维护时间。读者仍能浏览，编辑者预计有几分钟不能保存。盲题补充了回切计划，没给维护目的。猜到按期往返，只算预期计划会落实。

2 月 22 日，[演练日志](https://phabricator.wikimedia.org/T330271#8636655)记下一项检查没等到预期信号。Goubert [当天提出](https://phabricator.wikimedia.org/T330302)两个办法。可以提前让两地互传更新，也可以在演练中模拟检查结果。他当时已指出缺什么。我们预判后来有人告诉他条件齐备，才使他改看先前的失败。这个理由缺证。

2 月 27 日，数据库同事 Marostegui [在 11 时 04 分回复](https://phabricator.wikimedia.org/T330302#8648213)，该准备的地方都已就绪。这原本就是切换前几天的工作。未见为演练提前或扩大范围的安排。盲题截在 [11 时 05 分 Goubert 追问](https://phabricator.wikimedia.org/T330302#8648217)能否跳过或模拟。以下均为世界协调时。

- [11 时 08 分](https://phabricator.wikimedia.org/T330302#8648231)，Marostegui 坚持切换前要真测，特别提到切回。他接受晚些测或注明限制。预判猜对了保留实测，漏掉他最看重的切回需要。
- [11 时 16 分](https://phabricator.wikimedia.org/T330302#8648260)，Goubert 提议等条件具备，把暂停和恢复写入两项接着试。[同事同意](https://phabricator.wikimedia.org/T330302#8648263)，请他写清先决条件。11 时 23 分，Goubert [报告已改手册](https://phabricator.wikimedia.org/T330302#8648286)。[两次编辑的时间](https://wikitech.wikimedia.org/w/api.php?action=query&prop=revisions&titles=Switch_Datacenter&rvstart=2023-02-27T11:24:00Z&rvlimit=4&rvprop=ids%7Ctimestamp%7Ccomment&format=json)是 11 时 20 分 56 秒和 11 时 22 分 33 秒。[手册前后两版](https://wikitech.wikimedia.org/w/index.php?title=Switch_Datacenter&diff=2056564&oldid=2056180)保留提前三周演练的安排，新增先跳过、后补测的规定。这次是先做了却没通过，以后才允许缺条件时先跳过。我们把推迟演练和跳过检查分开考虑，漏掉了两者可以搭配使用。
- [14 时 34 分 18 秒开始](https://phabricator.wikimedia.org/T330302#8648910)，[14 时 35 分 54 秒完成](https://phabricator.wikimedia.org/T330302#8648916)。两条日志相隔 96 秒。看不到两组人的总工时，也不能据此说公众停写了 96 秒。[14 时 36 分 Goubert 确认结项](https://phabricator.wikimedia.org/T330302#8648922)。下午的结果支持结项，无法解释上午改手册的决定。也没找到两人据此批准整个切换的记录。

另一次失败能检验我们有没有把不同问题混在一起。2 月 22 日，恢复编辑的工作只顾到一地。[事后回顾的影响和时间线](https://wikitech.wikimedia.org/wiki/Incidents/2023-02-22_read_only)估计部分编辑者约 54 分钟无法编辑。处置期间全站约 2 分钟不能编辑。两数覆盖人群不同，不能相加。两地都有设备，处置时仍会一起受影响。

我们猜以后要等两地都确认恢复才结束。[当日登记](https://phabricator.wikimedia.org/T330300)和[次日合入的修改](https://gerrit.wikimedia.org/r/c/operations/cookbooks/+/891266)显示，团队确实改了恢复编辑的做法，让恢复动作覆盖两地。这排除了只把现场恢复的解释。没有材料证明新增了“两地都确认才结束”的验收要求。这一细节不计命中。也没人说是这次编辑受阻才促成另一项补测。

## 原先说要切回，后来切回了吗？

[4 月 24 日的现场记录](https://phabricator.wikimedia.org/T327920#8800782)还留下一个可查的后续。回切前两天，同一位操作人员又报告暂停和恢复写入的测试成功。能看到同类工作再做了一次。仅凭这条日志，分不清他是照着新手册做，还是自己记得上次的教训。若那次条件早已齐备，沿用旧办法也会测。要检验手册是否让接手人学会判断，最有用的是另一位值班人首次遇到条件不足时，查了哪一版、先做了什么、后来有没有补测。

[3 月 1 日切出](https://phabricator.wikimedia.org/T327920#8656933)后，得州承担主要工作。[4 月 26 日切回](https://phabricator.wikimedia.org/T327920#8807578)也如期完成。[年度记录中 2023 年的两次停写](https://wikitech.wikimedia.org/w/index.php?title=Switch_Datacenter&oldid=2491838#2023_switches)分别是 1 分 59 秒和 3 分 1 秒。两次都在预告的几分钟量级。缺少总费用上限、逐笔编辑结果，也没有常用地点突然失效时还能等多久的约定。能确认团队有意保留回切机会，也确实按计划用过。紧急时能否及时改选，仍待查。

## 首轮航天记录给这次判断加了哪些限制？

首轮预测者认出了三段经历。好奇号最终能否送样、有无换机及分工，旅行者一号有无换用和再换原因，都只作旁证。下面另核对他不知道的细节。航天材料和维基媒体之间不能互相补出当事人的理由。

**好奇号增加了送样量，照片最先改变的是日期。** [第 2063 至 2066 个火星日的计划](https://science.nasa.gov/blog/sol-2063-2066-sample-drop-off-testing/)已安排试投。第一次往矿物分析仪送入的 Duluth 岩粉不够。[盖上试投的照片显示量少](https://science.nasa.gov/blog/sol-2067-tis-the-season-to-be-dusty/)，团队把正式送样推迟到下一份计划。研究者猜中加量，没预见延期和降低投放高度。[下一份计划](https://science.nasa.gov/blog/sols-2068-2069-triple-delivery-for-chemin/)综合几次试验和首次送样，把一份改为三份。不能说单凭照片算出了三份。出粉少、途中被风吹走或落偏，仍分不开。

[仪器论文第 6 至 7 页及表一](https://ntrs.nasa.gov/citations/20205001823)（[作者接收稿](https://ntrs.nasa.gov/api/citations/20205001823/downloads/Rampe_etal_VRR_mineralogy_main_text_revised_tracked_changes_accepted.docx)）记载首次没装满，首夜数据没用来制作分析图。第二次装满，同一岩样取得矿物分析结果。原来的筛分定量装置仍用不上。[工程团队改用机械臂并做地面试验](https://www.jpl.nasa.gov/news/curiosity-tests-a-new-way-to-drill-on-mars/)，付出了设备和人力。能确认原来的一步省掉了，也能指出为此创造的条件。误差、耗样和耗时是否与旧法相当，尚无依据。

**备用机曾经检查过，到接手时仍要准备。** 题面漏了[2014 年停发新指令两天](https://www.jpl.nasa.gov/news/nasa-mars-rover-curiosity-nears-mountain-base-outcrop/)由备用的甲机异常引起。不能当成两机都正常时主动花的预防成本。2018 年乙机出问题，[团队又用了约一周准备甲机](https://www.jpl.nasa.gov/news/curiosity-on-the-move-again/)。10 月 3 日换机，[10 月 19 日已有甲机相机的图像](https://science.nasa.gov/blog/sol-2204-curiosity-science-is-baaaack/)，据此舍弃[后来通报](https://www.jpl.nasa.gov/news/curiosity-resumes-operations-after-switching-computers/)所说乙机一直用到 11 月的概述。

预判偏向继续用先稳定的一台，低估了团队早就想用回容量更大的乙机。到 2019 年 3 月，甲机三周内两次重启，乙机也已修整，团队才决定换回。[排查乙机还挤掉了部分观测](https://science.nasa.gov/blog/sols-2265-2275-curiosity-planning-for-the-holidays/)，不能全算在保留备用机头上。两机都可靠时会怎样选，这次分不清。也未查到先完成一轮小规模科学数据存取验收才恢复常规工作的证明。[2013 年另一次进入保护状态](https://www.jpl.nasa.gov/news/new-curiosity-safe-mode-status-expected-to-be-brief/)时，备用机可用却没换。工程师很快辨明原因，缺少明确的不换机决议。

**旅行者一号换回了同类设备，触发原因变了。** [2017 年通报](https://www.jpl.nasa.gov/news/voyager-1-fires-up-thrusters-after-37-years/)写的是试验和来年计划。[2019 年补记](https://www.jpl.nasa.gov/news/a-new-plan-for-keeping-nasas-oldest-explorers-going/)明确正式换用在 2018 年 1 月，优先于[后来简写的 2017 年](https://www.jpl.nasa.gov/news/engineers-investigating-nasas-voyager-1-telemetry-data/)。原计划供暖电力不足时换回。[2024 年实际促成换回的是堵塞加重](https://www.jpl.nasa.gov/news/voyager-1-team-accomplishes-tricky-thruster-swap/)。供暖用电限制了怎样换。团队另调供暖，放弃暂停科学仪器的提议。未见 2018 年供暖挤掉其他工作的记录，这项预判不能算中。

还有一个容易忽略的界限。[2025 年另一项任务](https://science.nasa.gov/blogs/voyager/2025/05/14/nasas-voyager-1-revives-backup-thrusters-before-command-pause/)需要探测器绕自身轴线转动。能用来对准地球的航线修正装置，不能接替这个动作。另一组设备的加热器恢复，也不能证明它后来在故障中接替了工作。这条事后补查只用来说明适用范围。

## 四项解释各能用到哪一步？

1. **省去要求，部分支持。** 岩粉案例保住了对同一岩样做矿物分析的功能。维基媒体只把检查挪到后来。若旧条件下早已有合格结果，应改查为什么迟用。
2. **查证改变原工作，部分支持。** 照片改变送样日程，演练失败后的讨论改变手册，补测结果影响结项。若有更早已定且不再重审的安排，就撤回对应的归因。
3. **用上失败的教训，支持到具体条件。** 缺前提时可以跳过，具备后又实测。编辑受阻另改恢复范围。若以后条件齐备仍一律跳过，要查人有没有见过规定，或规定是否又改了。
4. **保留改选机会，计划内有据。** 事前意图、期限内能否承担、实际换用要逐项查。两地同时受阻时，不能只凭有第二个地点就认定能立刻接手。要把判断扩到突发事件，得找到同一故障下的可用状态、允许中断时间和实际代价。

实际改善见于按期往返及取得矿物结果。人的掌控见于两位同事能改演练安排，谁有权取消整次切换仍不明。手册留下了可传给别人的经验，缺新人独立使用的记录。工具能改变恢复范围，也可能让两地一起受影响。要判断个人成长，还缺同一个人后来无人提示时辨别例外的证据。

## 怎样选材和复核

分支 `research/check-conditions-226`，依据[题面列出的四项预期](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/226)。[首轮匿名材料与预判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/390b7837dc9f7ae4b465ba85bb1f4aac6ee79d83/docs/research/check-conditions-226.md)先行固定，补充轮见[两轮匿名材料与事前预判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ac61b74a6d819dee56e8938dbf36ed1df7ef9887/docs/research/check-conditions-226.md)。整理者知道后续，另由未读结局的人做补充轮。上述修订不能回算为事前命中。

整理者按任务名、人物、机构、文档编号和数据对象检索旧研究稿、历史版本及汇集的旧材料，未见本次事件或数据。首轮从美国航天局和喷气推进实验室的任务日志按火星日追到仪器论文。另一钻点同时变了岩石和钻法，剔除。好奇号两段共用一辆车，三段同属一家管理机构。补充轮用 datacenter switchover、live test、switchback 查维基媒体公开记录。[另一场演练](https://phabricator.wikimedia.org/T285803)缺少可区分的后续选择，未选。沿同一次轮换核对讨论、手册差异、邮件和现场日志，多份记录只算一例。以上是按证据能否对接选例，不能估算成功率。
