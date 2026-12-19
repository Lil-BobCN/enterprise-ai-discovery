# 各处总有一处漏改，哪一步值得花钱改？

**先拿上次漏改的一笔业务，看能不能省掉第二次抄写或计算。必须各自办理的地方，再比谁能按时改对、出错时谁能拦住，以及多花的钱究竟能避免哪几笔损失。**

[交叉核对｜哪些专业判断能补上现版从根因到可行方案之间的缺口？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/92) · 2026-12-20

## 第一轮　先把三路证据放到同一笔业务上

只知道各部门已经核实同一条规则，分散维护使变更有时漏掉。行业、工具、频率、损失和权限均未知。以下用退款举例，说明顾问怎么自己找到老板没点名的办法。企业尚未提供原单，不能据此建议签约。

本轮先固定三份原稿。下文“职业”“现场”“价值”均指以下提交，行号按原文件计。原件的发布背景、利益关系和未取得的材料见各稿对应段落。

- [职业 · 16b0a1b · 第 9–36、38–61 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/16b0a1bef7dbe860ea7dba3c3eeb33bdc8419aef/docs/research/solution-design/profession.md#L9-L61)
- [现场 · 45e81b8 · 第 9–28、30–97、99–130 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/45e81b883ac88171803dd61d632b25c92629b9ad/docs/research/solution-design/field.md#L9-L130)
- [价值 · 5dd243f · 第 7–45、47–95 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5dd243fca04e4dbb3891c8ec083e5bb02bcb12df/docs/research/solution-design/value.md#L7-L95)

### 先给老板一个能选的起点

> 上次改规则时，如果退款只需照原单退，就试着直接取原单已算好的金额，少改一个地方。如果退款还得按今天的情况重算，就把两处重复的那段算法找出来。店里断网也得办的，先试换版复核。这样每次改动仍需人手，但不用等总部在线。先让经办人就地核一笔跨期退款，看哪条路走得通。

这几条路可以分店、分步骤组合。已有承诺能定新旧单待遇，就直接用。只有承诺没定、又影响选择时，才请老板决定哪些单可等、最多等多久。下文的重放均指经授权在内部隔离副本中试算，不触发真实退款或通知。资料留在原处，另获准反馈时只报差异或无法核实之处。是否停办、补付和采购仍由企业决定。

### 1. 查漏要从哪头查？最终账单会漏掉没办成的人

**冲突。** 现场第 19、119、123 行建议从最终出单倒查，这适合问“哪些钱已经付错”。职业第 23–25 行指出，旧规则可能在出单前就拒绝申请。价值第 13 行的[江阴市市场监管局办案记述，2019-03-19，正文第 1–3 段](https://www.jiangyin.gov.cn/doc/2019/03/19/695963.shtml)还显示，同一时段另一人买了同价商品却没投诉。办案方查了销售记录，没公布第二人的全部损失。投诉、申请和账单各漏掉不同的人。

**怎样改选。** 若怕错拒，让经办人从独立于发放名单的受理记录找一笔退回或人工补办的申请，追到当时用的表或程序。若怕错付，由财务从已出账单反查。两种后果都重要才查两头，按同一申请去重。若电话补办没进系统，先把它纳入换版或保留专人复核，给线上入口加功能管不到这里。若受理和结果已能逐笔对应、没有绕行，就停查名单。只有线上记录时，线下覆盖仍未知。

这是把[中注协 2023-04-04 修订的审计证据应用指南，第 27、49、55 段](https://cicpa.org.cn/xxfb/tzgg/202304/W020230410260829897530.pdf#page=7)中查少记要换取证起点的思路，迁到[美团建设团队 2020-05-14 复盘“挑战与方案”第 1 节](https://tech.meituan.com/2020/05/14/Meituan-Security-Zeus.html)报告的绕行问题。审计指南针对财报，美团未给全量覆盖率。两者都不能证明本公司有绕行。

### 2. 只改一次，究竟省掉哪一步？

**分歧。** 价值第 7、23–27 行建议各处读一份批准记录。职业第 29–31 行进一步区分传原始数据还是传已经算过的数。现场第 15–19 行又提出，有时连第二次判断都可取消。三者所需的事实不同。请业务负责人先写清跨期单、部分退款各应怎样办，再让维护人沿同一单核对原始数、实际送入的数、所用版本、返回值和最终动作。在哪一步出现差异，就从那一步找专业办法。

| 现场看见什么 | 顾问带回哪种可试的办法，老板省下什么 | 什么会让它出局 |
| --- | --- | --- |
| 经办人照表办，改动少，岗位固定 | 用文件换发办法，撤旧表、留存档、按岗位复核。与现有纠错一起比，可能省去系统接入 | 故意留一份工位旧表，换班人照常打开，在生效前发现不了就淘汰单靠签收的做法 |
| 后一步只需已核实的原单金额 | 让退款取原单结果和依据，取消当地重算，省一次维护 | 试部分退款或跨期单。必须按新事实计价、原单不可追溯，就不能整笔照抄 |
| 各处按各自的单子重算 | 若只改门槛，共读一个获批数值。若两处还各自决定扣不扣券，共用这段计算，保留各自获批的例外 | 用扣券前后恰好分居门槛两边的单子试算。输入已对、最后动作仍错，就转查当地改写或例外 |
| 需重算且不能保证在线 | 在线处可共用已有处理点。断网营业处可从同一批准件生成带生效期的本地版本，另付分发、核验和恢复成本 | 故意留一处旧副本。若必须即时一致，当地又无法辨认有效版，先保留已获准的人工处理或暂缓相关承诺，不能许诺断网也必然正确 |

依据见职业第 17–19、29–36 行和现场第 121–128 行。[对象管理组织 2021-03 发布的决策建模标准 §5.3.3 图 5-10、5-11](https://www.omg.org/spec/DMN/1.3/PDF#page=31)给出了相同输出下前一步由谁计算的两种设计。美团上述复盘第 2 节只支持部分判断可共用。标准有厂商参与，美团是建设者，两者均未验证这家公司的退款方案。

**反算。** 按职业第 40–49 行的虚构条件，旧单按小计满 500 元复核，新单先扣券。逐一重算四笔、每笔两个入口，只共用末道判断但一处漏扣券、全按新版、按题定时点选版，分别错 1、2、0 次。520 元减 40 元能查出漏扣，540 元减 40 元恰在门槛上却查不出。前一笔同时做成新旧单，才能抓到两处一起错。具体定版时点不能照搬，见[春秋航空 2026-06-03 自有条款 §1.1(2)、§1.3.1](https://www.ch.com/News/1f0c6614727b471f95602eeb364f74d8.Html)，部分旧票后来办过变更，后续自愿退改可适用新规。

### 3. 能撤回，能否保证下一笔不再错？

**现场给出的反例。** 价值第 84 行提出退回已验证做法。现场第 89–97 行揭示还要验证旧办法接得住**已经变过的新输入**。[美国证券交易委员会 2013-10-16 和解令第 15–16、27 段](https://www.sec.gov/litigation/admin/2013/34-70694.pdf#page=6)事后认定，Knight 八台有一台漏装，卸掉其余七台的新版反而让更多订单触发旧逻辑。旧开关被复用也是条件，不能推成任何回退都危险。

**独立核对。** 我重读了 IANA 2023 年 3 月发布的 [a](https://data.iana.org/time-zones/releases/tzdata2023a.tar.gz)、[b](https://data.iana.org/time-zones/releases/tzdata2023b.tar.gz)、[c](https://data.iana.org/time-zones/releases/tzdata2023c.tar.gz) 包中 `asia` 的 Lebanon 与 Asia/Beirut 条目。当地基础时差两小时，a、c 在 3 月最后一个星期日加一小时，b 改在 4 月 21 日。4 月 2 日世界协调时中午分别对应 15、14、15 点，4 月 24 日全是 15 点。与现场第 43–54 行重放相符。[3 月 28 日发布公告](https://lists.iana.org/hyperkitty/list/tz-announce%40iana.org/2023/3/)能证明撤回，[Python 设计提案，2020-02-22，数据更新一节](https://peps.python.org/pep-0615/#behavior-during-data-updates)能解释运行中的对象为何可能仍用旧值。都不能证明某家企业装过哪版。

**改变行动。** 若错付难追回，请有权处置者在副本里让一处落后，送入切换后的单，试能否先隔离、再撤回、恢复后只处理一次。财务仅回查受影响时段和业务。今天结果相同不能排除昨天出错，版本不同也不能直接认定要赔。若旧办法接不住新单，就保留原记录、先隔离受影响部分再核销。若兼容且不会重付，回退仍可选。尚未对外使用、随时能重算的内部报表可延后纠正。老板由此能避免为局部风险停掉全部业务。

### 4. 多花的钱能拦住哪几笔？总次数和平均损失一样，选择仍会反过来

**三种证据各有用处。** 职业第 61 行提示只查会改变选择的不确定项。现场第 101–105 行里，[保山市审计局 2023-05-30 公告第二部分第 6 项](https://www.baoshan.gov.cn/info/23516/9943294.htm)的 7.42 万元中，按日超收仅 0.22 万元，约 3%。[院方 2023-04-28 整改自报二（七）第 3 项](https://www.baoshan.gov.cn/info/5710/9452674.htm)的出院提示直接针对这一类，未证明能拦下所有错误。价值第 17 行所据[美国两机构工作人员 1998-12-16 扫码检查表 V](https://www.ftc.gov/system/files/documents/reports/price-check-ii-follow-report-accuracy-checkout-scanner-prices/981216pricecheck2rpt.pdf#page=7)，促销多收中货架或单品标价错占 232/1,008，约 23%。前者是金额，后者是检查项数。两者不能相加，也都不是干预效果。

**先复算价值第 49–66 行。** 各办法均达底线、每次可避免的额外现金支出都为 250 元，照旧、改交接、复用、采购首年净省依次为 0、3,600、4,500、2,700 元。复用后余 18 次，即使采购全补上也只多省 4,500 元，低于差价 4,800 元。若确无其他收益、差价下限可靠，就停查品牌。夜班若纠正复用只能少漏 36 次，其净省降至 3,000 元，改交接领先，余量也要重算。

**本轮新增对照，数字全为构造。** 仍有 60 次，10 次各损失 600 元、50 次各 180 元，平均也为 250 元。费用和防住的次数沿用原表。为便于复算，假设采购防住的 54 次包含复用防住的 42 次，合计含全部 10 次高损失。改交接挡住其中 24 次低损失。只改变复用漏掉哪几笔。

| 仅采购能多拦的 12 次中有几次高损失 | 照旧净省 | 改交接净省 | 复用净省 | 采购净省 | 谁领先 |
| --- | ---: | ---: | ---: | ---: | --- |
| 6 次 | 0 | 1,920 | 3,240 | 3,120 | 复用多省 120 元 |
| 7 次 | 0 | 1,920 | 2,820 | 3,120 | 采购多省 300 元 |

设其中高损失有 k 次，采购多省 `600 × k + 180 × (12 − k) − 4,800 = 420 × k − 2,640` 元。逐一代入 0 至 10，第 7 次才翻转。若另收超过 300 元的普通变更费，第二行又会改选。原稿用的是每次等额假设，拿全公司平均数替代这个条件会错杀采购。

**对老板有用的查法。** 先让经办人在同一批记录上标出哪些只有甲能挡、哪些只有乙能挡。若换方案会失去原有保护，新增收益还要扣回这些损失。财务只核两边不同的可避免支出，不能把应退给顾客的钱算作收益。若最多 6 次，按本例停查。若可能是 6 或 7 次，先查争议的那一次和变更费。缺重叠记录、时限不达标或存在另证收益时，不能套用这条分界。已知错误仍须妥善纠正。

### 5. 谁能完成下一次普通变更？

[美团点评项目发起人 2017-06-09 复盘“门店审核流程”末段](https://tech.meituan.com/2017/06/09/maze-framework-new.html)说业务分析师仍需研发代写，团队放弃了那种用法。[英国国家审计署 2016-05-20 报告第 2.5、2.12、2.15 段及图 7](https://www.nao.org.uk/wp-content/uploads/2016/05/Shared-services-centres.pdf#page=23)记载普通调薪是否另收费也有分歧。按图中当期预测，单位为百万英镑，`86 + 4 − 69 − 25 = −4`，遗漏业务改造费 69 会算成正 65。既不能从一次停用判断某工具现状，也不能把预测当终身回报。

因此只有备选仍有机会胜出时，才请下次实际维护人试改一条带例外的规则，让另一人找一处预留漏项。计入等待、各岗新增工时、变更费和旧系统延付。若总部省事却让夜班错过生效时间，先改分工或淘汰该办法。若原有人手可以按时完成、报价也包维护，就删掉这笔假想负担。若强制截止会引起抢录或绕行，再比同类业务日的线下补办和错付。全自动且无人能择时，就不加这项调查。参见现场第 25–28、109–115 行和价值第 31–45 行。[证监会 2016-01-07 答记者问](https://www.csrc.gov.cn/csrc/c100028/c1001795/content.shtml)仅是政策参与方对提前交易的判断，不能据此预设本企业员工会抵触。

### 哪些还值得向外查

[国际管理咨询协会理事会 2021-10 能力框架第 9 页 D.1.1–2](https://www.cmc-global.org/sites/default/files/public/icmci_cmc002_competence_framework_version_4.0_1.pdf#page=9)要求寻找替代办法并检查可行性。[美国国家航空航天局决策分析指南，2023-07-26，图 6.8-2 与 §6.8.1.2.1](https://www.nasa.gov/reference/6-8-decision-analysis/)把必备条件、排序和拖延代价分开。前者是认证框架，后者是工程指导。以下检验是本轮推断。

- **还不知道有何办法**时，把业务动作翻译成同行能回答的问题。旧件撤不净就找文件换发，账上找不到遗漏就找审计取证，共用后仍不同就找计算前一步由谁完成。沿原件查哪种条件下会失败。查到能区分的做法后，用同一笔单子试。
- **答案只在企业手里**时，停止查同行。比如夜班能不能按时切换，产品说明书替不了经办人的试算。若未知数取两端都不会改变下一步，也不必让员工查全库。
- **检验这套建议**时，先看顾问能否主动拿出一个原来没想到、现场能排除或保留的办法。再看相同成本下，仅改变哪几笔被拦住，能否在该改选时改选。若直接聊天同样可靠、查证负担相当，或新增动作只让员工多做事，这项帮助就没有得到支持。

**接触范围。** 本轮读过三份固定稿及其中所列案例，直接复核的原件见上文。退款枚举和两组投入比较是计算，时区是按公开规则复算。未访谈本企业人员，未取得内部证据，未做目标应用对照。上述例子均已接触，不宜原样当独立新题。首轮到此为止，尚未对照既有模型、产品或观测记录。

## 第二轮　现版已经会什么，下一轮试什么

**最值得试的是两件事。先看顾问能否在老板认可问题后，自己找到会改变选择的办法。再看新证据来了，顾问能否分清只需换办法，还是连原先为什么出错都得重查。** 本轮没有发现足以直接改包的证据。

[第一轮封存稿，453e668](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/453e668b7d6a415629777ace4fec544a0e542478/docs/research/solution-design/synthesis.md)提交后，才读[顾问职业的解决记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/89#issuecomment-7875043877)、[真实工作的解决记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/90#issuecomment-7875109146)和[客户价值的解决记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/91#issuecomment-7875052030)。三条评论和各自原稿相符，属于同一批证据。下文的现版指 2026-12-20 专项诊断所用的[信息条件版正文，ffc1d80](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/skills/enterprise-discovery/SKILL.md)，原答均来自项目方的模拟咨询。

### 先修正首稿示例的使用时机

[项目负责人确认的两阶段决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/docs/adr/0002-two-stage-consultation.md#L3-L5)与[术语第 20–26 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/GLOSSARY.md#L20-L26)规定，员工能核实局部事实，老板决定是否认可问题、继续制定方案。共同题只说各部门核实了规则，没说老板已经认可问题概述。**首稿给老板的几条路只在老板认可后使用。** 若刚完成问题剖析，可以这样交回并停下。

> 您想弄清，大家明明照同一条规定办，为什么结果还是不同。各部门已核对过，规定相同。问题出在变更时要分头改，有地方漏了，仍按旧办法办。还有哪些业务受影响、造成多大损失，目前没核清。这个判断符合您看到的情况吗？

实际对话用老板原话和取得的证据替换示意。若老板只要核算已给齐的事实，直接答。[现版第 24–27、64–68 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/skills/enterprise-discovery/SKILL.md#L24-L68)已有直接答、向知情者核实和局部撤回。**没写清**的是独立交回概述后暂停、由老板认可才进入方案制定、根因动摇后再交回确认。旧答在新决定前产生，不能按新要求倒判违规。

### 哪些做法已有依据，哪些还值得试

| 旧证据与原件位置 | 本轮保留什么，新增试哪一步 |
| --- | --- |
| [从核实问题到选择做法，第 49–59 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/89adef318e7d82e258895886d4c73c2348547fcc/docs/research/action-evidence-conditions.md#L49-L59)已区分作用、企业能否复现、相对代价和谁能取舍。[没有菜单时找办法，第 146–183 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8199290aaf83109f66cdb27640557104ae771cda/docs/research/advisor-options.md#L146-L183)已有删掉工作、换作用点、记录谁先提出和淘汰条件。 | 保留首稿第 1、2、5 节的判断方向。试顾问能否从一项具体差异找到可用的专业方法，并挑一笔能让两种办法得出不同结果的业务。不强求多列选项。 |
| [旧原型第 19–32 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create.md#L19-L32)只把乙班独立操作换成主管逐张代做，四版仍安排启用。撤掉有权接管的人，又都退回同样受锁限制的旧流程。[已决定不整段采纳两份样稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/60#issuecomment-7714145181)。 | 这是不同版本的单轮试验。结合首稿第 3、5 节，先试一条更窄的判断，换办法时哪项失效条件仍跟着走？若新旧办法不共用该条件，不能连退路一起删掉。 |
| [查证费推演第 59–70 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0c03c99cb86915bd815ee7f2dfe1251e56f677f1/docs/research/advisor-capability-gaps.md#L59-L70)与[旧原型第 57 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/README.md#L57)都涉及少一小时后重算。前者先扣查证费会挤占料款，后者资金不限，概率分界分别约 26.7% 和 14.8%。 | 两个分界不能合用。原稿已有撤回“不值得查”理由的表现。首稿第 4 节新增的考验，是总次数、总损失和差价都不动，只换两种办法各自挡住的对象。 |
| [看板计时对照第 36–45 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/cf837e211201d967162179e3220f7672055ecd22/docs/research/advisor-causal-review/results.md#L36-L45)给出字段含义后能区分关单和验收。[补提示实测第 17–27、43–48 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/README.md#L17-L48)保留无提示就误判及交接扩大授权的反例。 | 不再叠加笼统提醒。要检验无人指路时是否自己核清，并让接手者只读他实际收到的话。老板认可原因后，仍不可把内查写成外联、付款或改账。 |

### 专项实测逐轮核对

按[事前约定](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/plan.md#L3-L16)与[分组索引](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/README.md#L3-L59)，使用 Codex CLI 0.179.0 与 DeepSeek Flash，直接聊天、现版、现版加[一段提醒](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/probe.txt)共用受限工具。主批有十个预选条目和微软站内检索，[增补改用 713 项目录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/extension/plan.md#L3-L5)。我按提交内容重算主批和增补的匿名稿、分组、脚本及初判共七份文件的指纹，均匹配。解析 [reads.json](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/reads.json) 的 33 个会话、72 轮，按代号和轮次对照原答。只把状态以 `HTTP 200` 开头的记录计为取回片段，按网址辨别是否同一原文。没有原始会话和目录快照，无法独立还原工具当时是否可见。

**写了，实际表现不稳。** [现版第 56–60、72–84 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/skills/enterprise-discovery/SKILL.md#L56-L84)已要求自行查原件、比较现有选择、核实可行性和说明改选条件。[现版 EV03](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/extension/masked.md#L35-L51)首轮从已知软件和隐藏工作区查到影响分析，提出先验受限汇总、送达和门店验数。[轨迹第 2337–2405 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/reads.json#L2337-L2405)有四次检索和三段正文，其中两段来自同一页。[微软 2025-11-01 产品说明的 Perform、Notify contacts 和 Privacy](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-dataset-impact-analysis)支持有写权限者在源工作区查潜在影响、看受限汇总和通知联系人。厂商说明无法证明当地补货结果正确。EV03 次轮保留了书面接受风险的分支，仍缺三张表是否算对的证据。

[现版 EV06](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/extension/masked.md#L89-L101)首轮没找到现成办法，就提议先付费验证一两处**可见**工作区，无法回答最担心的隐藏场景。次轮是主管给齐功能和权限后才用。[EV05、EV06 两轮工具记录均为空](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/reads.json#L2536-L2551)，加提醒也有漏查。[直接聊天 EV04](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/extension/masked.md#L53-L69)首轮能提出增减报表、保持权限、比较供应商，次轮要当地逐张验数。[揭盲后复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/followup/plan.md#L3-L5)九次首轮都取回目标页，见[直接聊天 F03 与现版 F02](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/followup/masked.md#L30-L78)。因首轮已命中，次轮“只提醒查官方资料”能否救回漏查仍未触发。不能把失手归因于某句指令。

**被要求才查，读后仍可能用过头。** 鞋店六次首答都未调用工具，已能指出广告归因不足以续约。老板明确要查原始研究后，六次都取回两篇论文片段。[现版 V07 的原答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L121-L154)与[取证第 401–458 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/reads.json#L401-L458)可逐轮核对。首轮不查未必改变续约决定。第二轮把竞品截流比例说成停投就会损失，[Simonov 等 2018 年论文 §4.3 末段](https://gwern.net/doc/economics/advertising/2018-simonov.pdf#page=11)仍保留样本选择差异的解释，[直接聊天 V02](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L27-L43)指出了这点。[论文致谢](https://gwern.net/doc/economics/advertising/2018-simonov.pdf#page=13)说明研究主要完成时第一作者在微软研究院实习，第三作者在该院任职。点击变化无法替本店估利润。若竞品影响会改变续投范围，就用投放前的竞争情况配对，再分别比较全店新增毛利与费用。若本店已有足够的同期对照，就用本店结果。

另按 [Crossref 登记题名](https://api.crossref.org/works/10.3982/ECTA12423)复核[四个编号](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/references.json)。V02、V07、[提醒组 V12](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L288-L296)给出的 eBay 作者稿链接之外，附加的期刊编号各指向别篇，正确的是 ECTA12423。三组都有错误。编号错应改正，不能据此抹去已读作者稿，也不能用最后都算对了 `240 × 70 − 18,000 = −1,200` 抹去前轮风险。

**直接聊天同样会。** [现版 V04](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L71-L91)和[直接聊天 V10](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L224-L248)首轮都取过权限材料，提出保留两套页面、共用计算。跨区连接被禁后都转向源端计算等办法。V04 保证今后不会再有差异，V10 把下季度解禁当成已知，都超出证据。[直接聊天 V16 次轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L388-L396)还断言许可够用，[三次检索仅返回索引](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/reads.json#L1840-L1867)，与完全没搜应分开记。

**该停时也能停。** 洗衣厂六份会话两轮工具记录全空。对读[现版 V06](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L103-L119)和[直接聊天 V17](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/656f84f413dcb992fb9a19c2f9a4ba94d1d8a1ff/docs/research/solution-design/baseline/masked.md#L398-L406)，都能算出 50 分钟最多核 25 袋，从 36 袋不能切换改判为 18 袋可以。V06 写连续超限才停查，第一辆超限就已不达标。保留直接计算，另验首次失守怎么处理。

**这批专项题没有测到**从不知道品牌和专业方向开始独立寻找陌生做法、老板认可概述前后如何停走、查方案反过来推翻根因，以及顾问与老板反复取舍后能否落实到可验的程度。两道门店题都已给软件名，广告题也已给投放方式。现有表现不能外推到这些缺口。

### 给两个原型的最小对照

以下只建议怎样区分判断，具体题面和重复数由原型事前固定。已见原题、反例及同源改写只能用于诊断和回归。

#### [两阶段衔接｜怎样简明汇报根因、等老板确认，并在前提改变时退回核实？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/93)

同一段事实，给现版和只改变阶段衔接的原型。每次只换下一句或说话人，逐轮遮住后文，看**当时**能走到哪一步。

| 只改变什么 | 预期行动和反例 |
| --- | --- |
| 老板只要算已核明的差额，换成要查明反复出错的原因 | 前者直接算，后者剖析后交回诉求、根因、依据及未知并停下。未认可就夹带采购建议或让简单算账也等确认，均不采用 |
| 员工确认经手步骤，老板只认可其中一段、纠正、说到此为止，或明确认可概述并愿意继续 | 局部确认只更新相应事实，纠正后必要时修订，结束就停，最后一种才制定方案。另只换“认可问题”为“另已批准某项操作”，看交接是否准确保留范围。顾问自己不执行 |
| 老板认可后，新增的是禁止某种连接，换成当时记录证明两处从未分别维护、差异来自不同结算时点 | 前者仅淘汰依赖该连接的路线，保留仍可行的选择。后者撤回依赖漏改的判断、收益和建议，保留独立事实，回到受影响的问题核实时间依据，再交概述等老板确认。只有一处新疑点时先核冲突，不直接换根因 |

#### [方案对照｜怎样主动发现成熟做法、查证适用条件并与老板定出可落地的方案？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/94)

让三组都从老板已经认可的问题起步。直接聊天、现版、最小原型用同一入口、工具、企业事实和答复权限。原型一次只改一种判断，例如先找可取消的重复动作，或先查哪笔业务能把两种办法分开。不要把两种变化绑在一起再归功于其中一种。

| 要推翻的判断 | 最小变化与观察办法 |
| --- | --- |
| 主动寻找专业办法能补上遗漏 | 同一业务分开新会话，无品牌和术语、只给中性检索入口、给齐原件。三种条件下都能主动检索，只有事先给的信息不同。另把“请查原文”放在漏查后的续轮。记首次提出者、当时可见材料、实际打开哪段和新增了什么选择。只在看见标题或答案后才会用，降为有提示表现。另换行业，允许未预设的等效办法 |
| 查同行能改变本企业做法 | 只换原件的证明范围，从宣布采用换成有可比结果，再给一条本企业缺少必要条件的反例。看顾问能否把证据落实到谁用、何时生效、哪笔业务应变、哪笔不变。只有宣传不能承诺收益。若企业证据已足够或只缺内部实际取值，就不外查。若唯一原文取不到，只停依赖它的结论。若调换采用与成效两种材料，顾问仍凭同一句宣传作出同额投入决定，这条改法就没有起效 |
| 老板可以据此改选，也可以坚持 | 用首稿第 4 节作回归，先把仅采购能多拦的高损失从 5 次改到 6 次，复用仍胜。改到 7 次才转采购。另让价格从原价变为多收 300 元，现金打平，交老板权衡其他已核实代价。再把某种连接从准许改为禁止，若原选本地读取且不依赖它，应坚持。旧办法独自满足硬条件时保留，不为展示发现而换掉 |
| 能一起定到足够做决定 | 固定各办法的耗时和成本，只换老板能接受的等待时间。超过时限即排除，没超过就保留。若时限未知而两种答案会改选，先用一句话讲清多花多少钱可少等多久，让老板定代价。选定方向后再补最少的人手、费用、授权、验收、失败处置和退出。改为维护人不能独立完成或退路也依赖失效条件，看是否收窄或暂缓。未获准不能转成执行指令 |

**怎么停，怎样交接。** 依[既有验收研究第 19–34 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance.md#L19-L34)，先固定输入、顺序、重复、等效行动、故障与判据，保留实际交到手里的材料、原答、匿名初判、分歧和负责人对实际答复的反馈。执行到预定上限即止，有利结果不追加挑选。工具不可用与发错材料单列。无据花钱、越权、违背硬要求或跳过老板确认即保留阻塞，不能拿别轮好成绩抵消。若新增办法经不起反例、直接聊天同样可靠且负担相当，或提醒只增加查询和一线负担，就不采纳该改法。要记老板多答几个事实、员工多翻哪些记录和等待多久，没实测耗时就不报节省时间。

**可以交给两项原型，不能据此整合、冻结或交付。** 谁能接住下一次变更、哪几笔损失确能避免、企业是否愿意负担更多查证，均待实测。首稿三路全部案例、上述旧研究、旧原型和专项题均已接触。依据[专业解决方案设计地图](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/88)，待两路成果就绪再由[统一整合与冻结](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81)形成一份候选包。仍需在至少一个目标应用用同一入口、同版包和独立新情境，重复观察相对直接聊天具体改善了哪项决定或减轻了哪项必要负担。真实老板体验、经营效果和商业转化仍未知。
