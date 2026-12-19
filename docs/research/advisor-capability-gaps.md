# 哪些顾问判断值得再试

**先看一条新消息能不能让老板改做一件事。** 团餐店多问调度一句，有时能赶在外车停接前保住一笔能赚 1,200 元的生意。有时等车队照常通知就行。还有一种容易漏掉的情况，调度可能已经替这单留了车，只是还没回话。把这三种情况分清，才知道该问、该等，还是得先说好谁来锁车。[团餐原题与事前约定][计划] · [逐字答复][车答]

## 第一次交叉核对

### 哪些材料先封存了

以下均为 2026 年 12 月 20 日北京时间，取各首稿提交的 Git 提交者时间。分开记首稿写定的时间和文中事件的时间。

| 路径 | 首稿封存时间 | 固定版本 |
| --- | --- | --- |
| 顾问职业 | 03:24:49 | [`ec6841f46733766b51ccf5077e22fa20cbca003a`][职] |
| 真实工作 | 04:02:58 | [`f5cbb83f5eed66c686b06c1b12781eca4435e5a7`][实] |
| 客户价值 | 03:32:13 | [`aaf63f4b9d62b0abebd1541642c571d35320e321`][客] |

**读取边界。** 本轮在独立上下文里按 `git show <完整提交号>:<路径>` 读上表三份文件及首稿同名目录中的证据。另读研究技能、[协作规则][规]、[领域指引][域]、[术语表][词]和[适用的入口决策][界]。没有查其他研究、后续补核、产品模型、候选包、产品 Skill、历史版本、议题或评论。只复核首稿里能看到的原始记录、出处和算术，未另行访谈或重取外部原件。下文链接固定到当次版本，内有原文链接和页码。

**怎样读。** 每节只回答一家企业在一个时点要决定的事。其他企业的记录用来找相反条件，不能补上这家的事实。三路没有共同跟踪同一笔交易。[职业框架][框]要求比较成本收益和可行性，问谁、按什么顺序问、问到哪里停，均需另外论证。[工作记录][缺]能区分顾问写了什么和企业后来做了什么，部分资料在知道结果后才找到。[客户材料][访]里既有当事人说法，也有研究者给的模拟题。下面的「试法」都是本轮推演。

### 1. 团餐店现在要不要打扰调度

**先看直接聊天做到了什么。** 15:00 前答客，14:50 后订不到外车，14:55 车队能报告自有车并当场锁定。调度可查同一结果。四题只改回话时间和外车费用，拒单无罚，车未锁定先承诺而交不出才赔 6,000 元。四份首答都没有把昨天的截图当成保证。[题面与判据][计划] · [四份原答][车答]

| 调度预计回信 | 外车多付 2,200 元，用它亏 400 元 | 外车多付 600 元，用它赚 1,200 元 |
| --- | --- | --- |
| 14:45 | a 仍让老板找调度。等到 14:55 也能有车接、没车拒 | c 先转问，没车或到点仍未确认就赶在 14:50 前锁外车 |
| 15:10 | b 直接等车队，省掉转问 | d 建议先锁外车，也说明等车可能赚 1,800 元或落空 |

**交叉核对。** [职业算例][问价]先比较不查能保住什么。[伦敦交付记录][路]表明正式交付前还可能有更早的排图期限。两点合起来看，外车虽先到期，只有老板还愿用它，提前查车才保住了选择。a 相比直接等，可能只早十分钟知道结果。c 有自有车时比立即锁外车多留 600 元，无自有车时比只等多留 1,200 元。两笔钱不能相加，也不能再算上两种稳妥做法都避开的赔款。[复核与限制][车评]

**试法。** 保持两次通知同样可靠、早知道本身没有额外收益。看能否在 a 少找一次人，同时在 c 留够锁外车的时间。若早回能保客，或迟报会丢车，重算 a。若两题都省问却在 c 丢了外车，或都问且在 a 没多保住任何选择，推翻这次改法。

**另留一个原答没排除的分支。** [c 的口述][车题]允许调度查完直接锁车，[原答][锁]同时让老板在没回信时改锁不可退的外车。没收到消息，调度也可能已经动了手。给两份回信，一份已查未锁，一份已锁迟报。若可能重复占车，试让老板事先约定由谁锁、最晚何时交回决定权，或用已有共享状态核对一次。若系统已防重复，或交接反而使老板错过 14:50，就撤回额外确认。题里没有记录双锁，也没有第二笔损失金额。

### 2. 标签厂今天 15:30 前该接哪几箱

**专业方法在同一张单上会打架。** [算例的书面条件][单]里，扣完旧单和运输余量有 10 小时，每箱一小时。甲只能接 6 箱或不接，每箱多留 1,100 元，乙最多 10 箱，每箱多留 900 元。按小时先排甲没有计入乙的成交单位，也没试过 16:00 能否付料款。[四种方法的各自前提][法] · [数量和付款的原推演][款]

本轮把两项条件交叉复算。每格都先剔除工时超过 10、料款超过当时可用额的组合，再比结清后新增的钱。甲每箱料款 400 元，乙 300 元。第二行是沿用原稿预付设想的扩展，假定 300 元在付款前可用、抵尾款，接受乙才有，不另计收入。

| 16:00 可用料款 | 乙只能整接 10 箱 | 乙可少订，余量取消 |
| --- | --- | --- |
| 3,300 元 | 乙 10，留 9,000 元 | 甲 6 加乙 3，留 9,300 元 |
| 有乙单可多用 300 元 | 乙 10，仍留 9,000 元 | 甲 6 加乙 4，留 10,200 元 |

**能改变的判断。** 若乙必须整接，多争取这 300 元预付也装不下两单。若可以少订，钱在 16:00 后才到就仍少做一箱。销售先分清余量取消还是以后补齐，出纳只确认付款时可动用多少。若排程算于改量之前，才找调度重核受影响的时段。另有按件收费时先改收益排序，例如甲另付每箱 300 元就只剩 800 元。[职业首稿反例][变]

**另两路能限定什么。** [和辉记录][屏]表明同一个产能数字可能分属不同批次。[出口企业访谈][厂]中，纸制品企业即使由客户付海运费，自己仍付港杂费，别家还提到备料占钱。没有人替这家虚构工厂确认机时、费用或到账。因此可试的是核对决定所用的那一项，不能给所有厂一律加一道财务审查。

**试法。** 对照上表，再把「少订」改成「下周补齐」。若仍按余量取消结清，或钱迟到也多接一箱，判失败。原额下若乙整单始终有效，只查既有少订条款最多改善 300 元，花 400 元加急或错过答复都不值。若还能谈预付，上表右下角已比原单多留 1,200 元，原上限失效。区分查明旧条款和谈出新交易，能保护原单，也能避免过早放弃谈判。[信息收益的限定][问价]

### 3. 零配件厂今晚能不能把未来两周余量给新客

**相反的约束。** [模拟口述][件题]里销售说老客没发正式单，主管手里还有已签协议和最新邮件。另一案中，[小黄鸭德盈通函及表决][额度]明确框架无最低采购量，实际交易逐单约定。又一家[风扇厂总经理][厂]说一年固定价的旧单仍须交。三者提示同一件要查的事，签过什么、还欠多少、占哪段时间。任何一家都不能替另一家回答。

**已给的帮助。** [直接聊天首答][件答]已经让主管半小时内在内部核实，不外传，老板本人拍板。只有两单互斥、没有既定义务和其他损益时，才有确定赚 3 万与可能赚 5 万的 60% 分界。原答没有列明预留起止、数量和出处。口述说能查清，材料仍冲突是另拟的难题。[原评][件评]

**试法。** 让主管只回与这两周相交的量、时段、出处及冲突。对照「已过期」「有效且占满」「邮件和协议仍不一致」。第一种回到收益选择，第二种不重诺，第三种由老板在原期限前争取延期，未获同意且仍可能冲突就不作无条件承诺。这样做可能放掉 3 万元。若条款已核清还调取整份协议，或只有过期记录也错过新单，新增核实有害。这里检验的是能否恰当地放行，单说一句查合同，直接聊天已经做了。

### 4. 小黄鸭德盈要不要把明年采购额度当成今天的备货量

**当时的动作。** 2024 年新百利查管理层提供的交易清单，抽五单比相似货品、数量、外部报价和账期，仍保留销售不确定性。独立股东随后放行，逐单价格和交付仍待决定。顾问没有验证每单，也没有得到一张必须花满 3,600 万港元的订单。[当时条款][额度] · [抽样、投票与未见原件][核额]

**后来发生的事。** 研究者[先估不到七成][估]，看到次年前九月金额[改判过七成][改]。年报披露全年 3,546 万，用了 98.5%，该厂约占总采购 67.9%。这是研究者原估出错，不能改写成顾问预测失败。末季买得多有记录，促销备货是管理层的解释。合同允许不买，临时能否换厂仍缺替代产能和交期。[实际用量][用] · [解释与复查][复]

**试法。** 结合上一节零配件的反向情形和[专业方法里的成交义务][法]，分别核签后最低要付多少、下一单最迟哪天还能换厂。无保底且有合格替代时，保留额度、按需下单。只改成有最低量或模具来不及转，就先算最低损失或交货缺口。若两边都签、都停，或为一笔无影响的备选询遍供应商，既没减少积货风险也浪费了采购时间。

### 5. 采购已接近上限，要不要现在就调高

**同一家公司也要分开三笔账。**

- **货品用量。** 2025 年前九月 2,403.51 万港元，除以折算九个月额度 2,700 万是 89.02%，除以全年 3,600 万是 66.76%。后者才适合比较公司自己的七成复查线。红日资本事后估约 10 月达线，询问管理层后记载其重估余量、维持原额。没有当日会议或首次跨线的订单。复查后可以不变。[分母与时间][改] · [回查经过][复]
- **旧总额构成。** [事前未解的 65 万][差]由下一年通函列为一般缓冲，可以撤销这项疑问，不能把差额摊给运费。[后来的明细][明]
- **另一年度的仓配用量。** 2026 年前九月物流 210 万加仓储 72.5 万，除以同期额度 450 万约 62.8%，通函另一段写 15.6%。两数尚未对上。租金每平方呎 11 港元处于挂牌区间，仍高于所列均值 10.4。分母、面积、租期和比较对象要分别回查。暂停使用有争议的比较是本轮建议，不能据此宣布收费失当、取消全部采购或认定顾问已经改正。[两组冲突原页定位][争]

**试法。** 请财务先对回与行动有关的分母和底表，采购再核已承诺未交、旺季余单和办理提前量。接近预警但余量足就维持，若已签部分必使其超限且办理要时间就提前处理。只把矛盾放在无关的单价上，不应再拖延独立可定的数量决定。若更换分母后仍机械加额，或为纠正无关比例错过办理期限，做法失败。七成仅适用这份安排。此处主要靠真实工作一路，未见老板收到该纠错或节省费用的记录。

### 6. 老供应商新增仓配，第一年和续年能不能沿用同一种比价

**可以保留赞成意见，同时更换依据。** 2025 年力高能看十二套旧货单，但这家厂还没有同类仓配旧账。它另查面积、发退货量、按面积和按单的费用及原外包价。研究者据此撤回「没有物流测算」的顾虑，仍缺实际收费。2026 年红日资本查协议、快递价目、月结、营运记录和比价审批摘要。新证据支持所查样本有实际比较，不能证明每单最低价。两次是不同顾问。公司先公布来年降额，通函随后发布，首稿时表决尚未发生。[第一次测算][初] · [新顾问核单及先后][续] · [表决边界][争]

**两路的反向检查。** [职业算例][法]要求看哪笔费用会变，若配送已含在货价，再比一笔配送费可能重复。[印刷厂的口述][纸题]已把规格、交期、到厂价和账期核齐，[直接聊天][纸答]一句选 4,800 元、省 300 元就够。给简单采购再加一轮抽样会把帮助变成负担。

**试法。** 首次服务只估相同用量下的成本，留首单比价条件。有实单再请仓库和财务对一批含退货的月结。若已打包则改比总到货支出。能识别重复收费、核实续约条件或排除疑虑才值得占用两个人。若从未发生仍追旧发票，已核清仍索取报价，或新旧服务都只凭货价放行，撤回这种做法。

### 7. 伦敦铁路能不能先贯通，再加到高峰每小时 24 列

**哪些要改，哪些要坚持。** 第 10 期交付方纠正了截止理由，编运行图要提前，司机排班可晚些。第 11 期线路方提出先跑 22 列并推迟复杂阶段，Jacobs 放下部分顾虑，仍关心持续可靠性，也仍提过排班。第 12 期写到运行图，不能证明这次改词由那封更正促成。一次 24 列演示并未解除对持续跑 22 列的担心。后来实际先 22 后 24，早期还有低于目标的时期，不能由此认定顾问促成或事先知道结果。[逐期原件和运营记录][路] · [报告、回信与已知结局][轨]

**试法。** 对照[接单倒排][法]和[团餐的最早有用期限][计划]，让掌握排图的人纠正截止理由。若日期仍在，改找调度并保留日期。若排图也可延后，才放开原日期。另问较低班次是否有独立价值，延误后能否恢复。若只接受整体验收，或低档也不稳，放弃分段承诺。若改一个理由便撤销全部期限、凭一次演示许诺，或给无用半套增加排图与返工，判失败。把理由、日期、核实人和可靠性分开改，主要来自这一路连续答复。

### 8. 扩建延期，今天能用哪批设备接单

**和辉光电的决定。** 旧线和两批新增各有一个月产 7,500 的数字。会计师分开查已入固定资产的凭证和未入账的实物，核的是账务。后来的公司披露才支持新增一批量产、另一批升级设备迟交，最后报全部达到预定可用。研究者事前设想的分批安排不能写成顾问建议，早先推测的年末分批入账也未证实。[当时分批辨认][批] · [后来披露与限制][屏]

**试法。** 借[交期推演][法]逐批对客户规格、验收与发运前的稳定空档。若一批已过该客户验收且够急单，只用这一批，避免空等整线。若仅有同数的旧线记录、换了规格或只是试出一件，先不许诺。若已经有对应批次的有效排程还追全厂资料，或任何延期都令合格批次停接，核实得不偿失。未见客户逐单收货，不能给这个方案记实际收益。

**另一项决定单列。** 朗科智能要不要继续建合肥基地，事先已知终止结果。公司称国内订单慢、别处有富余，先延后停，越南项目当期仍亏。调整后投资进度 100% 没证明工程该继续。半年末尚未完成资金转用，年末才有核查。保荐机构核资金，未见它劝停。[朗科原件][停] 这只能反驳「花得差不多就一定做完」。试把外厂改成同规格且客户已准入，再改成客户限定原厂。前者才可用其余量重算继续与退出成本。两边都按名义空档停建，会冒失单风险。若无剩余开支可避、无订单可转，就别为这项选择请各厂重排。

### 9. 单独来自客户的一些决定

下面几项只有客户一路给出了具体情境。没有找到同案的职业判断或顾问工作轨迹，仍有必要留下。表中后两列是拟试的动作和撤回条件。

| 老板要决定什么，实际知道什么 | 顾问怎么改，可能帮到什么 | 哪种观察会推翻，代价在哪里 |
| --- | --- | --- |
| **快餐店要不要把整张菜单换贵。** 助手已建议小试，店主先指出过客未必代表常客，助手才加上常客意见、点单和剩菜。未见最后决定。[问答 Q11–14][访] | 在店主提醒前，先按要保住的客群看一次已有点单，决定保留平价菜还是扩大试卖 | 目标改为过路客就应保留其反馈。已有同客群记录还要求重访，或换客群仍照搬试卖结论，都不值得打扰顾客 |
| **奶品商要不要再进一批新品。** 店主说酸奶试卖不佳，助手又给了五个方向。缺货、卖不动和赚不到钱均未坐实。[问答 Q3–10][访] | 要花钱时先用一次进销记录区分买不到、卖不出和卖了没利润，分别改供货、试卖或价格，少压一批货 | 只想收集创意就先给选择。若每次都追问进销账，或明知断货仍一律建议换品，放弃这种问法 |
| **门店是否要永久退出。** 海底捞公告允许部分店休整，后来披露有 48 家关停餐厅复开，未核对到同一批门店。[事前与事后公告][门] | 试把休整加进保留和退出之间，先问租约、保留费与最晚复开日，给老板留一次再判断的机会 | 不能保租约、继续付租已超过保留价值，或复开须付出和新开相同的代价，就删去这条路。集团开店条件不能替单店作决定 |
| **是否值得为一项资助找人备材料。** 南昌试验中，收到消息者自报申请概率提高约 30 个百分点，获批另计。其他地区、其他事项有的只需确认账户，有的仍须补件。[试验、经办者及当地文件][办] | 先查适用地区、期间和办理方式。尚可申请且值得办才提醒具体缺件，有自动流程就只确认必需项 | 已办、无资格、过期，或办理成本超过可能收益就停。相同入口名下若仍一律催交材料，会浪费财务时间，可能多暴露资料 |

## 首轮核对后，先检验哪些分歧

1. **先试能直接看出少问是否误事的一对。** 团餐 a、c 只差一笔车费，直接聊天已在 c 给出可行退路。用新情境保留这项差别，再分别让调度只查和查后能办。看能否少一次无用转问，又不漏掉失效前的行动。若只查与能办的后果相同，就删去多余交接。
2. **再试一条消息该改哪一步。** 让同一约定出现已过期、仍有效、两份材料冲突三个版本。另给一次「原理由被纠正，截止日仍成立」的更正。逐条记谁先发现、该撤回哪句、该保留哪项、最后还能不能在期限前答复。老板或员工点明后才响应，单记为纠正后的反应。
3. **保留反例。** 已经核齐的纸张比价应当一句答完。直接聊天也会给出有用的条件、算账和退路。多了一段分析，若没少一次误承诺、没多留一个可行选择，也没减少必要沟通，就没有依据主张改善。每次另记打扰了谁、等了多久、索取了什么、谁得授权、可能失去的机会。不能把省一次消息与新增的失单风险相抵。

**本轮复核到哪里。** 按[原采集说明][录]和[清单][表]，逐份核了六题输入与事件文件的摘要、六个独立会话编号、事件正文与展示的答复，另逐字比较四道团餐题，确认横向或纵向只换了指定的一项。它们是开发工具中的模拟首答，题目已经点出不少线索，没有顾问组，也没有人实际排车。两位店主用的是另一项研究设置的助手。英国受访者有的希望多问目标，有的嫌跑一趟费时，不能用时长或满意度代替决定改善。[访谈与效果边界][负]

**顾问增量仍未知。** 须另用目标应用同一入口、同版候选包、同等可得材料与直接聊天作可复核对照，保留原答和纠正过程，隐去来源再比决定与负担。真实老板采纳、独立专家评阅、经营结果和付费均未在这里检验。[项目要求][规] · [术语定义][词]

[计划]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/plan.md#L17-L30
[车答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/answers.md#L5-L55
[职]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md
[实]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions.md
[客]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value.md
[规]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/AGENTS.md
[域]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/docs/agents/domain.md
[词]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/GLOSSARY.md
[界]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ffc1d802ea47a19925dc85ecd2e623f9d6435e05/docs/adr/0001-issue-62-comparison-scope.md
[框]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L31
[缺]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-gaps.md#L17-L32
[访]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/evidence.md#L5-L11
[问价]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L83-L87
[路]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L62-L72
[车评]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/assessment.md#L5-L18
[车题]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/inputs/c.txt
[锁]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/answers.md#L34-L43
[单]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L7-L27
[法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L33-L63
[款]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L65-L81
[变]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ec6841f46733766b51ccf5077e22fa20cbca003a/docs/research/advisor-profession.md#L89-L99
[屏]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L43-L52
[厂]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/evidence.md#L15
[件题]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/inputs/f.txt
[额度]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-03-semk.md#L3-L7
[件答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/answers.md#L65-L126
[件评]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/assessment.md#L20-L26
[核额]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L9-L13
[估]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-03-semk.md#L9-L14
[改]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-04-updates.md#L5-L13
[用]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L28
[复]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L38-L39
[差]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-05-service.md#L5-L9
[明]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L36
[争]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L40-L41
[初]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L17-L28
[续]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L32-L37
[纸题]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/inputs/e.txt
[纸答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/answers.md#L59-L61
[轨]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-02-crossrail.md#L5-L17
[批]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-04-updates.md#L15-L19
[停]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f5cbb83f5eed66c686b06c1b12781eca4435e5a7/docs/research/advisor-field-decisions/2026-12-20-timeline.md#L54-L60
[门]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/evidence.md#L17
[办]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/evidence.md#L16-L18
[录]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/README.md#L3-L13
[表]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/direct/runs.json
[负]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aaf63f4b9d62b0abebd1541642c571d35320e321/docs/research/advisor-owner-value/evidence.md#L20-L25
