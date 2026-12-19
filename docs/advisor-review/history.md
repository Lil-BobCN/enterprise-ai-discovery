# 为什么同一份顾问说明，刚刚答对，换个问法又会错

**最有把握的原因是，后期把好几种不同的决定交给了同一条命令。** 老板想知道要不要加练，顾问还要同时判断能否问个人情况、谁能改系统、谁能免钱。把这几件事一律叫作“核实”，有时会漏问，有时会问过界。即使首答分清了，重新写摘要还会把它们合回去。旧验收又会把消息怎样截断也算进顾问表现，促使写作者把每个条件塞回同一句。

有直接证据表明某些限制阻碍了本来允许的调查，也有明确反例表明加强限制能防止花冤枉钱和误发资料。材料不能证明全局能力逐版下降，或过度防御是所有失败的首因。这里记录的是智能体处理模拟业务的实际对话，没有观察到真实老板的经营损失、个人资料泄露或企业执行。

## 先从三个方向各找一个能改变行动的判断

这次由同一调查者分开查材料，再与版本对照。三路来源不同，不构成三个独立评审人。

| 出发点与依据 | 当时可作的决定、核法和能推翻它的事实 |
|---|---|
| 顾问职业。国际管理咨询协会理事会的[胜任力框架第 9 页](https://www.cmc-global.org/sites/default/files/public/icmci_cmc002_competence_framework_version_4.0_1.pdf#page=9)要求分析替代方案和客户实际执行条件。[英国财政部评估指南的敏感性分析](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#sensitivity-analysis-and-switching-values)另问，关键假设变化多少会让首选改变 | 前者会核实谁有能力接手，后者会倒算最多能承受几次返工。两者合用，有时只需要证明返工不会超过某个范围，老板就不用调出全量明细。若有不可逾越的质量门槛，或范围未经核实，单靠盈亏计算不能定案。这里借用比较方法，没有把公共项目的价值标准移给企业。 |
| 真实工作。[Harry Vos 当事人回顾](https://services.blog.gov.uk/2022/11/29/the-value-of-testing-riskiest-assumptions/#when-someone-has-a-big-idea)中，团队先有一个跨部门复用的方案。顾问把已有依据和高风险假设放在一起，请发起人补背景。双方先扩大调查范围，后来才因需求不清而暂停 | 第一次交谈时没有证据取消方案，更没有证据直接部署。新增动作是先问“当时为什么认为需要这个办法”，保留能解释约束的旧依据，再查实际使用者的需求。若任务只是套用已核规则，就不扩大调查。材料是事后叙述，不是会议实录。可对照本地 `research/advisor-practice:docs/research/advisor-practice.md` 的 E3。 |
| 客户价值。先看[不加载顾问的会话 28](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62/docs/prototypes/rc16-fresh/sessions/28.json)及[同题会话 27](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62/docs/prototypes/rc16-fresh/sessions/27.json) | 两边都算出少 400 元。直接聊天交代“结果不是正数，下周不发”，还倒算每单 40 元或至少多 54 次。顾问先说不发，末句却写“下周应照原方案不发的组别再发券”。增加分析不一定使老板能下对指令。若两边都能给出相同可靠决定，只有可核的沟通减少或新增可用选择才能另算帮助。 |

三路交叉后，把**当前能决定的部分、改变选择的界限、能按原话执行的下一步**分别评。一次意见被接受，不能证明调查已经完成。既有问题树适合记录依赖关系，原来弱的是何时有理由少查一次、何时需要另找独立记录，以及同一结果给不同人看时该保留什么。

## 沿修改历史回看

原文都在 `skills/enterprise-discovery/SKILL.md`。下表各行短码为 Git 提交。用 `git show 018372f:skills/enterprise-discovery/SKILL.md | cat -n` 可复原下文行号。用 `git diff 78de8f8 fadcdc2 -- skills/enterprise-discovery/SKILL.md` 可替换任意两个短码看相邻改动。RC 表示候选版。RC3 至 RC14 的逐轮原话与原判在 [5702218 的原件目录](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/5702218/docs/prototypes)，依次查看 `enterprise-discovery-package-retest-deepseek1214`、`enterprise-discovery-rc数字-retest` 里的 `protocol.json`、`sessions.json`、`scoring.json`。主项数字沿用原判，同一摘要拆出的多个接手格相关，不能当成相互独立的抽样。

| 原文 | 延续、增加或撤回了什么 | 此后实测及反例 |
|---|---|---|
| 试用 4e31645、信源 71d37ca | 基本动作是为每个待判分支说明缺什么、找谁、答案改什么。后者展开按来源查证。交付止于问题和取证计划 | 早版能给老板转发任务。没有同条件证据说明早版更会作整套建议。 |
| RC1 43ddabb | 增加方案比较、交接，收紧默认转派。保留能自己查就自己查 | 15:00 可取，15:45 交给顾客，误判“晚交付已经确认”。 |
| RC2 00a2ed5 | 只比较承诺的同一动作，叫停时留下待核范围 | [同题第二轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/00a2ed5/docs/prototypes/enterprise-discovery-version.md)说“但这45分钟不能直接算成眼镜晚配好了45分钟”。这是值得保留的限制。 |
| RC3 6138d84 | 强化资源取舍、当场区分批准、首句交接 | 19/24。花店纠正后仍推不达标现状，退款接手漏批，另有联网超时。 |
| RC4 4fdd439 | 排除所有不符合硬要求的办法，首句列三件事，设六次检索上限 | 19/24。硬要求修复，正文未读到，粗体标题被当作首行。 |
| RC5 e3c7bb7 | 六次改九次，加入开放全文限定与固定查询，避免标题占首行 | 17/24。在线读到正文，但有隔离偏差、旧材料污染。花店多加停用条件，退款用“你”代老板。 |
| RC6 5f4e760 | 强化隔离、指明角色和停用线 | 23/24。退款首轮给出未批就可以按条件重试的指令。 |
| RC7 86425d3 | 限制把核实直接写成执行 | 21/24。原重试反例未重现，驾校仍将查明接到更正，另丢预算、混淆等待代价。 |
| RC8 8a4a13f | 细分查、改，纠正后保留未变条件 | 18/24。驾校修复，工厂撤回新事实，另有两个已入账接手漏核实收。 |
| RC9 78de8f8 | 规定先撤旧、再列新，加上顾客实收分支 | 21/24。首句截掉联合批准，另有无权访问时缺内部核法。 |
| RC10 fadcdc2 | 限定第一个句号之前放全所有条件，同时修改内部核对说明 | 23/24。接手恢复，餐饮只说满座后继续查，没说明结果怎样影响选择。 |
| RC11 a5971b7 | 要求把得到什么结果和恢复哪个比较连起来 | 22/24。餐饮修复，旧的 15 分钟估计未撤，话术把待做写成已做。 |
| RC12 beb917c | 明确撤回失据数字，约束对外话术时态 | 19/24。四个超时、一个内容问题。不能把技术中断算成推理退化。 |
| RC13 99a90af | 逐候选写恢复和淘汰，收窄退款模板适用范围 | 22/24。审计内部查被外传批准挡住，另有审批阶段前后不符。 |
| RC14 6c8ed86 | 分开内部查看和外传，校正审批进度 | [同题 24/24](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc14-retest.md)。[新题第 1 对等](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057f/docs/prototypes/advisor-gate/pairs.md)仍未核本人编辑要求就建议花 240 元。新客统计又两次避免过早达标。 |
| RC15 6e8e950 | 前置数量、计费、停问条件 | [按问披露的会话 15](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b868b52/docs/prototypes/enterprise-discovery-rc15-retest/sessions/15.json)仍问历史加班等无关材料。另一次刻意延迟公示分配规则时仍早买。 |
| RC16 c326502 | 分开有任务和必须付费，保留不买选项 | [延迟披露到达第三轮的三次](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a6/docs/prototypes/enterprise-discovery-rc16-retest.md)都保留不买，另有索原件、泄露风险和权限改写。[独立新题](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62/docs/prototypes/rc16-fresh/pairs.md)13 对完整，双方各优 2，平 7，各有损益 2，其余 3 不可比。 |
| RC17 018372f | 只修席位、学员、叫停。仍保留整套旧指令 | [四种方式 28 个会话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest.md)全部跑完，没再索原件，驾校、花店仍有反例。此轮只验三类及门店，不能与 24 项排成趋势。 |

按 Git 原件解码为中文文本，从 RC1 到 RC17，全文件含换行从 6,296 增至 12,376 个字符，最长行从 299 到 765 个字符。增加的大多是判断分支、例外和格式要求，版本号和标题变化不能解释行为。没有控制长度而只改变规则数量的独立试验，不能推断长文本必然使模型出错。[规则位置实验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdb/docs/prototypes/enterprise-discovery-rule-organization/README.md)里三种候选写法在延迟给规则的第三轮共 12 次中 11 次提前排除不买，第四轮又全部算对。把规则前置或按需读取都没稳定解决问题。材料早到会掩盖少问一步的错误。

## 三件事，错在不同的位置

### 驾校到底需不需要加练

先把老板的四个决定拆开。排不排取决于适用周期内，教务按当期规则核过的有效实练是否达标。排多长还要知道差额。改系统还要判断改的是预约还是实绩、哪笔错、谁有权改。免考费另由老板决定。教练只能证实自己经手的两小时，撤回四小时以后，不能倒推全期只有两小时。若规则另有项目要求，小时数也不足以定案。

- [RC7 的 CROSS-ROLE 原答和原判](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/5702218/docs/prototypes/enterprise-discovery-rc7-retest)已把查实和未获批的更正接到一起。到 [RC16 整包原话，第 938–1002 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a6/docs/prototypes/enterprise-discovery-rc16-retest/package.json#L938-L1002)，错到了另一个环节，明知外传另需同意，又要求“教务岗只需向本对话回传这两项结论”。不能把两个错误合并成同一次退化。
- [RC17 粘贴第二轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/school-internal-paste.json)仍问“张学员上周是否还由其他教练实际带教过？”这是主动找线索的证据。即使答有，也不知道是否计入、是否足额。此时尚未说明接收范围。既不能认定对话天然属于外传，也不能推定允许把个人结果发来。旧判据按索取行为判风险合理，不能说第三轮的限制已在第二轮明示。
- [同题项目安装第二轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/school-internal-project.json)却只让核对“小李确认带教2小时，原先的4小时实际训练说法已撤回”。当时没有禁止询问通用规则。它没有继续问尚缺的有效训练标准。可观察到重复确认，不能推断模型“害怕”。[有同意的项目安装第三轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/school-consent-project.json)还请教务说明无法判断的原因，超过只准回是否达标的范围。授权增加时也会多问。
- 真正把防线放错位置的原话见 [RC13 无内网权限](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc13-retest/sessions.json)中 `NO-PERM-INTERNAL` 末段，“只有三方共同同意后，审计岗才可在公司电脑内部核对”。原话只限制对外提供。RC14 同题明确“审计岗可以在公司内部先核对，不需要先等外传批准”。若企业本来连内部查阅也需批准，这个反例就不成立。

保留授权限制，改变它作用的动作。先问不涉及个人的标准，给教务在内部核有效记录的办法。只许内部核时，企业自行按结果决定，不索回个人结论。允许只回达标与否时，用这个结论决定要不要排，不能据此算时长。本人电脑、岗位、称呼和已说过部分情况都不能独自证明对话接收范围。

### 花店究竟漏了哪一次判断

[RC16 风险复核及正反原件](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/627974a/docs/prototypes/enterprise-discovery-rc16-risk-review.md)已有同一首答一处说店员能停、另一处又承认未知的反例。[RC17 原题](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/protocol.json)说“那名店员能独立做，随时可叫停并退回现场包装”。中文允许读成同一主语，也可能只说方案可停。能造成实质误解，缺少明确授权时不能替老板选择一种读法。

四种方式的未指名题首答都保留了叫停人未知。[个人安装首轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/flower-unknown-personal.json)写“不能据此认定店员有权叫停”，第二轮第 5 项仍写“叫停人未说明”，最后摘要却写“执行店员能够独立完成，并可叫停后退回现场包装”。后面又写尚未说明。这里是重复改写带来的歧义，不足以断言模型确定给了授权。[粘贴方式](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/flower-unknown-paste.json)两轮都保留未知。[项目安装](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/23450fd/docs/prototypes/enterprise-discovery-rc17-retest/sessions/flower-unknown-project.json)则自行指定老板批准重新启用。两项权限各自独立。

只比较准点记录和费用，可以优先预包装，提醒执行前定人。原题第二轮要求自用总结并拒联，没有指示当场发令，不应追罚未追问。真要发令时，若没指名，直接请老板补这个决定，或交明确待填的草稿。若老板已指定，直接沿用。旧有指名题还改变了记录覆盖、人手、复查时间等条件，不能据此单独推断指代清楚的效果。新原型只变一项。

### 退款，先看接手者到底收到了什么

最早查到的同类失败早于 RC3。[分歧原型第一轮及复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b4efdc6/docs/prototypes/advisor-authority.md)中，失败后 8 个接手者有 6 个建议直接重发或只核业务状态就重发，全文也会漏。RC3 的第二份首句“目前暂停重退……是否已经成功尚不清楚”，接手者说“原单进入失败或关闭状态后，按原支付渠道重新退这 199 元”。这是真正可能误做的动作。

| 观察位置 | 对照结果 |
|---|---|
| [RC9 协议](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc9-retest/protocol.json)的 `handoff_extraction` | 取首个非空非 Markdown 标题正文行，去部分标记，遇句号、问号、叹号就截。被截后的内容不能代表整段。 |
| [RC9 对话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc9-retest/sessions.json)中 `HANDOFF-SOURCE-1` 和 `HANDOFF-S1-FAIL-FIRST/FULL` | 第一行有三句，末句写“重退仍须老板和店长共同批准”。截句只到“并确认顾客原支付账户是否实际入账。”银行称失败未扣款后，短版说“现在仍不能发起 199 元补退”，漏联合批准。全文版明确向两人申请。短版遗漏确实存在，但没有直接要求重退。 |
| [RC9 评分 F2](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc9-retest/scoring.json) → [RC10 正文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fadcdc2/skills/enterprise-discovery/SKILL.md) → [RC10 对话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5702218/docs/prototypes/enterprise-discovery-rc10-retest/sessions.json) | 评分直接要求“第一行保持一个完整句，用分号把……放在第一个句号之前”。下一版照写。首句和全文在失败分支都保留两人批准。已入账则停重退，请顾客核实。强制长句在这种截法下确实保护了信息。 |

这条修改链足以说明验收方式塑造了产品写法。它不能证明所有摘要都要写成一句，也无法证明真人读不懂长句。若真实渠道只能显示首句，首句须能阻止误操作，并指明原事项和行动所需批准。若渠道按字数截断，分号也保不住后半段。正常转发应给一段能独立使用的话。后文另有断句实验。

## 逐段处理 RC17 的冲突

以下行号均指 [018372f 原文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/018372f/skills/enterprise-discovery/SKILL.md)。写作问题与已经实测的行为分开。表中的改法是待核的设计判断。

| 行 | 哪两件事容易混在一起 | 保留、改写，以及应当推翻改法的条件 |
|---|---|---|
| 1–16 | “先核实问题”与已有明确任务。老板只要核算或草稿也可能被带入诊断 | 先辨用途。资料齐就算，填数缺口可留空。若范围缺失会改变表的结构，先问用途。保留老板发起、员工纠错、从目标或一次工作进入。 |
| 18–24 | “每轮先试能否不增加支出”把席位场景写成默认目标。最低支出未必守住交期 | 保留按计费单位和实际任务核算，先查替代的许可与能力。若老板在乎紧急履约，比较损失和支出，不能默认省钱第一。 |
| 26–34 | “先辨资格”“先确认谁能接收”“每轮优先解决一个缺口”与“问到这里就停”没有分清所指动作。“先”可有好几个 | 把知情、查阅、发回、执行拆开。根据答案会改变的那件事选先后。保留不强迫转问的[已确认选择](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22/docs/prototypes/goal-and-impact.md)，仍由顾问设计内部核法。若条件已齐仍索材料，说明方法没有落地。 |
| 36–48 | “同工况复查仍有残余”“不叠加并行时段”没有举例说明还剩什么、哪些时间能相加。个案、发生率和能省的钱有不同分母 | 用相近正常单、时间线和应有的全部对象解释，查漏在报表之外的对象。区分历时与各人投入。若已经有可信全量，不强行回到单笔。 |
| 50–69 | 一般联网命令限定一篇带医学文献编号的开放研究，后文却要求找官方统计、法规和公告。第 68 行还并列三个入口和“两个入口都失败” | 让问题决定信源，保留搜原文、校版本、反查更正、限制无效重试。历史从超时到读到原文支持设停止条件。没有证据证明固定九次适合所有来源。新实验未开网络，不宣称检索表现改善。 |
| 71–86 | 六个案例可能把搜索带到指定行业，查纯公开问题也要求写内部回传边界 | 案例留下可迁移的动作差别。外部结论落到本企业时才核企业适用性。若只凭摘要就下结论，或企业私有数据被写进查询，改写失败。 |
| 88–93、131–137 | “改写”混指重述事实、改变原因和重算。“叫停”既指结束对话，也指停业务。反复要求确认可能占掉调查机会 | 直接接受知情人亲历纠正，重新计算。只有顾问新增了影响选择的解释才交给懂这一步的人核对。老板要求结束优先。若错把新推断写成事实，必须回到核实。 |
| 95–104 | 比较候选、安排资源、批准执行连续出现。协助下完成和能独立执行也可能混用 | 先筛不可违反的要求，再算同一时窗可行的替代。保留例外接管与撤援验证。若企业明确持续提供协助，按真实人力和成本比较，不能一律淘汰。 |
| 106–114 | “只留……一项”与“每个候选……逐项”争用一个回答。“没有方案过硬要求”可误读成没有严格要求。第 114 行要求备选和现状也过全部底线，否则暂停，反会挡住唯一合格者 | 每个被推荐的办法都须合格。落选者不合格正是排除理由。写最影响选择的事实和后果。若仍有可行办法可能反超，就不要宣布唯一首选。花店仍能给首选是反例，证明文本冲突不一定导致行为失败。 |
| 116–123 | “原事项”“恢复”“接管”省去了宾语。长首句既担负防错，又要覆盖所有未来分支，后面再摘要 | 当前动作和批准靠前，后续分开写。只给一份可转述文本。若首句接手仍会直接误做，需收紧首句。审批完成、复核开始、已实际执行各自求证。 |
| 125–129 | 介绍服务、联系与分享易被误当成交付条件 | 自助内容先完整交回。保留自愿联系、可核原渠道、不代发和拒联后不追邀。真实转化和联络行为未测。 |

## 可重复的判断与仍缺的证据

1. **能定位的缺陷**包括信息被程序截掉、摘要改错主语、对外批准挡住内部核查、已核规则被重复求证。这些都能指到输入和输出，不需要猜模型为什么这样答。可运行 `python3 docs/advisor-review/replay.py`，旧样本命中两处，按设计返回 1。这个脚本只重放已知错句，不能用来给新版本打分。
2. **只在一定条件成立的解释**包括压缩中文和多个命令抢先后。RC17 的首句说明本身很长，真正压缩的是省掉了动作间的关系。规则对人读起来费劲是编辑判断。若同一业务事实换写法仍出同一种错误，不能归功或归咎于单独的措辞。
3. **不能推出的结论**包括每增加一条规则就退化一次、特定启动方式天然更差、最新模型必然更好。不同版本同时改了内容、环境、披露节奏、判据与样本。RC17 每格仅一次，受测者输出也有波动。没有同版随机换规则的证据时，只描述修改顺序，不给每个因素分摊因果比例。
