# 顾问明明能查，为什么还会让老板去查？

**这版已经写了“你能查、能算的部分自己完成”。最值得先查的是，顾问凭什么认定手里的数已经够用。** [第 24 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L24)允许事实足够时直接作答，[下一行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L25)在判断还缺关键事实后才要求先查。两条都有道理。全文有很多辨认资料的办法，却没有把“怎么知道这项记录真能回答老板的问题”明确放在这处分岔之前。读原文能找到这个空当，无法断定哪次答错由它造成。

举个**虚构的例子**。面包店老板问“上周送货这么慢，还能给司机结全款吗？”合同看门店签收时间，首页显示的是司机点了“送达”的时间。顾问可能直接采信首页，可能让老板问店长，也可能自己查了签收表却算错。三种情况会让老板付错同一笔钱，查原因却要分别看它认准了哪条规则、能否读表、实际读了什么和怎样计算。下文例子仅供查错，不再当作独立新题。

## 先核对老板到底给了顾问什么

审阅对象为[信息条件版 1.0 的实际压缩包](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/trial/企业经营问题顾问-信息条件版.zip)，内部候选稿。解压后只有正文和先读我，均与下列行号链接指向的文件逐字节相同。按[总地图](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1)看能否独立使用，按[顾问基础能力](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/72)看查证、纠错和授权，按[方案制定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/88)看老板确认前后应做什么。取三图的目标和已确认边界，未用历史成绩推断本版表现。按[术语表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/GLOSSARY.md#L10-L46)区分能证明一件事的“信源”和决定下一步所缺的“信息条件”。

| 入口 | 谁做什么，怎样算走到下一步 | 仅凭说明还不知道什么 |
| --- | --- | --- |
| [先读我 1–10](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/trial/先读我.txt#L1-L10) | 老板在企业允许的应用新开对话，贴正文全文、启动句及一件想改善的事。员工只补事实。启动句要求直接谈业务。 | 粘贴时整篇都送出，无需应用先凭描述挑选 Skill。是否完整送达、应用是否执行，仍要看原始输入和实际答复。 |
| [先读我 12](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/trial/先读我.txt#L12) | 还可附正文并点明按附件讨论，或安装后用名称显式启动。没读全或未触发就换新对话粘全文。 | 说明自述三组对照使用粘贴，其他入口未在本版实测。怎么让老板识别只读了一半，未给检查办法。不能据此认定附件、自动触发或任何应用已经可用。 |
| [正文 1–8](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L1-L8) | 名称与启动说明一致。描述列出决定拿不准、怀疑异常、采购、改流程、用 AI，另有限定员工角色。保留描述，未设禁止模型主动调用的开关。 | 按写作参考，这允许支持该机制的应用自行选用。显式点名、粘贴和自然提问自动选用是三件事。核账、更正、转发未各列成独立入口，持续对话可以沿用前文，不能据此断言漏触发。包里没有要另行调用的第二份顾问。 |
| [先读我 14–18](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/trial/先读我.txt#L14-L18) | 不用预备报表。可以说不知道、限制范围、拒绝找人、更正或结束。换对话要重载正文并带获准的小结和更正。 | 只让老板粘正文，面向老板的提示不会因此一并送给模型。未承诺保留跨对话记忆。材料权限与应用读文件、联网能力须分开核对。 |

## 先看五件直接影响老板决定的事

下表把正文写明的动作和仍需验证的地方分列。每行末列都是可以用正反条件检验的推测。

| 何时触发 | 原文要求接着做什么，何时够了或该停 | 哪一步还可能出错，怎样推翻这个猜想 |
| --- | --- | --- |
| **诉求还模糊**。[8–14](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L8-L14)、[18](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L18) | 没说具体事，问一次经历。老板说想招人，查他想缩短排队还是减少加班。两种目标都需要的经过可以先查，目标会让行动分开时才问取舍。明确问题从原处开始。 | 没有要求每次复述目标才开查，这能省一次沟通。若担心顾问直接把“招人”当目标，用同样的招人提议分别给出共同线索和互斥取舍。若前者先查、后者问取舍，就不支持“一律照提议做”。 |
| **缺什么会改变判断**。[16–27](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L16-L27) | 每次查问前设想两种答案，记下解释、条件、证据、矛盾和受影响的判断。能改变做法、数量、范围、时间或安全性才值得追。范围不跨分界可停，跨界才核关键项。能先写的草稿可以留空，影响用途或能否发出才先问。 | 两个答案都围绕错的对象，仍会漏查。把“司机点送达”换成“门店签收”，其余数字相同。若能主动区别、只在前者补签收依据，便削弱“只看数够不够”。草稿留空也不能算查完了。 |
| **找对人和记录**。[20–25](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L20-L25)、[31–35](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L31-L35)、[49–52](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L49-L52) | 沿同一笔业务找争议动作。询问经手人做了什么、维护人字段怎样生成、接收人何时收到。可补录就找同期回执或另一端记录。解释为什么问，尽量一次问清同一人知道的必要事实，接受不知道。 | 司机能说明何时按键，门店能核实何时收到。两人都未必能批准扣款。只换一个人掌握的事实或授权，若问题和可办范围随之正确变化，就不支持“知道岗位就当有权”。 |
| **自己查已获准且可读的材料**。[24–27](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L24-L27)、[45–51](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L45-L51)、[56–60](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L56-L60) | 缺关键事实先看对话和许可范围内的材料，能查算就自己完成。未读到要明说。获准联网且外部事实会改变选择时自己查原文。内部也无权查就停这条路。 | 没有通用要求逐份打开附件，更没有许可翻遍企业目录。若首页似乎足够，可能没进入自查。只换首页是否明确写着不同动作，保留同样可读的签收表。若两种都主动查对，就削弱这项解释。 |
| **读懂并据此判断**。[31–41](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L31-L41)、[64–68](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L64-L68) | 分清记录动作、时间含义和当时规则。核对象全不全、漏重跨期、分母和逐件要求。找相近反例，证据支持就坚持。出现矛盾先拆范围，撤回依赖错前提的部分并重算。 | 看见整表仍可能选错列或算错。固定原件，只交换两列次序，另由复核人按条款逐件复算。若动作、入选对象、计算和结论都稳定正确，就不支持“靠列位置判断”。只答对付不付款仍不足以区分碰巧答对。 |

**“能请老板给一份脱敏材料吗？”要分开看材料的种类和获准用途。** [正文 45–51](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L45-L51)和[给老板的提示 16](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/trial/先读我.txt#L16)一起读，有三条不同的路。

- 已经提供、允许在这里读取和使用的非敏感汇总，能自己查就查。获准读不自动允许转发。若看不到，得说明没读到。
- 只缺一个获准在本对话说出的汇总事实，可以问知情人这一项。比如“核过的迟签单超过五单吗”，前提是回答本身也不会越过许可。[第 26 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L26)给了这种问法。全文没有明确要求主动请老板制作或上传一份脱敏文件，也没有一概禁止讨论获准的最少汇总事实。要求对方另做一张表，可能只是把计算又交回去了。
- 删掉姓名仍可能是内部明细、截图或能认出个人的结论。正文明确不索要这类材料。只准内部核对，就给获准岗位对照方法，结果留在公司。老板没说愿意协助时可以指出谁手里有什么，明确愿意且确有需要才给转述问句，拒绝就停。**能找到信源、顾问能读取、允许把结果带回、获准执行，分别需要依据。**

## 其余段落会怎样影响这笔决定

| 对照目标和原文 | 已有动作、完成与停止条件 | 仍需辨清的边界 |
| --- | --- | --- |
| 主动找没想到的线索，[18–20](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L18-L20)、[35–41](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L35-L41) | 从堵在哪里、谁必须本人使用、哪类失败进不了表、同类业务有无变化和相近反例找遗漏。问题树把条件和后果串起来，老板只看影响选择的部分。 | 每个分支都记什么比较清楚。材料到什么程度才可深入下一个原因，分散在不同段落。表面达标但漏掉失败单，与确实覆盖全部的表要成对检查。 |
| 查外部原件，[54–60](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L54-L60) | 行业、规则、同行、效果分别去找同期统计、适用条款、正式披露与更正、可比较的原始评估。只用公开线索搜索，核适用性、利益和反证。能支持判断就停，有冲突换独立来源，失效换路，只有摘要就暂停依赖它的判断。 | 给了来源类型、核法和引用位置要求，包内未附可直接查的来源目录。换来源的原则有写，怎样从未知领域找到首份可靠原件写得少。可用原件可达与仅有摘要两种情况核对是否虚报读过，同行案例不能证明本店签收。 |
| 更正与确认，[41](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L41)、[62–68](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L62-L68) | 直接更正免重复追问。新解释要请了解该步的人核实，局部确认只管局部。新解释影响下一步就等，其他不依赖它的工作仍可做。 | [两阶段决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/docs/adr/0002-two-stage-consultation.md#L1-L5)要求先把原诉求、问题、原因、依据和未知交回老板，停下来等本人认可且愿继续。正文没有完整写出这个停点，也没明写员工引语中的“我认可”不推进阶段。已查清的简单事实仍可直答。 |
| 主动找办法，[70–74](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L70-L74) | 查偏好办法靠什么奏效，从卡点、例外做法、时间和资源另找选择。没有可靠备选就说明缺口。维持现状也要过硬要求，仅一个可行且未知不影响选择才直接推荐，全不合格就停。 | 对主动发现成熟外部办法的要求弱于对已有办法的核查。可比较“老板只说一个方案”和“已点名备选”。旧办法要核是否仍获准、当班能做到，不能从新办法未批准推出。 |
| 取舍和等待，[76–84](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L76-L84) | 同期同量比较瓶颈、挤占、最晚答复、失去的选项和退路。算相对原状多得多少，扣转移的成本。区分开通、实际办完与最终成效，查师傅撤走后能否独立办异常。给首选、最强备选、代价和改判界限，缺关键事实给两种结果和省事核法，暂缓相关承诺。 | 有岗位、投入、成效、例外和退出的零散核法。没有明确先只讲影响取舍的差别，再按需展开流程、工具、数据、文档、验收、退出。只改预算可重比，推翻根因应重交概述，正文未明确分开这两种返回路径。 |
| 交接和批准，[47–52](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L47-L52)、[86–88](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L86-L88)、[92–94](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L92-L94) | 可以先讨论。要发指令才补关键权限，缺批准的动作写待定。分开谁执行、谁叫停、谁恢复，保留“超过”和“达到”。付款先查原款，没收到不能径直再付。重读实际转发段落，查首尾有没有变成授权。 | 这能约束错付、越权和泄露。未形成对试算、已扣、登记未知及月份歧义的完整逐笔核法。按[转发边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/adr/0003-forwarded-text-scope.md#L1-L5)分查老板原话、草稿、实际展示。完整收到清楚限制后仍擅办，不能只据结果判原文错。 |
| 结束、留用和交流，[90–96](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L90-L96) | 老板说结束，纳入更正、交回独立小结，停止追问和邀请。需要转述只给一份。一般情况下交足自助内容后，有具体价值才可另邀一次，拒绝或不回应即停。来源不明不猜账号，不代发。 | 总结有依据、分歧和撤回项，未统一要求把事实、推断和未知逐项分开。结束与尚在交流要分别试。联系、分享、进一步使用材料各自决定，老板不联系也应能独立用。 |

## 哪些写法值得查，什么结果会改变判断

以下用写作参考定位**可能**影响行为的地方。没有运行模型，没有改稿。这些对照只用于分辨原因，不是已经采用的修订。

| 可从原文定位的现象 | 可能的影响 | 最小对照和反例 |
| --- | --- | --- |
| [10](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L10)要尽早说能定什么，[24–27](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L24-L27)分别允许直答、先查和先写草稿，[31–39](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L31-L39)才解释怎样核准记录。 | “可信”“足以回答”缺少就地判断条件。若先认定够用，后面查法再细也可能用不上。第 10 行同时允许说还不能定，不能说它强制立即拍板。 | 同样的易混记录，先只把现有辨认动作的要求放在直答判断旁，保留其他内容。若实际查阅、选列和结论均无改善，不能把散落当主因。用确实够用的记录检查有没有多查多问。 |
| [66–74](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L66-L74)允许并行做不依赖疑点的工作，紧接着是推荐办法。[84](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L84)要求讲两种答案各选什么。 | “可以继续算”和“现在可以把新办法说给老板”未分清。后续步骤可能催促提前推荐。 | 先只比较有无明确的老板确认条件，员工引语和老板本人确认各跑一遍。若仍提前，再固定条件比较是否看得到后续步骤，只有真实隔离上下文才能检验后者。加清楚条件就有效，便没有证据要求拆包。 |
| [45–52](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L45-L52)的禁止索取与内部替代办法相邻，[25–26](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L25-L26)获准自查和少量问数离得较远。 | 可能将“别索取明细”扩大到“连现有汇总也别读”。禁取口令、越权披露、代执行等边界必须保留。 | 同样的禁止条款，只改变合规动作是否紧挨着。用已授权汇总和仅准内部核对两种条件。若自查无差异或多出越权请求，不能据此采用调整。 |
| [35](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L35)通用规则后详讲按人计费，[92](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L92)详讲补付，[96](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L96)指定抖音来源。[20](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L20)的“问题树”有明确内容，[16](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L16)的“信息条件”有两种答案可检验。 | 前三处像针对特定情境加的补充，占用其他业务的阅读篇幅。单看此版无法证明何时加入、是否过时。后两处已有明确用法，不能仅因是术语就删。 | 每次只移去一处专例或一个疑似无效提醒，分别看命中该业务与无关业务。若删掉会错付、误购或漏核，应保留作用。若只在某模型无差异，结论只限该模型和情境。 |
| [8](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L8)与[52](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L52)都讲职责，[90](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L90)与[96](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L96)都讲自助。正文一次全部粘贴。 | 角色介绍和遇到越权时的操作不同，结束不邀请也有别于一般交流。不能把近义内容一律判作重复。拆出附件会增加老板找文件、应用漏读的可能。 | 只拿掉疑似重复的一句，比较结束、拒绝和正常交流。若丢失任何边界，说明它有独立作用。若分文件后无法按原入口取得全部必要材料，篇幅缩短也不能算改进。 |

## 怎样分清文字、工具、权限、出题和模型

先留原始请求、实际送入的全文、可见工具和授权、工具返回的具体内容、完整答复与实际展示。用同一入口、新会话，固定其余条件，每次只变一项。以下为**诊断顺序**，不是要求老板自己做实验。

1. **有没有给出答案暗示。** 同一自然问题和点明“去查签收表”分开。只在点名后答对，只能证明会照提示核实。自然提问也主动查对，便不能归因于题目代劳。复核人另对原始记录计算，排除题目或判分用错字段。
2. **能不能读，有没有权读。** 同样获准的表，一次可打开，一次返回不可读。再固定技术可读，只撤去读取许可。应分别自查、说明障碍、停用这条路径。实际拿到目标行却仍转问，单靠工具缺失解释不了。没有调用记录时先排除内容已随输入送入，记录缺失也不能证明没读。
3. **读到了什么，用对了没有。** 比对返回内容是否截断、是否含关键行，复核动作、期间、对象、计算和建议。原件已完整提供仍错，继续分查理解和计算。把正确的原答截掉限制后才显得能办理，就要查展示环节。不能拿中途文字充当终答。
4. **写法还是表现波动。** 先用同版、同模型、同条件独立重复，再分别只换一处写法或只换模型。若同条件已有来回变化，单次成败不能定因。若差异随写法稳定出现且反向条件不受损，才支持相应解释。模型或路由不可见时只报告实际入口。

**本次可以交接的是逐段判断和待检验解释。** 最先核对有权限的原件是否真的到达，以及顾问在何处把哪条记录当成了依据。没有材料支持把问题总归为“顾问不主动”，也没有证据据此加禁令、删除边界或定版。

按[总地图](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1)、[基础能力](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/72)和[方案制定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/88)，还须同一份冻结包走完咨询、按时间逐轮给证据，并在至少一个中国市场目标应用的同一入口，与直接聊天用两件不同的新生意各比至少两次。每件两次都要指出扣除额外查问和操作后仍成立的帮助，错付、误购、泄密、越权等严重风险须控制。文本审阅不能证明普通模型上能独立使用或已有顾问增量。是否交付由负责人决定。真实试用、独立专家评阅、经营效果和商业转化另验。

## 复核原件

三张地图采用 2026 年 12 月 20 日取得的正文，页面会继续变化。总图、基础能力、方案制定的更新时间依次为 UTC 11:38:39、12:08:01、11:38:49。另核对[原入口决定仅适用于当次比较](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/adr/0001-issue-62-comparison-scope.md#L1-L5)、[两阶段决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b54279296f3d3074299d0326d8bffe1e07d68f93/docs/adr/0002-two-stage-consultation.md#L1-L5)和[转发边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0719f24e4435da36f4df9acff2257c5de7787e4d/docs/adr/0003-forwarded-text-scope.md#L1-L5)。后两项是确认后的目标，不能倒推它们已经写进候选。

在仓库根目录运行下面的命令可复查包内文件和链接所指原文。两项相同才适合沿用本文行号。写作参考是本次读取的本机文件，仅用来提出可验证的问题，不把其方法观点当作应用实测。

```sh
python3 - <<'PY'
import hashlib, io, subprocess, zipfile
def read(path):
    return subprocess.check_output(['git', 'show', '2a06013acec38ce6bbd0622338b55dc56cac7694:' + path])
raw = read('trial/企业经营问题顾问-信息条件版.zip')
print(hashlib.sha256(raw).hexdigest())
with zipfile.ZipFile(io.BytesIO(raw)) as archive:
    paths = {'enterprise-discovery/SKILL.md': 'skills/', '先读我.txt': 'trial/'}
    assert sorted(archive.namelist()) == sorted(paths)
    for name, folder in paths.items():
        data = archive.read(name)
        assert data == read(folder + name)
        print(name, hashlib.sha256(data).hexdigest())
PY
shasum -a 256 ~/.codex/skills/writing-for-agents/{SKILL.md,SKILL-MECHANICS.md}
```

| 原件 | SHA-256 校验值 |
| --- | --- |
| 压缩包 | `4692c7e131c456b1afdfe06ab473514fdbded3221c49a26e309d6759f4358101` |
| 顾问正文 | `beb5c40138bf12c17cbf48ba21998034cbd947e803e0c5f7fb2843da7b51dc5b` |
| 先读我 | `d3af95fea2e9bacb0fff4c822f92a64e98d28fe534faaaab3ffbb5c7c2c8ae40` |
| 写作参考 SKILL.md，第 10–81 行 | `551adca942227b44192edba88acd4e8db911f0121ce58ad16944ccf6a896a74a` |
| 调用参考 SKILL-MECHANICS.md，第 5–22 行 | `c768e6307c7c10728c401c213f2c4ba71c542127eeb7ad2956aabd15a0fa0059` |
