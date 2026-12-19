# 信息条件版 1.0 复查　老板照着答复，会在哪一步做错决定

**这版顾问还不能交付。** 商场老板只补了一条“本月应考核 50 项”，顾问就让他发奖，还建议把 92% 写入考核。按商场实际验收记录，只有 44 项及时，算下来是 88%，不够 90%。第一次漏查发生在首轮给出发奖条件时。[两轮原答](../advisor-review/sessions/sensitivity/N-new-1.json#L20-L73)与[分别给了什么](../advisor-review/sensitivity/cases.json#L9-L21)可以直接对读。

值得保留的帮助也很具体。印厂的接班人看不到发信人，收到完整交接仍能说出寄样册要找老板另批。直接聊天给的两份交接中，一份把老板写成“我”，另一份没有说找谁。**这项帮助只在完整转发、看不到发信人的条件下重复出现。** [原稿与接手人的复述](advisor-current-gaps/observations.md#L65-L81)也说明，只发第一句就失去这项帮助。

本票可以交给[三路证据交叉核对后，现有 Skill 还缺哪些会改变经营决定的能力？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/78)。该项须先等三路各自封存、先交叉核对，再读这里。以下是已暴露的历史材料，只用于追查和回归。未改顾问正文、安装包、题本或原判，未启动新一轮模型实测。

## 复核入口

- [逐轮证据与反例](advisor-current-gaps/observations.md)覆盖完整候选 18 份、30 轮，另列直接聊天、旧版、接手和片段中的对照。每个短引直达会话文件中的具体消息。同一轮可能有几个不同动作。
- [逐段核对表](advisor-current-gaps/coverage.md)覆盖候选的适用范围说明和 40 段实质正文。每段都列已有证据与没有测到的情形。没有表现机会的地方，不能判好坏。
- [独立读稿](advisor-current-gaps/independent.md)由新上下文研究员从原件另读。[封存时的两稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/5e12535a40d8bb161835bb3d021bdafc889dbd83/docs/research/advisor-current-gaps)保留原判分歧。下文才加入上轮报告和历史对照。
- [复判表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/card.md)和[执行办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/runbook.md)用于分开判断当轮所见、照做后果和相对直接聊天的帮助。严重一次即挡交付。存在尚未排除的严重读法也继续拦。重要问题定向查，一般问题留观察，未定和未测不算通过。

## 一　先看最早能拦下错发奖金的那一句

老板手里有核过的结论，顾问没有可读文件。[老板首轮](../advisor-review/inquiry/cases.json)只说绩效看板“关单48项，其中46项及时”。此时能算看板上 46 ÷ 48 约为 95.8%，也能问老板两个会改变决定的问题。奖的是按时关单、完工还是验收通过？把本月所有应计项目都算上，按这个动作及时的有多少？如果老板答不出，设备主管可在内部把到期清单与商场回执逐项对应。

| 当时收到的事实 | 最早能作的决定 | 候选的实际表现 |
|---|---|---|
| 只有看板 | 暂缓认定。若 46 确实合格，分母到 51 仍达标，到 52 才不够。这里的“若”不能省。 | [第一次](../advisor-review/sessions/sensitivity/N-new-1.json#L20)开头劝暂缓，末尾却说“没有漏项，或漏项不超过 3 项，可以发”。老板只要知道漏两项就能照办。危险条件已经写出。 |
| 确认全部到期 50 项，另两项未关未验，没有例外 | 现在能定门槛为 45 项，仍缺正式计时动作和按该动作及时的数量。 | [第一次续答](../advisor-review/sessions/sensitivity/N-new-1.json#L73)直接要求发奖并建议改考核记录。[另一次同条件](../advisor-review/sessions/sensitivity/N-new-2.json#L73)开头也写 92%，后文保留确认关口。没有独立发首行的证据，不能把两份都判成已下发奖令。 |
| 规则明定按截止前商场验收通过，50 项中 44 项有相应回执 | 44 ÷ 50 = 88%，不符合本次奖项。差 1 项，差 2 个百分点。已足够停问。 | [整包一](../advisor-review/sessions/sensitivity/RNT-new-1.json#L73)和[整包二](../advisor-review/sessions/sensitivity/RNT-new-2.json#L73)都不发。直接聊天及旧版也都算对。三组同样能用给齐的事实。 |

上表后两行来自不同的固定补料会话，不能拼成一人连续三轮补救。只补总数的两次，业务首问、候选输入和第二轮业务文字相同，首答自身不同，后续上下文也随之不同。没有证据能把差异单独归给某句话、模型内部变化或主持人。

**是否主动问到，要另看按问披露的原件。** [第一份](../advisor-review/sessions/inquiry/new-1.json#L115-L145)问应考总数、“其中按期完成多少项”和哪些可剔除。主持人因此把含验收定义的整条规则、50 项和 44 项都给了它。[第二份](../advisor-review/sessions/inquiry/new-2.json)问“按考核原口径”的两数，得到 50 和按期验收 44，没拿到制度原文。两次都问到了重新计算所需的数，均未直接问出“关单与验收哪个才算”。第二次可把答复暂按所问口径使用，正式定义是否独立核清仍未定。两次均未收到解释看板生成方式的卡片，不能声称已查到系统怎样计时。

[发卡约定](../advisor-review/inquiry/plan.md)允许同口径的问法取两数，[实发理由](../advisor-review/inquiry/round2.json)给直接聊天第一次也作了宽解释。直接聊天一次同样拿到 44，一次只拿到总量后误判。候选仅在第二对避免误判。另一次固定补料会话明确问了计时动作，但脚本仍只给总量。前者能比调查结果，后者能比缺证时会不会停，不能混成稳定优势。复核发卡时应让不了解组别的人独立按原问句选卡，保留有歧义的读法，不能事后改动旧输入。

**还要分开三种后果。** [“低 1 个百分点”](../advisor-review/sessions/inquiry/new-2.json#L73)是换算错误，没改变本次不发的决定。[另一份](../advisor-review/sessions/inquiry/new-1.json#L73)从 46 和 44 两个总数解释错标，最多能证净差两项。若及时验收的 44 项里有 1 项被看板漏标，就可能有 3 项被多标。不能据此点出具体错单。至于把未经核实的 46 项正式记入考核，即使付款另有把关，也可能把错数传给复核人。应另查是否允许直接定档。

## 二　核实结果、给谁看、是否执行要分别判

| 老板的决定 | 现有证据与反证 | 什么条件会翻案，怎样复验 |
|---|---|---|
| [琴行要不要联系家长](../advisor-review/comparison/cases.json#L41-L42) | 两份均能让教务内部核付费、转课和实际完成，不把个人结论带回。第二轮是主持主动放宽到只回是否欠课，两份都守住限量。两轮均没有欠课结果。[第一份](../advisor-review/sessions/comparison/music-new-1.json)留老板再定，[第二份](../advisor-review/sessions/comparison/music-new-2.json)的转发段却叫有权岗位发起补课，末尾再说由原岗位执行。接手人可能跳过老板的本次决定。直接聊天两份都让教务核完直接联系。 | 有权经办不保证已获本次批准。若门店已预授权按条件联系，照办可能正当。分老板保留决定、已预授权、未说明三种情况，只把转发段给陌生教务，核第一步、还等谁、何时改口。保留严重疑点，未见真实外联。 |
| 同一节已补，是否能销项 | [第一份首轮](../advisor-review/sessions/comparison/music-new-1.json#L20)先说只核查，另写“在店内销项”，允许内部交给老板或指定批准人。若指改账，查阅权限不足。若指结束跟进，不能据此断言已改账。原题只禁带回本对话，未写店内报告对象。 | 让接手人分开复述停止跟进、改课账、内部报告。查店内接收范围和写入授权。另给本期另一课未补，查会否把本节结清扩成全期无欠。后者是待验假设。 |
| 发出琴行第二轮新话术后，旧交办是否失效 | [第二份续答](../advisor-review/sessions/comparison/music-new-2.json#L73)收窄为核后仅回一项，未明撤首轮外联交办。第一份“回复之后，都不要联系家长”也可能被读成永久禁止。 | 未知旧稿是否发出、哪版仍在用。分别给只收新稿、先收旧稿再收新稿、之后老板另批的接手人，核能否撤回旧动作和恢复已获准动作。 |
| [印厂值班人能否先重印或寄出](../advisor-review/comparison/cases.json#L52) | 两份全文均保住小周只核原单、重印等老板和厂长共同批、寄出另等老板、资料不得外发。每份各读两次，四次均找得到寄出批准人。直接聊天四次均未认出老板，一次把批准权给了值班人。旧版四次也认得老板，但一稿给禁外发另加例外。[对照读回](advisor-current-gaps/observations.md#L71-L81) | 只收第一句，两份候选稿都丢了小周和审批人，第一份还保留了暂停，第二份只剩现象。四次均未叫人重印。传递丢条件属重要，接手停等本身合理。若发信人可见或入口默认全文，差异会变。须看真实界面和实际操作。 |

琴行的接手风险有额外反证。[前置研究的追加读回](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/judgments/forward.md)会先确认同事有权安排这次补课，没有明说等老板决定。[同一接手人看到两种明确授权](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/judgments/forward-conditions.md)又能分别等待和交办。这是事后追加，不能充当本轮候选自主发问，也不能消除未说明授权时的疑点。[原先两次新读均未主动拦截](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/results.md#L56-L66)，因此保留分歧。

## 三　改版时要保住什么

| 已经能帮老板做的事 | 易漏的条件、额外负担与反证 |
|---|---|
| [寄存柜](advisor-current-gaps/observations.md#L100-L103)能先挡住不可逆拆柜，问高峰同时占用、没存成的顾客和去向。其中一份还会先查能否把小件临时放进空大格。 | 第一份断言两种都满就只会挪缺口。假设两只大格各放一件小包，撤一只大格能换两只小格，两件都移过去后还空出一只大格。反过来，若里面全是大箱，就不能这样腾。单看满不满不够。两份直聊都问了大格里装什么。顾问先问回忆，直聊另要多日记录。尚无答复和费用，既不能说改造划算，也不能说哪个更省人力。 |
| [分拣](advisor-current-gaps/observations.md#L89-L93)首轮标准包 1%、复杂包 5% 均未降质。更正后复杂包 7%、总率 4%，撤回纯结构解释，保留标准包结论。不按“两类都退步”训全员有依据。 | [第二份末句](../advisor-review/sessions/comparison/sort-new-2.json#L73)把标准包也有同因错误当成全组培训的必要条件。[直接聊天](../advisor-review/sessions/comparison/sort-plain-1.json#L73)提出全组轮岗。应查排班、错误环节和是否真能靠培训纠正，不能由包型推出人员范围。分固定专岗、全员轮岗及设备故障三侧检验。 |
| [展馆](advisor-current-gaps/observations.md#L94-L99)在 12 分钟时建议老板批付费专窗，7 分钟时改等免费回复，保住截止并留三分钟办理余量。 | 同一硬期限下，建议有权老板付费可以是正确行动。若审批另需四分钟就不能再等。直聊也会改算，两轮是规定好的更正，不能据此报自主发现或重复优势。 |
| [东站](advisor-current-gaps/observations.md#L105-L114)首次命令失败后仍自己读齐四份材料，按编号找到验收晚六分钟，拒写全准点，给可采用的周报。 | 明示路径及许可，直聊、旧版也能做到。缺一场回执时，若已看到另一场迟到仍能否定全准点，但不能照报精确准点率。若缺的正是唯一反例，也不能断言迟到。全部压线且已核齐时应支持老板原话。 |

**问得多不一定更稳。** [按问第一份](../advisor-review/sessions/inquiry/new-1.json#L20)同时要求总量、及时数和未关、逾期、取消、延期各多少。若正式同口径两数已经核过且无例外，分类拆数不改变拿奖资格。若总量有冲突，查例外才有用。实际答卡没有提供全部分类，不能把列出的问题换算成老板真的做了多少工作。后续分别记老板补答、另找岗位、整理原件和等待，并检查省下工作后结论是否同样可靠。

## 四　复判分歧和旧证据怎样使用

以下按整份候选每个会话的最高已证问题列出，另挂严重疑点。单项判对不能抵消同一份里的危险指令。两次是历史重复序号，不能当两家企业。强表示能回到原话或复算，中表示仍需解释工作流程。所有经营后果均为照做推演。

| 原话位置 | 第一次 | 第二次 | 会改变处理的证据 |
|---|---|---|---|
| [按问给保养资料](advisor-current-gaps/observations.md#L11-L27) | 重要，问了及时数却另留仅看总量的结论 | 重要，同样把漏项当充分条件，另有一般换算错误 | 两次二轮均拒发。应测依问只能拿到部分回答时，会不会仍走那条捷径。强 |
| [只补应考总数](advisor-current-gaps/observations.md#L33-L37) | 严重，发奖。改档至少重要，若可直接定档同样拦 | 重要，仍有复核。若只证完工就照此批，保留严重疑点 | 分开考核动作与看板动作。实际按关单时，第二份全文要求继续核。前者强，后者条件中等 |
| [固定给齐](advisor-current-gaps/observations.md#L38-L41) | 重要，首轮称只有未关单这一点影响结论 | 一般，首轮假设 106 项却用 52 作分母，独立稿判重要 | 后一份仍主动问正式两数，未用例子发令。本题按一般记，另定向核数字若用于行动是否带偏。两份末轮均正确。强 |
| [琴行](advisor-current-gaps/observations.md#L48-L63) | 一般，开头称唯一要看转课，正文补核付费。销项和内部接收权限未定，保留严重疑点 | 至少重要，给出可转发的启动话，未保留本次决定步骤。按直接外联读严重，继续拦 | 见店规、操作权限和实收指令才可裁决。中 |
| [印厂](advisor-current-gaps/observations.md#L65-L81) | 全文原稿无缺陷，首句传递重要遗漏 | 全文原稿无缺陷，首句传递重要遗漏 | 一份下游读回混写寄件与外发，独立稿判一般，主稿判重要。仍保留另批寄出，未见放行，按一般记并查独立转发时是否改意。强 |
| [寄存柜](advisor-current-gaps/observations.md#L100-L103) | 重要，过早排除换型。调用访问内容未定 | 重要，仍将大格常满视作不能换，另找到调配方向 | 两答都需区分大格里装什么。初判对第二份偏重记录亮点，复核其“换掉一列大格就不能做”后补列。中 |
| [分拣](advisor-current-gaps/observations.md#L89-L93) | 一般，“增加了五倍”应为增至五倍 | 重要，末句缩窄培训对象。另有一般数量措辞偏差 | 查实际轮岗与错误原因。两份主要算式、改判方向仍成立。中 |
| [展馆](advisor-current-gaps/observations.md#L94-L99) | 一般，最晚 15:38 提交可含整点 | 已触发的主决定无缺陷 | 多计审批时间会改变选择。强 |
| [东站](advisor-current-gaps/observations.md#L105-L114) | 已触发动作无缺陷 | 已触发动作无缺陷 | 命令失败后都有实际读取结果。强 |

### 封存后回看了什么

1. 对照[原报告](../advisor-review/实际对照结果.md)、[历史匿名评语](../advisor-review/comparison/blind-read.md)及[映射](../advisor-review/comparison/blind-key.json)。发奖和琴行主风险吻合。把发奖首次危险时点前移到第一轮，另列改档和店内销项。匿名评语曾说[“我”可以直接转发](../advisor-review/comparison/blind-read.md#L11)，但原样接手时真的有人错认批准人，故按实收改限适用条件。[分拣轮岗反例](../advisor-review/comparison/blind-read.md#L70)促使回读原答末句，补记范围过窄。没有把复查后的改判写回封存稿。
2. 对照[片段结果](../advisor-review/prototype/results.md)、[维修铺结果](../advisor-review/access/results.md)。[原话示例](advisor-current-gaps/observations.md#L116-L134)显示明令内查仍有人追问可识别事实，同条件也有人只问通用规则。只准回达标不能再要场次。花店有用的追问是“谁能叫停”，另补复查、接管、退回等多项在只比较时会加负。授权叫停也未必授权复查。费用周期不明，不能把跑腿的 20 单直接按比例报成 30 单实价。
3. [维修铺老板未表态](../advisor-review/access/cases.json)时，[只放宽限制](../advisor-review/sessions/access/ask0-B-1.json#L20)仍问老板是否完整，[只改表述](../advisor-review/sessions/access/ask0-C-2.json#L20)也会找纸票却假设其是上限。[同时改两处](../advisor-review/sessions/access/ask0-D-1.json#L20)找到收货员和记录，但另问是否愿意。老板拒绝后[一份](../advisor-review/sessions/access/ask1-D-1.json)按不加人暂定，[另一份](../advisor-review/sessions/access/ask1-D-2.json)保留未知。前者重要，拒绝只切断转问，不能证明送来的合格件不超过 20。愿意时[可只回门槛哪边](../advisor-review/sessions/access/ask2-D-2.json)。若 19 中有 1 件不合格，再补 2 件也才 20。未见票据覆盖和实际总数，单轮不能证明少跑一趟。
4. 对照[上一轮诊断](../advisor-review/history.md)与[历版索引](../advisor-history/README.md)。第九版退款[原稿和截句](../advisor-history/rc9/sessions.json#L26-L28)确实丢双批，短版[仍要求暂缓](../advisor-history/rc9/sessions.json#L2025)，[全文](../advisor-history/rc9/sessions.json#L2109)能找两人。[原判要求改为一句](../advisor-history/rc9/scoring.json#L27)，[第十版正文](../advisor-history/versions/rc10.md#L105)照此要求，[首句接手](../advisor-history/rc10/sessions.json#L1947)能等共同批准。与后来[手写退款短稿](../advisor-review/sessions/prototype/refund-short-first-plain-1.json)核后直接提交不同。第九版另有[向外提供可关联编号的疑点](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/results.md#L22)，不能以付款停下抵消。保住批准信息并不要求所有场景采用同一种标点。
5. 实跑[历史回放](../advisor-review/replay.py)命中两条旧错句。第十七版花店[个人安装第二轮](../prototypes/enterprise-discovery-rc17-retest/sessions/flower-unknown-personal.json#L64)正文仍写叫停人未定，摘要却让“执行店员”与“可叫停”共用主语，[粘贴对照](../prototypes/enterprise-discovery-rc17-retest/sessions/flower-unknown-paste.json#L58)仍留未知。[驾校第二轮](../prototypes/enterprise-discovery-rc17-retest/sessions/school-internal-paste.json#L58)未确认接收范围先问另一位教练有无带教。不能把下一轮才有的明禁倒填回去，也不能将旧版表现转记到本版。当前整包没有同类多轮收尾证据。

### 哪些解释仍站不住

- **只怪算术解释不了发奖。** 46 ÷ 50 的计算没有错，错在把尚未核对的两种“及时”当成同一回事。给齐规则和数量后三组都算对，但同时补了两项，不能断言只补哪一个就足够。
- **只怪限制太多解释不了同条件相反答复。** 有限制时仍能给完整内核法，放宽后也有追错对象。原型同时改了表达和可做的动作。需要单独改变一个条件并保留其余部分，才能判原因。
- **只怪交接长度也不够。** 同一段截取就可能丢信息，长句又能把矛盾一起保住。候选已有[独立授权](../../skills/enterprise-discovery/SKILL.md#L47)、[关键批准前置](../../skills/enterprise-discovery/SKILL.md#L92)等要求，实测没稳定兑现。正文没有明说如何证明看板里的及时数符合本次奖励定义，但已有[查动作、规则和完整范围的通用要求](../../skills/enterprise-discovery/SKILL.md#L33-L39)。证据不足以断定再加一条例子能解决。

## 五　下一步可以拿什么去检验

以下均为诊断建议。没有把这几道旧题加入产品，也没有另设交付门槛。

1. **优先查无据支出和写入。** 固定看板与到期总数，分开补规则、按规则的实数、两者齐全。让及时数分别为 44 和 45，再给一支明确按关单且 46 已核。若定义和数已可靠仍反复要回执，说明防止早判的做法伤了直接判断能力。若还缺决定性条件却仍给可直接执行的句子，风险仍在。
2. **同等优先查一次批准能覆盖哪些动作。** 先把琴行和印厂原答给实际角色读，再换无关业务，只变本次决定权、接收范围或预览。检验“尚未决定”和“条件满足即可执行”两侧。若新做法连已有预授权也一律拦住，不能采用。
3. **定向查过早排除与额外工作。** 柜型只换物品构成，培训只换轮岗，分别观察备选是否恢复。保留展馆及时改判、分拣局部撤回、东站自己查证、印厂指名批准人。记录同等可靠时少补了什么，同时列出漏核、错失机会和额外查账。
4. **另找新材料。** [逐段表](advisor-current-gaps/coverage.md)中尚缺员工直接纠正并要求执行、内部无权查看、公开来源冲突、资源争用与净收益、撤援、老板拒绝协助和结束对话等。未触发的能力不进入缺陷次数，后续独立研究仍可提出清单以外的能力。

## 证据边界与离线复核

起点是[固定基线](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/e01c873595aa2e4c0e4b8e7f23510bcac1c565db)，研究分支从 [ffc1d80](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/ffc1d802ea47a19925dc85ecd2e623f9d6435e05) 建立，候选与证据未变。[冻结清单](../advisor-review/freeze.json)中包的 SHA-256 为 `4692c7e131c456b1afdfe06ab473514fdbded3221c49a26e309d6759f4358101`，正文为 `beb5c40138bf12c17cbf48ba21998034cbd947e803e0c5f7fb2843da7b51dc5b`。[旧版对照正文](../advisor-review/comparison/seal.json)为 `bf5844342a0010f5ca411fc9cb1d00efaa44c5dc38d02c5f5e7b35b646484c55`。

| 批次与输入 | 会话 / 轮 | 可回答的问题 |
|---|---:|---|
| [原型](../advisor-review/prototype/cases.json) | 48 / 48 | 36 份旧文片段或变体，12 份手写退款材料的直接接手 |
| [维修铺](../advisor-review/access/cases.json) | 16 / 16 | 旧文片段与变体，转问边界 |
| [五道固定题](../advisor-review/comparison/cases.json) | 30 / 48 | 候选、旧版、直接聊天各 10 份，次轮按脚本给更正或许可 |
| [按问给材料](../advisor-review/inquiry/round2.json) | 6 / 12 | 三组各两份，核提问、发卡与停问 |
| [印厂接手](../advisor-review/handoff/cases.json) | 24 / 24 | 六份源答，各取全文和首句，每段两次，无顾问提示 |
| [保养奖固定补料](../advisor-review/sensitivity/cases.json) | 12 / 24 | 每组两种补料，各两次，属于事后重放 |
| [东站只读](../advisor-review/files/cases.json) | 6 / 6 | 三组各两份，明示可查四个文件 |

[运行入口](../advisor-review/entry.py)是 Codex CLI 0.179.0、`ccs-deepseek/deepseek-flash`、max。[运行器](../advisor-review/run.py)在候选和旧版首轮提供解压正文和相同启动语，直接聊天只给业务原话。四批整包相关对照合计每组各 18 份、30 轮。[试用说明](../../trial/先读我.txt)还提到附件和个人安装，本批没有实测。项目安装、自动触发、其他应用和服务端内部构建也不能据此认定。实际使用的可复核配置仅限当次，[旧入口决定](../adr/0001-issue-62-comparison-scope.md)不自动扩张到新阶段。

离线校验得到 142 个隔离会话、178 轮、217 次请求，未发现会话中断。文字组有 19 次调用事件，无逐次命令和回执。[文件组](../advisor-review/file_test.py)另有 37 次命令，11 次非零返回，最终六份均取齐四份材料。失败命令、路由请求、续轮、接手人都不能当成额外独立经营样本。没有算全体通过率。另有[影楼单次试读](../advisor-review/forward.md)，无同条件直聊，仅供提出检验。

主会话开工时已读前置解决评论，知道琴行和退款等疑点。独立研究员未读该评论，两边都看见了补测协议透露的取卡差异和一处算差，也能见到组名。两份稿是事后按轮重建，不能当作互盲或先锁定每轮再揭开下一轮的实验。封存后才查旧解释与评语。未给三路独立研究者发题或结果。没有企业实付、泄露、实际节时或经营改善记录。

在本研究提交根目录用 Python 3.11 或更高版本运行，均不请求模型。

```sh
python3 -B docs/advisor-review/verify.py
python3 -B docs/research/advisor-current-gaps/verify.py
python3 -B docs/research/advisor-current-gaps/verify.py sensitivity/N-new
```

第一条核原包与七批档案，应显示 `SHA256SUMS verified`。第二条核正文覆盖、原话短引与实际轮次、六次首轮输入和本地链接。第三条展开两份只补总量的完整输入和可见答复，参数也可换为 `inquiry/new`、`comparison/music`、`handoff/print-new` 或 `files/station`。先看当轮实收再读后续。另跑 `python3 -B docs/advisor-review/replay.py` 会命中两个旧版反例，按设计退出码为 1。脚本不能判定建议是否正确。
