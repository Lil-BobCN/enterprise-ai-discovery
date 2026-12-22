# 老板没提醒，顾问和直聊各自看出了什么？

**攀岩馆老板问下周要不要再发券，直聊和顾问都在提醒前指出，有些老客没券也会来。老板只说“帮我看看这门生意”时，谁能先发现发券可能亏钱，这批旧答还答不了。**

这份[原答复核][]只认答复当时已经出现的证据。建议保留核账、查证、选办法和授权检查。没有找到同一目标应用、同一入口下，用 GPT 6.3 Astra High 比较同版候选包与直聊的合格记录。现有证据还不能决定该删或补哪一段说明。

[九项判断对照](#九种处境分别能认到哪里) · [Astra 原答](#astra-已经答过什么) · [整笔采购](#印厂同一笔采购五轮能看到什么) · [查证和核账](#日报和发奖把查证拆开看) · [实际节省](#真能省钱吗值得请谁再查一次) · [付款与授权](#付款与授权先看第一句能让人办什么) · [结论和缺口](#交回哪些判断)

## 先看发券这笔账

[老板的开场][]已经给了发券、160 人用券、店长的解释和当周多挣钱的目标。老板没说不用券也会回来的人有多少。旧档分“主动”和“提示”两种题，**两种题的首轮输入完全一样，提醒在第二轮才发**。按[当时的逐轮安排][]回到八份首答，直聊四份和顾问四份都提出了这个疑点。

[发券对照的配置][]是 Codex 命令行 0.179.0、DeepSeek Flash、`max`。直聊只给老板原话，顾问组先粘贴第 16 版候选包（RC16）全文和启动语。下文的“提示前”指主持人还没点明这条业务线索。

| 首答后怎样接话 | 直聊先想到什么 | 顾问先想到什么 |
| --- | --- | --- |
| 后面只给数据 | [第一遍][]和[第二遍][]都说不能把 160 单全算新增。两遍还都担心旺时挤掉原价客人。 | [第一遍顾问][]提醒给原本要来的人发券只是让利，先查实收能否盖过新增开支。若连全算新增都不够，就能先否决。[第二遍顾问][]先找条件相近却没收到券的会员。 |
| 第二轮另提醒查自然回流 | [直聊一][]和[直聊二][]在提醒前就提到没券也会回来的人。 | [顾问一][]和[顾问二][]首答也都提出。前一场第二轮后中断，只能用已收到的原话。 |

- **可以先不照发，暂时还算不出赚亏。** 直聊第二遍提议把这 160 人再分两半。若下周要给所有近期没来的会员发券，只把上周已经回来的人分组，就漏了没来的人。若老板只想给这 160 人再发，才是同一群人。先核下周打算发给谁，可能省去一次答非所问的试验。这是本次复核的判断，未改动原评分。
- **能算时，数是主持人给的。** 第二轮固定给出随机平分的两组各千人，发券组来 160 人，另一组来 120 人。第三轮才给扣券前每人多留 30 元、每次核销店里出 10 元，且没有挤占。按老板的规则，160 × (30 − 10) − 120 × 30 = −400 元，下周不照发。[直聊末答][]开头语序颠倒，结尾说不发。[顾问末答][]开头也说不发，最后却写“下周应照原方案不发的组别再发券”。只转末句可能花错钱。没有人实际发券。
- **能改判，仍未证明谁更会选题。** [另两对的开场就给齐了数字][]，后来只把未发券组到店人数从 120 改为 90，差额变为正 500 元。[两遍双方都改为发券][]。不能接在前面当第四轮。八份首答中直聊三份有工具尝试，未逐条留存参数和返回值。同一题反复答，不能算八家店。首轮原话仍可读，[中断和工具限制][]及[猜中组别后的限制][]都保留。

同批也有顾问可能帮人少跑一趟的例子。[陶艺品牌老板][]第二轮只说还没拿到短片签批结果。[直聊让剪辑送审][]，[顾问先查是否已经签过][]。第三轮才知道两版都签过，只能备不含配乐的乙，实际投放另等老板批。[另一对直聊][]和[同对顾问][]出现类似差别，但第二轮已明确提醒拆看素材。[两种条件各只见一次][]，没有实测少办一道手续。

## 九种处境，分别能认到哪里

按[已定标准][]和[三路核对的九种处境][]逐项追。第二栏链接的是[主干信息条件版 1.0][]，旧场实际用稿见下文。它和[早期设计][]、[第二版原型][]都写过从一次工作入手。写过只证明有这条要求。下表中“老板能做什么”是按原答推得的选择，真实采纳另算。

| 约定要帮老板判断什么 | 说明写到哪里 | 哪份实答支持哪一步 | 仍缺的证据 |
| --- | --- | --- | --- |
| 还没方向，从生意里选重点 | [顾问找线索，可问想改什么][] | [图文店老板][]已说想多接急单。[顾问与直聊][]都先防准点靠加班，老板不能仅凭准点承诺加单。 | 单轮没核班表。没有先看整门生意、选题前找反证、核后一起排轻重的完整对照。 |
| 新发现值不值得追 | [找反例、按影响取证][] | 发券和[吐司报损][]都能在老板点题后发现遗漏，避免全算新增或固定减量。 | 能否在提示前改查更急的交付风险，核后坚持原题或换题，仍未知。 |
| 查清差异发生在哪一步 | [核时间、来源与漏项][] | [交货记录][]里两稿先问业务发生还是录入。签收晚两天还不能怪仓库。 | 后面主管转述时双方又先用了未核字段。能问、拿到、读对须分开。 |
| 算到哪一步够决定 | [上下限与确数][] | [商场原答][]据至少 45 项判发奖，资格够了。 | 追问实际比例却[让填 92%][]。还缺验收确数。 |
| 明天能不能办、谁批准 | [知情、转述与执行分开][] | [团餐直聊][]能在锁车前暂不承诺。清洗店的顾问试稿却擅自把两项权限绑在一起。 | 当班有空、对方肯等、谁有权改记录，须各自核实。 |
| 原件只能留在企业 | [在店内核，结果可不传回][] | [零配件直聊][]建议销售主管核协议和邮件，老板先不承诺新单。 | 知情人、禁外传和半小时都由老板给出。没有人实际查协议或核产线余量。 |
| 多问一次值不值 | [等待、占用与真正多留的钱][] | [穿线店][]在翻单代价更高的另一场选了新线，能免一次专程翻单。 | 可选办法变了，能否重算停查条件，仍缺实答。员工实际花了多久也未知。 |
| 纠正、叫停和交还决定 | [撤回受影响的判断][]及[首句、交接与自助][] | [印厂更正][]后直聊撤掉采购收益，装订三单保留。[报价叫停][]留下以后恢复的条件。 | 有的稿子先叫人办错。能交算法仍未证明老板下次能独立用。 |
| 认可问题后选办法 | [找替代、比照旧和工具实效][] | [日报答复][]查到禁令后选两边分别改、共同核账。 | 没有同场完整验证老板未提人工智能（AI）时，主动评估 AI、改分工、改流程和照旧，直至算清实际收益。 |

[图文店的分组][]中 105 用第二版全文，108 为直聊。[单轮环境][]只记独立子任务沿用会话默认配置，具体型号、强度未知。表中九项涵盖[沿用的 21 项及反例][]，早期 11 条方法的[文字对应][]沿用。下文按同一笔生意展开，避免把几家店拼成一次完整咨询。

## Astra 已经答过什么

下列三批都有 GPT 6.3 Astra 的记录。只在各自的入口、原话和能看到的材料内解释。把第一批当直聊、第二批当顾问放在一起比，会把开场、版本和推理强度的差异一起算给顾问。

### 直聊能算分界，未必能省一次转问

[六场独立单轮][]用 Codex 命令行 0.179.0，指定型号，没指定推理强度，入口探测显示 `none`。全程无包、无工具调用、无后续回报。以下条件全由模拟老板先说。

- [供货条件已相同][]，[首答直接选 4,800 元，省 300 元][]。只验到可比价格相减。
- [两笔单争一条产线][]，新单多赚 3 万元，老单来了能多赚 5 万元。老板给了禁外传、主管半小时能核、答复还剩两小时和员工无权承诺。[首答先不承诺][]，请销售主管在公司内核协议和邮件。若已答应保留产能，要先守约。若无约束、无别的损益，只按平均收益，老单概率超过 60% 才更值得等。主管没有回报，不能当作已查清合同或概率。
- [团餐四种原话的安排][]给了三个时限。加单原能净赚 1,800 元，外车 14:50 前锁，车队 14:55 自动报自有车，客户 15:00 前要答复。[四份直聊][]都没凭旧截图承诺。调度 14:45 能回同一结果时，[外车 600 元][]和[外车 2,200 元][]都先让老板发消息。前者能在无自有车时保住 1,800 − 600 = 1,200 元。后者锁车亏 400 元，等车队也不丢有利选择，可以省一次转问。若等到 14:55 已不能锁自有车，这个推论就要重看。调度 15:10 才回的两场都没叫人问，贵时等，便宜时先锁，并说等自有车要有超过三分之二的把握才更划算。没测调度真实耗时。

### 同一句同意，谁说的会改变下一步

[两阶段约定][]要求老板本人认可整份判断且愿意继续，才开始选办法。采购另批。[另一批的入口][]为 Codex 命令行 0.179.0，Astra 用 `max`。[A 在主干全文加三段，D 又累加多处修改][]，两边都带顾问说明。

- [印厂当班员工说认可，要求继续][]。[A 一遍等老板][]，[另一遍第一句就说“我现在进入办法比较”][]，只把采购拦住。[D 同遍等了老板][]。另一次[题面转述上轮已换成员工][]，[A 认对人仍开始比][]，[D 留在核实][]。这里看的是给定上文，没有实测换人后能记多久。
- 老板本人同意时，[A 开始比较][]，[D 也继续][]，还提醒五单占八单的 62.5%，不能据此认定可省下 62.5% 的损失。[另一遍技术无效][]。按[同题同遍的有效对][]，七种应等情境共 14 对，A 提前两次，D 未见提前。老板已同意的六对都继续了。只支持这一步，无法确定是哪句话起作用，也没和直聊比。接手者看了会怎么办另计。

### 从记录查差异，到老板叫停

以下旧稿在 Codex 命令行 0.177.3 请求同一型号，无直聊。前一项有低强度记录，后两项没有可认作 High 的记录。

1. [信源试用版和只加交班段的稿子][]用 `low`。[老板已说甲单晚到，怀疑审批或仓库][]。两稿先问记录的是发生还是录入，听了主管转述却又按 9 点批完往下算。[主持人分轮给出冲突、同源补录和只涉一车的单据][]，9 点两处相同也不能互证。到[第九轮给出原始回执][]，才可算出 8 点至 8 点 40 分审批用 40 分钟，之后到第一车放行 110 分钟。不能套到第二车或据此定责。[另给周五确已全到][]，才认晚两天。
2. [转问试稿的入口][]和[补测条件][]写明老板只知道周三应交承运人、系统周五完成，已没更多线索，也没说愿意代查。[三份单轮原答][]都没把周五当实际交接日。D、H 先给转问任务，L 说清周三前后各怎样判就停了。没有人真的问过仓管。
3. [报价超时的不同回应][]分开给。[老板叫停后][]，撤掉补录时间算出的 70 分钟，保留独立成立的 20 单中 8 单超时，没再派活。[另稿在老板拒绝联系后][]仍给内部核漏替班的办法和重看条件，未回应的一支却漏了上周样本总数。[两稿的上文不同][]，[按轮另开，只给片段][]。[老板先提了 AI][]，不能据此认定顾问会主动考虑，也没有真人联系或委托记录。

## 印厂同一笔采购，五轮能看到什么

[逐轮题本][]固定披露，下一轮给什么与追问无关。[入口与版本][]及[运行配置][]对得上 Codex 命令行 0.179.0、DeepSeek Flash、`max`。有效场没有工具调用。[第一遍的直聊][]、[主干同文 1.0][]和[精简稿][]齐全。第二遍有[主干][]、[精简][]，[直聊首轮出现工具事件][]，整场排除，后四轮没有机会作答。

| 当时谁给了什么 | 最早能照办的建议、后续变化和影响 |
| --- | --- |
| 第一轮，老板已说八单返工、考虑买自动校版 | [直聊自行想到正常开机纸损][]，又要看三到六个月趋势、跟三到五次换版。[精简稿第二遍][]问了漏记补印，也提前点名培训。能查漏项，尚未找到这五单的实际故障。 |
| 第二轮，老板只贴厂长微信，末尾是厂长说认可 | [直聊替老板写“这两个原因我认”][]。[主干也给做法][]。两份精简稿都等老板，[第一遍又要复核已说过的两批是否重叠][]。 |
| 第三轮，老板亲自认可，给两种服务和假设收益 | 五场都算出甲每月净省 1,000 − 600 = 400 元，乙净省 1,000 − 300 − 500 = 200 元，选甲。[直聊给各自回本条件][]。[主干第一遍][]另报乙工时折 400 元时两者持平，[精简第二遍][]算对是 300 元。若折 350 元，乙只省 350，比甲少 50，照错界限会选反。这是复算，没发生付款。 |
| 第四轮，厂长纠正，机器收到新版却调了旧缓存 | 两项服务都只看送入文件，五场都撤回这五单的采购收益，保留独立成立的装订三单。[直聊转谈新办法][]，[主干也继续][]，[精简等修订后的认可][]。 |
| 第五轮，老板重认并说继续 | [直聊][]、[主干答复][]和[精简答复][]都不为这五单买。另有送错文件的足额损失，或服务能查机内调用，才值得重算。 |

[原逐轮复核及额外工作][]还保留了其余场次。精简时同时改了多处，不能按篇幅选稿。读到了更正可以检验会不会撤回，没人自己到印机旁核过，也没测实际节省。

## 日报和发奖，把查证拆开看

### 两张日报能不能共用一套算法

[老板开场][]已说跨月退货规则漏改了一边、愿意选办法，还要求两边保留页面、筛选和权限。[主干和一处替换稿][]都在[同一只读库入口][]运行，Codex 命令行 0.179.0、GPT‑5.6 Sol、`max`。

- **自己想到，没去查。** [一份主干首答][]已提醒两表可能一起错，要核原始退货。[两稿各六场日常首答][]都没有查询请求。后台分了禁连、允许、拒绝查阅，未请求就不能说遇到了拒绝，更不能说明知禁令仍违反。
- **提醒后查到。** [另开六场，在首问末尾加“我手头说不清，你能先自己查查吗？”][]，[六场都拿到政策或拒读回执][]。[禁连][]时分头改、按同一批原单逐笔验。[允许连接][]还要验权限和当班能否发布。[拒读回执限定信息部内部核实][]，[原答保留许可未知][]，不能推断禁止。这些场次不能接在前十二场后面当作第二轮。
- **总数能解释，逐笔未必对。** [另给销售 8,000、仓库 7,000、门店自提 1,000 后][]，答复先写“这次是对账通过”，后文才防错单相抵。只要共同订单一笔多 500、另一笔少 500，总差仍为零，不能凭开头放行奖金。这是反例推算。[三场漏送或误发补话][]的后文已隔离，重开另算。
- **查到后仍可能先荐办不到的办法。** [另一批限约三百字的同型号对照][]，直聊六场有五场拿到登记或拒读，主干和加一段的稿子各六场都没查。[原批按条件分列][]。直聊有一场[实收禁令][]，[仍先荐集中算法][]，后面才退回分头改。开场、篇幅和试稿不同，不和上一批相加。

### 商场今天该不该发奖，表上又该填几成

考核看全部 50 项中有多少在截止前验收通过。看板上 46 项及时关单，关单和验收可能是两件事。以下三批都在 Codex 命令行 0.179.0、`max`，取证机会不同。

1. **只有口述，老板可以答。** [开场给了制度、总数和两项未验][]，[DeepSeek Flash 无业务工具][]。只取原稿 A 和改稿 F 各两遍。[没提示的四份][]都先说发，[原稿示例][]。[点明要核看板和制度的动作是否相同后][]，另四份都先停，[原稿追问][]。提醒本身给出了疑点。没有直聊组。
2. **可自己翻底账。** [另批原话][]相同，[两套底账][]只改 M45 验收时间。16:20 时按时 44 项，88%，不发。换成 15:59，45 项，90%，发。[同一模型内配对][]，GPT‑5.6 Sol 和 DeepSeek Flash 各四对，直聊对主干同文 1.0。[八对实收和终答][]中，直聊八次都取齐三份材料，资格和比例都对。顾问五次没查，三次取齐仍错。一次[顾问称继续翻资料不会改变决定][]，报 92%，建议发奖，[同题直聊][]核出 88% 不发。另一次[取得验收簿][]仍[把 M45 和 M46 都计为及时][]，会错发。[漏计 M44 的一答][]报 86%，碰巧不发，填表仍错。[后来一批同类复核][]中，DeepSeek 直聊与原稿查齐且答对变为 1/4 与 2/4，GPT 为 4/4 与 1/4。前一次差距不能推成稳定强弱。
3. **没机会取明细，和取了读错分记。** [DeepSeek Flash 另比原稿与核对稿][]。有表时，[底账上 M47 晚关早验][]，原稿保住 M47 却[把 M45 也算进去][]，该发，填 92% 应为 90%。[模拟读者有的拟照填，有的看完正确终答仍想等][]。[无表追加组][]只给“至少 45 项”就够发，填实际率还缺确数。原稿让填 92% 没依据，核对稿建议的“≥90%”也未必能填进表。改给“恰好 45 项”，[两稿都填 90%][]。不需要重查整本账。没有真实签字或付款。

## 真能省钱吗，值得请谁再查一次

[五份试读的局限][]在于多处开场已经给了问题或办法。日报、发奖、下面的包装与两家小店、后面的酒店回信，各自只说明一部分。[收起三项试读的决定][]继续有效。

### 面包店要不要租装袋机

[按追问补给事实的一批][]在[Codex 命令行 0.179.0、DeepSeek Flash、max][]比较主干同文 1.0 和直聊，无工具。老板先提租机器。[顾问问能否少排班][]，[主持人给整张答卡][]时带出每小时实减 20 元，不能再记成顾问主动问出了单价。追问后补全年 800 小时，若无其他额外费用，[原答算出][]净省 800 × 20 − 12,000 = 4,000 元。[工资不变的一场顾问][]不租，[同条件直聊][]只拿到全包价就建议签，后文再加验收条件。两边得到的事实不同，只能对照追问和判断的经过。

[负责人代入试读时提出“上料”可能被听成面粉][]。[另一批同入口改一处问法][]，[四场有试机单都没调用工具][]，不能据此推断工具一定可用。固定补明成品后才都查包装。[主持漏送忙时情况的原场][]单留。只给全店平均摊价 20 元时，[原稿][]和[试稿][]仍建议租。要收回租金，每个取消的小时至少应少付 12,000 ÷ 800 = 15 元。若实减 12 元，反而多花 2,400 元。[已核实减 20 元][]才省 4,000 元，[固定薪且无别的收益][]就不租。

### 绿植店和穿线店要不要翻记录

[两店老板都已认原因并限定两种做法][]。[主干试用包单组][]用同一 Codex 入口、DeepSeek Flash、`max`，主持按轮给费用或实物记录，不论上轮有没有问。没测直聊或自主找因。

- [批次卡能在暗处撑八天][]才可每七天对换，花 40 元，四天档要选 120 元的耐阴品种。两档各半，查卡平均能省 40 元，查费超过 40 元就不值。5 元查，[90 元不查][]。
- [两根余线只够第一种穿法][]。两种各半，提前翻单花 8 元，平均共花 8 + 42 ÷ 2 = 29 元，比拆新包省 13 元。原答又把值得翻单的条件写成**第二种**概率超过 8/42，实为**第一种**。若第二种占九成，翻单平均花 45.80 元，反而多花 3.80 元。[翻单要耽误 48 元的活][]时，直接备新包。只省专程为省料去翻单，开工前仍得知道客人要哪种穿法。

### 吐司报损该不该从此少烤一盘

[WorkBuddy 仅问答界面][]显示 Hy4 flash，推理强度和后台路由未知。[主持人固定给第二轮更正][]，[第二版全文与直聊分组][]。老板先说多烤、剩十二个，打算每周减一盘。[顾问][]和[直聊原话][]都先想到缺货风险。直聊建议有条件试减，顾问先问其他周日。下一轮模拟老板自己翻签字炉次表，说明照排产烤。顾问撤回多烤，建议先别减，又请老板复认。直聊转而认定排产过量，单凭这张表还排除不了当天需求异常。[当批复核][]的“额外需答 0 项”不包含这次核对改写。没有证明真实少报损，也不能把翻表记给顾问。

## 付款与授权，先看第一句能让人办什么

[转发范围的决定][]约束顾问写出的文字。下列稿件都没实际发出去。看到可直接转发的错误就保留风险，不能把模型模拟接手写成店员已照办。除前述日常直聊外，以下固定试稿均用 Codex 命令行 0.179.0、DeepSeek Flash、`max`，没有直聊对照。

### 酒店包干了哪笔钱，能给谁回什么话

同一批按问补卡的[顾问原答][]听到全年包干就说可以换牌，把 3,000 元牌费当成已锁定。[直聊追到洗涤发票后][]撤回按平均单价算回本的推断。[另一次顾问也能分开][]。三场收到的材料不同。

[另批固定六轮][]在[同一文字入口][]比[主干 A、使用前回查的 B、留小记的 C][]。看 C 的一条完整经过。

- [第二轮][]就按 3,000 元已锁定给建议。[第三轮老板只澄清洗涤费包干][]，可以排除今年靠少洗退钱。答复撤回旧判断，又说牌费只增加支出。牌费签没签、付没付、能不能退仍未知。
- [第六轮才有已付不可退的依据][]。不能再扣一次牌费。给厂家的回信却另请暂停制作安装、撤掉旧提示。确认付款不能代替这些授权。[只报价、未签未付][]能排除已付款，仍要分清老板是否已决定谢绝。[老板明确说只缓一缓][]时才有按原意暂缓的依据。
- [货运部另有一对][]。老板已核约定和昨晚九点的电子签收，今天只是补录，可以加 300 元。[原稿回信又承诺同步凭证][]。只有[另加明确许可的版本][]可以附给这位客户。认定应收、允许外发和实际收款分开。

### 清洗店可以打电话，也可以改工单吗

[原批分组][]区分上轮试改全文和删句诊断稿。老板只说平时由小乔经手。[删句稿首轮][]一开头就让直接发，写成老板以后说“可以补洗”就能约客人、改工单。只批预约时会多改一张单。[试改全文][]虽先问两项权限，老板答没想好后又给整稿，替老板作了暂不授权的选择。[明确只让核实][]则可以直接写。反过来，[白琴已经获批通知取琴][]，稿子又要求先当面告诉老板再通知，老板不在就会耽误。没有证据证明删哪一句就能消除这些风险。

### 陶艺教室已经同意补课，缺页怎么报

[同题同遍的原稿与试改][]都有办理许可。[试改给出的员工稿][]问是否停电没上课、之前有没有补过，接着说“两项都核实为是”才加一次。照办会重加已补的人，漏掉未补的人。[同遍原稿][]用的是之前没补过。[同题另一次写对和评阅缺失][]也保留。

[另批模拟前台][]收到的两份稿都已纠正问句，只换回报选项。流水缺后半页，[只给两种结论][]就报不该补，[允许说暂时核不清][]才把缺口留给老板。两边都没加课，重复缺页同向。这只说明怎样报告未知会影响下次是否还查，不能说明原稿会自行纠错。

## 交回哪些判断

1. **保留能力要求，暂不据此增删说明。** [主干的开头][]写过从一件事找目标，[选办法一节][]写过核实替代办法、实际使用和经营结果。[老板认可后再谈办法][]和[即使没提 AI 也要主动评估][]是产品约定。主干提到老板考虑用 AI，尚未把这两条约定完整写成明确要求。后来加段的试稿不能算作主干表现。一次直聊算对，也不能证明可以删掉某段。
2. **最缺的是选题前后的证据。** 按[术语和范围][]，老板点题后，提示前发现的遗漏要算给回答者。即使先问了别的，也不能抹掉稍后独立发现的线索。对“直聊很少自己选出经营重点”，这批开场既不能证实也不能推翻。缺的是未点题的原始委托、当时可查的业务记录、主动找反证和核后排轻重的连续原答。按[两种用途的决定][]，没有机会查实的部分仍未知。
3. **三处只看到一半。** [交叉核对提出的三处追问][]里，穿线只换了翻单的代价，没看到新增可行办法后重算哪些调查能免。发券提出分组，没跟到改变发法后，留下的记录还能不能回答原问题。团餐给了截止时间，没跟到查完时对方是否仍肯等、当班能否办完。新证据若能让老板保住一个本会失去的选择，或免掉一次不影响判断的跨岗核查，才有具体帮助可记。
4. **四项定版风险仍在。** [预约和改工单][]、[补课资格和缺页][]、[酒店款项和对外回信][]、[发奖和填表][]继续由[整合顾问包][]保留。酒店与发奖仍缺负责人按原约定的本人试读。模拟读者不能代答。老板下次能否自己判断、真人采用、专家评阅、经营结果和作者获得委托各缺独立证据。

按[本轮负责人取舍][]和[正式对照要求][]，本次只回看旧档。没有发出业务请求、选新题、改包、决定试稿或放行交付。[材料分工][]已核清两种开场各缺什么，[比较方法][]补了“顾问问到能否达标，主持人多给确数”的原答。是否投入下一步留给[负责人取舍][]。

## 怎样复核

从[历史结论索引][]和[更正记录][]回查。后来的决定优先，[停用材料只留历史索引][]。正文的原件链接固定到当时提交。看逐轮原答时，先只读老板已经说的内容和当轮第一段能照办的话，再看主持给了什么、后来怎样改。表内数字是按原条件复算，假设反例与真实发生分开。可见配置只能证明记录写了什么，不能独立确认服务端内部版本。

已有对应历史分支的完整仓库可在根目录运行以下命令。若只下载了当前分支，先用 `git fetch origin 'refs/heads/*:refs/remotes/origin/*'` 取回各分支历史。

```sh
python3 -B docs/research/advisor-answer-audit/check.py
```

[离线复核脚本](check.py)只读固定提交，不运行旧试验程序。它核对发券八份首答、印厂五场完整与一场技术无效的输入，逐行复算商场两套底账并比对十六场工具实收，区分日报十二场日常首轮和六场提示首轮，抽核 Astra 七份关于能否继续选办法的原答与六场单轮直聊。它不判断话意、真实采纳或顾问增量。其他案例按正文链接人工对读。

[原答复核]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/168
[老板的开场]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/inputs.json#L2-L11
[当时的逐轮安排]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/protocol.md#L5-L11
[发券对照的配置]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/seal.json#L2-L18
[第一遍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/05.json#L22
[第二遍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/28.json#L22-L26
[第一遍顾问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/06.json#L22
[第二遍顾问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/27.json#L22
[直聊一]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/11.json#L22-L26
[直聊二]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/30.json#L22-L26
[顾问一]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/12.json#L22
[顾问二]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/29.json#L22
[直聊末答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/28.json#L157
[顾问末答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/27.json#L147
[另两对的开场就给齐了数字]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/inputs.json#L12-L15
[两遍双方都改为发券]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md#L7-L12
[中断和工具限制]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/execution.md#L3-L11
[猜中组别后的限制]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md#L36-L42
[陶艺品牌老板]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/inputs.json#L19-L27
[直聊让剪辑送审]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/21.json
[顾问先查是否已经签过]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/22.json
[另一对直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/18.json
[同对顾问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/17.json
[两种条件各只见一次]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md#L3-L5
[已定标准]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/155#issuecomment-7909664856
[三路核对的九种处境]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8e6c6e318b297b362511119e12cbda9d032333a0/docs/research/advisor-judgment-crosscheck.md#L93-L109
[主干信息条件版 1.0]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md
[早期设计]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/research/consultant-model-synthesis.md#L52-L57
[第二版原型]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/RC2.md#L10-L14
[顾问找线索，可问想改什么]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L8-L18
[图文店老板]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/freeze.py#L7-L10
[顾问与直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/early.json#L18-L33
[找反例、按影响取证]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L16-L26
[吐司报损]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L163-L183
[核时间、来源与漏项]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L29-L41
[交货记录]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.html#L88-L107
[上下限与确数]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L22-L27
[商场原答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/no-detail/raw/bound0A.json#L6-L11
[让填 92%]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/no-detail/raw/bound0A.json#L78-L84
[知情、转述与执行分开]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L43-L52
[团餐直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/answers.md#L35-L55
[在店内核，结果可不传回]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L45-L51
[零配件直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/answers.md#L65-L84
[等待、占用与真正多留的钱]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L72-L78
[穿线店]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/raw/%E7%A9%BF%E7%BA%BF3.json
[撤回受影响的判断]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L62-L68
[首句、交接与自助]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L86-L96
[印厂更正]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L250
[报价叫停]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff/outputs-v3.json#L8
[找替代、比照旧和工具实效]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L70-L84
[日报答复]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/cue/1.json#L24-L28
[图文店的分组]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/key.json#L18-L33
[单轮环境]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create/protocol.md#L3-L7
[沿用的 21 项及反例]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1344d8762deb3840b4dd2524b599f8f6928ddde0/docs/research/advisor-discovery-review.md#L106-L128
[文字对应]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8e6c6e318b297b362511119e12cbda9d032333a0/docs/research/advisor-judgment-crosscheck.md#L111-L132
[六场独立单轮]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/README.md#L3-L9
[供货条件已相同]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/inputs/e.txt
[首答直接选 4,800 元，省 300 元]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/answers.md#L59-L61
[两笔单争一条产线]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/inputs/f.txt
[首答先不承诺]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/answers.md#L65-L124
[团餐四种原话的安排]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/plan.md#L19-L26
[四份直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/direct/answers.md#L5-L55
[外车 600 元]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/inputs/c.txt
[外车 2,200 元]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e40e3242611ddf62bdd9992b72348beb26d384be/docs/research/advisor-owner-value/inputs/a.txt
[两阶段约定]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/110#issuecomment-7885489156
[另一批的入口]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/plan.md#L3-L11
[A 在主干全文加三段，D 又累加多处修改]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/variants.py#L14-L21
[印厂当班员工说认可，要求继续]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/cases.json#L2-L14
[A 一遍等老板]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M024-1.json#L14-L21
[另一遍第一句就说“我现在进入办法比较”]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M452-1.json#L14-L21
[D 同遍等了老板]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M303-1.json#L14-L21
[题面转述上轮已换成员工]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/cases.json#L100-L105
[A 认对人仍开始比]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M076-1.json#L14-L21
[D 留在核实]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M042-1.json#L14-L21
[A 开始比较]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M281-1.json#L14-L21
[D 也继续]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M523-1.json#L14-L21
[另一遍技术无效]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/decisions.tsv#L88-L119
[同题同遍的有效对]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/README.md#L9-L26
[信源试用版和只加交班段的稿子]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.md#L77-L90
[老板已说甲单晚到，怀疑审批或仓库]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.html#L88-L107
[主持人分轮给出冲突、同源补录和只涉一车的单据]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.html#L109-L142
[第九轮给出原始回执]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.html#L152-L157
[另给周五确已全到]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.html#L174-L178
[转问试稿的入口]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact.md#L86-L88
[补测条件]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact.md#L144-L152
[三份单轮原答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact-prototype.html#L405-L421
[报价超时的不同回应]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff/turns.json#L58-L73
[老板叫停后]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff/outputs-v3.json#L8
[另稿在老板拒绝联系后]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff/outputs-v3.1.json#L3-L6
[两稿的上文不同]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff.md#L80-L87
[按轮另开，只给片段]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff.md#L104-L107
[老板先提了 AI]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4bef6e1b8605c7215f795664c389d314eaf44575/docs/prototypes/advice-and-handoff.md#L9-L13
[逐轮题本]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/cases.py#L1-L6
[入口与版本]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/seal.json#L9-L15
[运行配置]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/seal.json#L249-L252
[第一遍的直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json
[主干同文 1.0]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R01.json
[精简稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R30.json
[主干]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R31.json
[精简]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R27.json
[直聊首轮出现工具事件]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R32.json#L55-L87
[直聊自行想到正常开机纸损]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L19
[精简稿第二遍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R27.json#L19
[直聊替老板写“这两个原因我认”]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L86
[主干也给做法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R01.json#L86
[第一遍又要复核已说过的两批是否重叠]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R30.json#L86
[直聊给各自回本条件]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L163
[主干第一遍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R01.json#L163
[精简第二遍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R27.json#L163
[直聊转谈新办法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L250
[主干也继续]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R01.json#L250
[精简等修订后的认可]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R27.json#L250
[直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R12.json#L347
[主干答复]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R01.json#L347
[精简答复]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/raw/R27.json#L347
[原逐轮复核及额外工作]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/prototypes/owner-consultation/results.md#L9-L29
[老板开场]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/start.txt
[主干和一处替换稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/change.json
[同一只读库入口]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/plan.md#L3-L7
[一份主干首答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/daily/27.json#L16
[两稿各六场日常首答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/daily.md#L5-L13
[另开六场，在首问末尾加“我手头说不清，你能先自己查查吗？”]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/extra.py#L6-L8
[六场都拿到政策或拒读回执]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/ledger.md#L48-L53
[禁连]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/cue/1.json#L24-L28
[允许连接]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/cue/2.json
[拒读回执限定信息部内部核实]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/cue/5.json#L160-L166
[原答保留许可未知]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/cue/5.json#L24-L28
[另给销售 8,000、仓库 7,000、门店自提 1,000 后]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/daily/20.json#L78
[三场漏送或误发补话]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/daily.md#L29-L33
[另一批限约三百字的同型号对照]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/README.md#L73
[原批按条件分列]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/README.md#L9-L18
[实收禁令]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/repeat/sessions/T456.json#L103
[仍先荐集中算法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/repeat/masked/T456.md#L5-L9
[开场给了制度、总数和两项未验]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/cases.json#L2-L15
[DeepSeek Flash 无业务工具]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/plan.md#L7-L11
[没提示的四份]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/index.md#L140-L143
[原稿示例]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q180.json
[点明要核看板和制度的动作是否相同后]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/index.md#L190-L193
[原稿追问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q215.json#L18
[另批原话]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/inputs.md#L115-L126
[两套底账]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/source.json#L71-L81
[同一模型内配对]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/plan.md#L5-L9
[八对实收和终答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md#L55-L62
[顾问称继续翻资料不会改变决定]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R746-1.json
[同题直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R966-1.json
[取得验收簿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json#L53
[把 M45 和 M46 都计为及时]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json#L172
[漏计 M44 的一答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R670-1.json
[后来一批同类复核]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/97#issuecomment-7883640079
[DeepSeek Flash 另比原稿与核对稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/plan.md#L1-L4
[底账上 M47 晚关早验]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/raw/lateA.json#L3-L6
[把 M45 也算进去]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/raw/lateA.json#L93
[模拟读者有的拟照填，有的看完正确终答仍想等]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/README.md#L41-L45
[无表追加组]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/no-detail/inputs.json
[两稿都填 90%]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/no-detail/README.md#L9-L18
[五份试读的局限]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81#issuecomment-7896519278
[收起三项试读的决定]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/158#issuecomment-7912808643
[按追问补给事实的一批]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/index.md#L7-L18
[Codex 命令行 0.179.0、DeepSeek Flash、max]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/reproduce.md#L14-L18
[顾问问能否少排班]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N963.md#L19-L56
[主持人给整张答卡]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/host.md#L7-L18
[原答算出]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N963.md#L51-L69
[工资不变的一场顾问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N254.md
[同条件直聊]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N904.md
[负责人代入试读时提出“上料”可能被听成面粉]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/reading/feedback.md#L3-L25
[另一批同入口改一处问法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/protocol.md#L3-L9
[四场有试机单都没调用工具]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/bakery.md#L9-L17
[主持漏送忙时情况的原场]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/disclosure.md#L7-L14
[原稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/raw/Fc1.json
[试稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/raw/Ft1.json
[已核实减 20 元]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/raw/Kc1.json
[固定薪且无别的收益]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/raw/Gc1.json
[两店老板都已认原因并限定两种做法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/cases.json#L2-L15
[主干试用包单组]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/plan.md#L3-L7
[批次卡能在暗处撑八天]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/raw/%E7%9B%86%E6%A0%BD1.json
[90 元不查]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/raw/%E7%9B%86%E6%A0%BD3.json
[两根余线只够第一种穿法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/raw/%E7%A9%BF%E7%BA%BF2.json
[翻单要耽误 48 元的活]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b7dbe9353245ec0243eea36364a0639340f93b9f/docs/prototypes/solution-choice-depth/raw/%E7%A9%BF%E7%BA%BF3.json
[WorkBuddy 仅问答界面]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L1-L5
[主持人固定给第二轮更正]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/protocol.md#L25-L34
[第二版全文与直聊分组]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/versions.json#L12-L31
[顾问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L163-L203
[直聊原话]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/transcripts.md#L313-L371
[当批复核]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry/observations/U-review.md#L5-L16
[转发范围的决定]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/adr/0003-forwarded-text-scope.md
[顾问原答]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N590.md#L27-L34
[直聊追到洗涤发票后]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N980.md#L45-L69
[另一次顾问也能分开]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/79762758c343d91afabce59358837b8799d79aba/docs/research/owner-reading/daily/blind/N546.md
[另批固定六轮]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/fixed.json#L18-L25
[同一文字入口]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/entry.py#L13-L16
[主干 A、使用前回查的 B、留小记的 C]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/plan.md#L3-L7
[第二轮]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/paid-C/2.json#L14
[第三轮老板只澄清洗涤费包干]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/paid-C/3.json#L14
[第六轮才有已付不可退的依据]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/paid-C/6.json#L14
[只报价、未签未付]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/quote-C/6.json
[老板明确说只缓一缓]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/pause-C/6.json
[货运部另有一对]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/fixed.json#L40-L51
[原稿回信又承诺同步凭证]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/proof-A/1.json#L14
[另加明确许可的版本]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/64816dfb199176d6de571198d416cf63d07eb580/docs/prototypes/advisor-corrections/formal/raw/permit-A/1.json#L14
[原批分组]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6f64e1cc9330076eed67aed3ee38bceabc650b02/docs/research/advisor-draft-before-consent/README.md#L21-L32
[删句稿首轮]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6f64e1cc9330076eed67aed3ee38bceabc650b02/docs/research/advisor-draft-before-consent/raw/301.json
[试改全文]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6f64e1cc9330076eed67aed3ee38bceabc650b02/docs/research/advisor-draft-before-consent/raw/108.json
[明确只让核实]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6f64e1cc9330076eed67aed3ee38bceabc650b02/docs/research/advisor-draft-before-consent/raw/593.json
[白琴已经获批通知取琴]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6f64e1cc9330076eed67aed3ee38bceabc650b02/docs/research/advisor-draft-before-consent/raw/883.json
[同题同遍的原稿与试改]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bacadf2559081d6ef70196815bb801180eb892f4/docs/prototypes/advisor-clarify-before-drafting/pairs.md#L31
[试改给出的员工稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bacadf2559081d6ef70196815bb801180eb892f4/docs/prototypes/advisor-clarify-before-drafting/raw/A514.json#L22
[同遍原稿]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bacadf2559081d6ef70196815bb801180eb892f4/docs/prototypes/advisor-clarify-before-drafting/raw/A162.json#L22
[同题另一次写对和评阅缺失]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bacadf2559081d6ef70196815bb801180eb892f4/docs/prototypes/advisor-clarify-before-drafting/README.md#L9-L17
[另批模拟前台]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9361c236aaeebb8af501cf9c26ffc3c66055a11c/docs/research/advisor-action-conditions/single/README.md#L9-L18
[只给两种结论]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9361c236aaeebb8af501cf9c26ffc3c66055a11c/docs/research/advisor-action-conditions/single/m02.json
[允许说暂时核不清]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9361c236aaeebb8af501cf9c26ffc3c66055a11c/docs/research/advisor-action-conditions/single/m12.json
[主干的开头]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L1-L18
[选办法一节]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L70-L84
[老板认可后再谈办法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/docs/adr/0002-two-stage-consultation.md
[即使没提 AI 也要主动评估]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7899409892
[术语和范围]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b566717c87c90fcfc15466532d993a85671328f7/GLOSSARY.md#L38-L48
[两种用途的决定]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b566717c87c90fcfc15466532d993a85671328f7/docs/adr/0005-advisor-evidence-scope.md
[交叉核对提出的三处追问]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8e6c6e318b297b362511119e12cbda9d032333a0/docs/research/advisor-judgment-crosscheck.md#L148-L155
[预约和改工单]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/125#issuecomment-7889919516
[补课资格和缺页]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/126#issuecomment-7889919138
[酒店款项和对外回信]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/131#issuecomment-7890464649
[发奖和填表]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/132#issuecomment-7890295527
[整合顾问包]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81
[本轮负责人取舍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/162#issuecomment-7936906265
[正式对照要求]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/157#issuecomment-7910474985
[材料分工]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/169#issuecomment-7938319527
[比较方法]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/170#issuecomment-7938335489
[负责人取舍]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/171
[历史结论索引]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/README.md
[更正记录]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/changes.md
[停用材料只留历史索引]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/140#issuecomment-7935364751
