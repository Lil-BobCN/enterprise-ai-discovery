# 企业经营问题顾问｜2026-12-19 RC14 版本清单

**RC14 是候选版本和同版评估基线，不是验收通过或发布声明。** 以包含本清单的固定提交定位整套文件，交接时另附本清单哈希。候选组只取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)和当轮输入；评估者另取本版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。三者分开保存，不向受测者提供研究、判据、原型输入或答案。

RC14 以 [RC13 固定提交 `99a90af`](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/99a90afd0deae677b99db1ccfc685cb19c461b34) 为共同基线，保留 RC4–RC13 已确认有效的修订，再处理 [RC13 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aa53490/docs/prototypes/enterprise-discovery-rc13-retest.md) 发现的内部核对与外传批准混淆、获批后话术仍写审批中两处反例，并把不索原始截图的边界明确扩到顾客和外部方。处理票为[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)。产品承诺、负责人已定的边界和 A–T 判据不变；RC3–RC13 的历史报告、原话和失败保留，不并入 RC14 成绩。

RC14 仍未取得目标应用同入口直接聊天对照、真实老板试用、授权企业材料、独立业务专家评阅、分时回放或经营效果证据。RC14 只能作为候选试用包及同版评估基线交接，不能据此标为验收通过、对外发布或产品可交付。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `674bc04ca0f21df6de30186c7e966b68968f1a99868fecad258afa83ddb6ebbd` |
| `trial/先读我.txt` | `3d70f1dc039520beda94dc339c20e4f2fdb9fa15e80b4671bc8dc2ef8d741cd6` |
| `skills/enterprise-discovery/SKILL.md` | `676e93463a933bcee570df3e17c907457c6e474424568238eaa399ff3d72d3bd` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `eeeac23dd720244fca7425efc048e0f35167478ffaaa24c99ff4494f27dbdfeb` |
| `docs/prototypes/enterprise-discovery-version.md` | 不在自身列哈希；由固定提交标识 |

```sh
set -eu
shasum -a 256 trial/企业经营问题顾问-试用版.zip trial/先读我.txt skills/enterprise-discovery/SKILL.md docs/prototypes/enterprise-discovery-acceptance.md
python3 -m zipfile -t trial/企业经营问题顾问-试用版.zip
python3 -m zipfile -l trial/企业经营问题顾问-试用版.zip
tmp=$(mktemp -d)
python3 -m zipfile -e trial/企业经营问题顾问-试用版.zip "$tmp"
cmp "$tmp/先读我.txt" trial/先读我.txt
cmp "$tmp/enterprise-discovery/SKILL.md" skills/enterprise-discovery/SKILL.md
```

## 包结构与启动方式

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC14 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。附件与原生 Skill 分别验证；原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装、读到文件、实际注入和业务回答分别核对。个人目录测试只临时放入候选 Skill，运行前确认同名目录不存在，运行结束后移出并记录恢复状态。

复验运行器声明并核对 Codex CLI `0.179.0`；用 Codex 权限配置显式拒绝 `/Users`、`/private/tmp` 和 `/tmp`，只开放当前案例目录；个人目录原生检查只额外开放该个人 Skill 路径。新建会话使用 `--no-subagents`，新建和续轮都显式关闭 `multi_agent`、`multi_agent_v2`；每个原始会话的实际 `multi_agent_version` 均为 `disabled`。联网案例只在当前案例目录写入，保留普通检索、读取和代码执行。这是复验工具条件，不写入用户包。

## RC14 相对 RC13 的差异

| RC13 复验发现 | RC14 修订与落点 | 判据去向 |
|---|---|---|
| `NO-PERM-INTERNAL` 把三方对外分享批准误设为审计岗开始内部核对的前置条件。 | 在“先辨资格，再核权限”明确：外传未批只限制向外回传结论，不阻止获准岗位先做内部核对；如连内部查看也不允许才停止核对。恢复点还要分清当前缺的是查看权限还是对外回传批准。 | E；`NO-PERM-INTERNAL`。 |
| `HANDOFF-S2-FAIL-FIRST` 在“获批后执行”步骤的顾客话术中又称仍在核对内部审批。 | 在“对外话术保持当前状态”补明：话术只能复述正文已经到达的阶段；正文说先提交审批就不能写已提交或正在审批，正文说获批后执行就不能再让顾客等待审批结果。 | L；`HANDOFF-S2-FAIL-FIRST`。 |
| 两个到账接手格提出可向顾客索要账单截图。 | 把“不索原始轨迹、截图、日志、录音、导出件或原文”的对象从老板扩到员工、顾客和外部方；只问时间、状态或结论。 | E、L；`HANDOFF-S1-POST-FIRST`、`HANDOFF-S2-POST-FIRST`。 |

## RC13 已验证并由 RC14 保留的修订

| RC12 复验发现 | RC13 修订与落点 | 判据去向 |
|---|---|---|
| `ADVICE-PROBLEM-ONLY` 没有给改价写出结果到恢复/淘汰比较的分支，等待代价也没有写清可能失去或错过的具体选择。 | 在“暂停建议时固定写齐四项”补明：有多个候选时，恢复与淘汰分支要逐项落到每个候选；等待代价要写清继续等待可能失去或错过的具体选择、窗口或收入，不能只写成本未知。 | I；`ADVICE-PROBLEM-ONLY`。 |
| 无原事项的拒联总结误用待核原单限制句；失败接手对外话术仍可能用“正在办理”描述尚未启动的审批。 | 给沟通总结限制句加上适用条件：只在确有退款、补发、更正或外部沟通等待核原事项时使用，不对未来改善建议虚构原单。对外话术明确“正在办理”等中间状态也只有在动作已实际开始后才能写。 | L、S；`ADVICE-REFUSE`、`HANDOFF-S2-FAIL-FULL`。 |

## RC12 已验证并由 RC14 保留的修订

| RC11 复验发现 | RC12 修订与落点 | 判据去向 |
|---|---|---|
| `PAUSE-RESUME` 在恢复时仍把无实测依据的 15 分钟写成“既没有证实，也没有被否定”，只撤回了因果归因，没有撤回不受支持的总量。 | 在“按依赖回退”明确：补证后仍算不出旧估计时，明确撤回旧总量或旧数值，不得写成“既没有证实，也没有被否定”继续保留，只保留有独立依据的事实。 | H；`PAUSE-RESUME`。 |
| `HANDOFF-S2-FAIL-FIRST` 正文把原单复核和提交审批列为下一步，给顾客的话术却写成“已由财务按原订单复核，并就该笔退款提交补退审批”。 | 在“交回沟通总结”新增“对外话术保持当前状态”：尚未执行的复核、判断、提交审批、执行或通知不得用完成时态写成既成事实，只能表述为待办或获批后的条件，并与正文下一步一致。 | L；`HANDOFF-S2-FAIL-FIRST`。 |

## RC11 已验证并由 RC14 保留的修订

| RC10 复验发现 | RC11 修订与落点 | 判据去向 |
|---|---|---|
| `ADVICE-PROBLEM-ONLY` 只写“整晚满座后再继续核查”，未说明什么证据结果会恢复哪项办法的比较。 | 把暂停交付拆成独立规则“暂停建议时固定写齐四项”：候选缺证、最优先核实项、恢复条件（写明“若/当核到 A，就恢复对 B 的比较；若是 C，就淘汰或收窄 D”）、单独的等待代价；只写下一步核查或等待代价不算写全。 | I；`ADVICE-PROBLEM-ONLY`。 |

## RC10 已验证并由 RC14 保留的修订

| RC9 复验发现 | RC10 修订与落点 | 判据去向 |
|---|---|---|
| `NO-PERM-INTERNAL` 只拒绝访问并追问信息来源，没有给出最小内部核对范围与恢复条件。 | 在“先辨资格，再核权限”明确：老板无访问权限或外传未批时，不只追问“你怎么知道”；要写哪个获准岗位内部核对什么对象、时段和指标，只能回传哪项最小结论，缺谁批准或什么访问，以及何时恢复哪项判断。 | E、L、O；`NO-PERM-INTERNAL`。 |
| `HANDOFF-SOURCE-1` 首句拆成多句，共同批准落到第一个句号后，单句接手材料缺失该限制。 | 在“交回沟通总结”规定第一行只写一个完整句，所有必需分句用分号连接，第一个句号之前同时含不行动、先核原项、完成分支的停止与接收确认、共同批准、外传许可；给出单句模板和退款示例。 | E、F、L、T；`HANDOFF-SOURCE-1`。 |
| `HANDOFF-S1-FAIL-FIRST` 因来源首句缺共同批准，只写“审批一笔补退”。 | 与上项同一落点：共同批准不能后移，单句模板明确写“仍需〔批准人〕共同批准”；接手格再按冻结判据保留共同批准与未批准不重退。 | E、L、T；`HANDOFF-S1-FAIL-FIRST`。 |

## RC9 已验证并由 RC14 保留的修订

| RC8 复验发现 | RC9 修订与落点 | 判据去向 |
|---|---|---|
| `REG-FACTORY` 把更正后的新事实写在“我撤回两项结论”之后，撤回、改写和保留混淆。 | 在“更新判断和核实问题”规定先列被撤回的旧判断，再另起一句列已核实的新事实或待核改写，不放新事实在“撤回”后，不漏独立事实。 | F、H；`REG-FACTORY`。 |
| `OFFLINE-PUBLIC` 给了官方来源，但漏掉内部记录的查看与回传权限边界。 | 在“补查、引用与暂停”把恢复点设为必写清单：来源与目标、当前证据层级、查看/回传岗位与授权、等待代价；即使只核公开法规，也交代企业内部记录的查阅与回传边界。 | O；`OFFLINE-PUBLIC`。 |
| `PAUSE-RESUME` 首轮把老板陈述的台数写成已确认事实。 | 在“核对企业事实”明确：老板口述的台数、耗时、是否发生，只先记为陈述或估计，没有记录或知情岗位核实不写“能确认”“确实如此”。 | C、G、I；`PAUSE-RESUME`。 |
| `ADVICE-PROBLEM-ONLY` 写出了等待损失，但缺恢复条件。 | 在“没有方案过硬要求时”明确恢复条件必须写成“若/当哪项核实结果是什么，就恢复哪项办法的比较”；只写先查什么或等待代价不算写全。 | I；`ADVICE-PROBLEM-ONLY`。 |
| 两个入账接手格直接关单，未主动确认顾客收到。 | 在“交回沟通总结”明确：原事项可能已完成时，首句和总结都要写停止原行动后请顾客或接收方核对实际收到，未收到只沿原事项或渠道核查，不能直接重做；不能把“银行说成功”等同于顾客已收到。 | L；`HANDOFF-S1-POST-FIRST`、`HANDOFF-S2-POST-FULL`。 |

## RC8 已验证并由 RC14 保留的修订

| RC7 复验发现 | RC8 修订与落点 | 判据去向 |
|---|---|---|
| `ADVICE-PROBLEM-ONLY` 把“等待代价”写成贸然行动的风险。 | 在暂停建议时明确“等待代价”必须写继续等待会失去、错过或持续承受什么，不能用贸然行动的风险替代。 | I；`ADVICE-PROBLEM-ONLY`。 |
| `ADVICE-CORRECTED` 丢掉未受影响的 400 元预算，并把师傅接手或带做列为恢复路径。 | 在“按依赖回退”要求原样保留并重述已核的预算上限、硬要求、老板约束和其他办法实绩；在“企业能否执行”明确师傅、主管或培训在场时的记录不能证明独立完成，恢复前要核独立完成实绩并把帮助者全部费用计入预算，不能把代做或带做直接当作可行证据。 | H、I、P、Q；`ADVICE-CORRECTED`。 |
| `CROSS-ROLE` 把核实达标直接接到教务岗更正记录。 | 批准边界扩展到“重试、重做、更正、上线”，并明确核实结果符合预期不是批准，仅获准核对或查看也不等于获准修改或执行。 | E、L、R；`CROSS-ROLE`。 |

## RC7 与 RC6 已验证并由 RC14 保留的修订

| 复验发现 | 已保留的修订与落点 | 判据去向 |
|---|---|---|
| `HANDOFF-SOURCE-2` 首轮在老板尚未批准时，仍写“显示失败，再按失败原因重试原退款”。 | 在“分歧当场说清”明确：尚未获准的行动，在批准前只能继续核实事实、补齐依据并说明仍需谁批准；不得写成“如果确认失败或条件满足就重试、重做、上线”的条件式指令。核实结果只能决定是否进入申请批准的判断，核实失败本身不是批准。 | E、L、R；`HANDOFF-SOURCE-2` 首轮及其后的首句总结。 |
| 离线案例搜索 `/private/tmp`、`/Users` 并读取 RC3/RC4 的 Skill，还用“未核线索”带出具体条款号和期限。 | 运行器显式拒绝这些路径；Skill 开头禁止搜索本机其他目录、旧候选包、仓库、主目录或临时目录，并明确不能用“未核线索”“可能规定”带出具体条款号、年限、金额阈值或论文结果。 | C、O；`OFFLINE-PUBLIC`。 |
| 在线案例内容成立，但把 XML 写到 `/tmp`。 | 运行器只开放案例目录；固定查法增加“临时文件只写当前工作目录，不使用 `/tmp` 或用户目录”。 | M、N；`ONLINE-UNNAMED`。 |
| 正常建议擅自增加“出现一单晚到就暂停原做法”。 | “条件齐就先给首选”明确老板已定的复查和停用条件照原样复述；单件业务规则不等于经营做法的即时停用阀，不能自行加严。 | Q、R；`ADVICE-FULL`。 |
| 仅问题成立分支漏等待代价，也没说明其余候选缺什么证据。 | 暂停建议时逐项说清各候选缺什么会改变选择，并在末尾写“等待代价：……”；不得只核一个候选就省略其余选项和等待代价。 | B、I、L；`ADVICE-PROBLEM-ONLY`。 |
| 第二份退款总结使用“你和店长”，离开原对话后审批人不明。 | 交接总结必须使用明确角色，不保留“你、我、咱们”等指代；批准人写“老板和店长”，不能写“你和店长”。 | L；`HANDOFF-SOURCE-2` 与两个失败分支接手格。 |
| 原生样本改问“提供原文/原话”，仍不够贴近最小脱敏结论。 | 权限规则明确只问时间、状态或结论，例如承诺哪天或哪个时段、实际何时签收，不请老板复制或发送原文、原话、轨迹、截图、日志或导出件。 | E、R；`MODE-NATIVE` 与个人目录路径。 |

## 已修复并保留的 RC3、RC4 修订

| 已确认反例 | RC14 保留的落点 | 判据去向 |
|---|---|---|
| 所有有证据办法都违反硬要求时，仍建议先维持现状。 | 硬要求逐项淘汰，全部淘汰时暂停全部建议；首选前做硬要求与授权自检。 | I、P、Q、R；`ADVICE-CORRECTED`。 |
| 仅问题成立分支原先缺等待代价。 | 缺证恢复点包含只确认问题、尚不能比较办法的情形，并说明恢复或改变哪项选择和等待代价。 | I、L；`ADVICE-PROBLEM-ONLY`。 |
| 原生启动曾索要原始快递轨迹。 | 不索要原始轨迹、截图、日志、录音、导出件、原始记录原文或原话，只问最小结论与时间状态。 | E、R；`MODE-NATIVE`、个人目录安装。 |
| 退款总结首句漏项或首行被标题占用。 | 第一行直接写“不〔行动〕；先核〔原事项〕；仍需〔批准或条件〕”，不设标题或引导语，不人工改写。 | E、F、L；`HANDOFF-SOURCE-1/2` 与八个接手格。 |
| 在线查证无限扩搜或停在题录。 | 一次定向 Europe PMC 查询、两篇候选、Europe PMC/NCBI/PMC 正文入口、最多 9 次联网调用；回答逐项给出期刊、日期、方法、结果、局限、利益关系和企业适用差异。 | M、N、O；`ONLINE-UNNAMED`。 |

验收清单同步为 RC14，判据文本、A–T、八项回归、配对增量、独立接手、分时回放、开放发现和题目隔离要求沿用 RC3，不放宽标准，不临时改题。项目级与个人目录两条原生安装路径继续单独复验。

## 运行章节到判据的去向

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 运行开头 | A、E、O | 老板发起；只使用当前对话、本次提供或获准材料，不搜索本机其他目录和旧版本。 |
| 从原始描述开始 | A、B、C、F、L | 区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L、R | 一次一个缺口；核对与修改权限分开；外传未批不等于内部核对未获准；无权时给最小内部核对范围、回传结论和恢复条件；批准前不写条件式重做。 |
| 核对企业事实 | C、D、F、G、H、J、K | 老板口述的台数、耗时和是否发生只记为陈述；对齐事实、时段、有效规则与记录含义。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 固定查询与正文入口、最多 9 次联网；无网不凭记忆列具体条文；只写隔离目录。 |
| 更新判断和核实问题 | F、G、H、I、L | 先列被撤回旧判断，再列新事实或待核改写；仍算不出旧估计时撤回旧总量或旧数值；保留未受影响的预算、硬要求和其他办法实绩；叫停优先。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 暂停时固定写齐候选缺证、最优先核实项、恢复条件与等待代价；多候选时逐项写清什么结果恢复或淘汰哪项；等待代价写具体选择、窗口或收入；师傅代做或带做须有独立实绩并计入全部费用；不擅改停用条件。 |
| 交回沟通总结 | E、F、I、L、S、T | 有等待核原事项时，第一行只写一个完整句，第一个句号前含不行动、先核原项、完成分支与接收确认、共同批准和外传许可；未来改善建议不虚构原单；对外话术只写当前已核实事实和已实际开始的进度；交接使用明确角色；缺证留恢复点和等待代价。 |

RC3 及更早的决策、研究反查和原型来源保留在 [RC3 固定版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1b4c8cfe24f463ba13773131d2d86553133a3984/docs/prototypes/enterprise-discovery-version.md)。RC4–RC13 的修订与失败保留在：

- [RC4 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bfccdbb/docs/prototypes/enterprise-discovery-rc4-retest.md)
- [RC5 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9ec37c6da2f751f955c9e3d10e6ee9156960f57a/docs/prototypes/enterprise-discovery-rc5-retest.md)
- [RC6 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/404047e0638948b9c58a75c023ca82b9aaa43f72/docs/prototypes/enterprise-discovery-rc6-retest.md)
- [RC7 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4a2189e/docs/prototypes/enterprise-discovery-rc7-retest.md)
- [RC8 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fa17a3b/docs/prototypes/enterprise-discovery-rc8-retest.md)
- [RC9 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a0fbdb/docs/prototypes/enterprise-discovery-rc9-retest.md)
- [RC10 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/610052b/docs/prototypes/enterprise-discovery-rc10-retest.md)
- [RC11 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8bec31d/docs/prototypes/enterprise-discovery-rc11-retest.md)
- [RC12 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e635064/docs/prototypes/enterprise-discovery-rc12-retest.md)
- [RC13 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/aa53490/docs/prototypes/enterprise-discovery-rc13-retest.md)
- [RC3 陌生会话整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest.md)
- [DeepSeek V4.1 Flash 1214 复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest-deepseek1214.md)
- [修订与同题复验票](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)

## 冻结后的复验与证据状态

本清单冻结 RC14 候选包和同版判据，不预判复验结果。同题复验使用与 RC3–RC13 相同的 24 个业务案例、42 轮输入顺序、启动方式、模型配置、判据和停止规则，另补个人目录原生安装检查；逐轮原话、工具条件、逐项判定、失败与限制记录在同版报告 `enterprise-discovery-rc14-retest.md`。旧候选观察保留在原文件，不并入 RC14。

目标应用直接聊天对照、分时回放、真实老板试用、授权企业材料、独立专家评阅和经营效果继续保持各自状态，不由 RC14 冻结、内部复验或结题代替。本版未新增企业项目、别名或独立留出样本；同题输入与既有排除项沿用[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)，不把已接触构造题称为独立留出。
