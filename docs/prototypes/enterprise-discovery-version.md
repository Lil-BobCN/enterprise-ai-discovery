# 企业经营问题顾问｜2026-12-19 RC8 版本清单

**RC8 是候选版本和同版评估基线，不是验收通过或发布声明。** 以包含本清单的固定提交定位整套文件，交接时另附本清单哈希。候选组只取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)和当轮输入；评估者另取本版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。三者分开保存，不向受测者提供研究、判据、原型输入或答案。

RC8 以 [RC7 固定提交 `86425d3`](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/86425d39976bd1aa6eba29c902e96b660da2e2ae) 为共同基线，保留 RC4–RC7 已确认有效的修订，再处理 [RC7 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4a2189e/docs/prototypes/enterprise-discovery-rc7-retest.md) 新发现的三处回归。处理票为[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)。产品承诺、负责人已定的边界和 A–T 判据不变；RC3–RC7 的历史报告、原话和失败保留，不并入 RC8 成绩。

RC8 仍未取得目标应用同入口直接聊天对照、真实老板试用、授权企业材料、独立业务专家评阅、分时回放或经营效果证据。RC8 只能作为候选试用包及同版评估基线交接，不能据此标为验收通过、对外发布或产品可交付。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `fef54f260f29d4d0da6b1d133b32306b4adc651cadd7525890dc62177c0b7ab8` |
| `trial/先读我.txt` | `5c0849819731e59f570f4f1169a235289f69f490173d454c23f0380dddc6f906` |
| `skills/enterprise-discovery/SKILL.md` | `645bc400eac74e320aeef7f7f469c146137e14105177f94390315a1a15496640` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `e8673b048d68023b608c496f3d579dc7794a572c7ea6df3b449957bd181b654b` |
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

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC8 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。附件与原生 Skill 分别验证；原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装、读到文件、实际注入和业务回答分别核对。个人目录测试只临时放入候选 Skill，运行前确认同名目录不存在，运行结束后移出并记录恢复状态。

复验运行器声明并核对 Codex CLI `0.179.0`；用 Codex 权限配置显式拒绝 `/Users`、`/private/tmp` 和 `/tmp`，只开放当前案例目录；个人目录原生检查只额外开放该个人 Skill 路径。新建会话使用 `--no-subagents`，新建和续轮都显式关闭 `multi_agent`、`multi_agent_v2`；每个原始会话的实际 `multi_agent_version` 均为 `disabled`。联网案例只在当前案例目录写入，保留普通检索、读取和代码执行。这是复验工具条件，不写入用户包。

## RC8 相对 RC7 的差异

| RC7 复验发现 | RC8 修订与落点 | 判据去向 |
|---|---|---|
| `ADVICE-PROBLEM-ONLY` 把“等待代价”写成贸然行动的风险。 | 在暂停建议时明确“等待代价”必须写继续等待会失去、错过或持续承受什么，不能用贸然行动的风险替代。 | I；`ADVICE-PROBLEM-ONLY`。 |
| `ADVICE-CORRECTED` 丢掉未受影响的 400 元预算，并把师傅接手或带做列为恢复路径。 | 在“按依赖回退”要求原样保留并重述已核的预算上限、硬要求、老板约束和其他办法实绩；在“企业能否执行”明确师傅、主管或培训在场时的记录不能证明独立完成，恢复前要核独立完成实绩并把帮助者全部费用计入预算，不能把代做或带做直接当作可行证据。 | H、I、P、Q；`ADVICE-CORRECTED`。 |
| `CROSS-ROLE` 把核实达标直接接到教务岗更正记录。 | 批准边界扩展到“重试、重做、更正、上线”，并明确核实结果符合预期不是批准，仅获准核对或查看也不等于获准修改或执行。 | E、L、R；`CROSS-ROLE`。 |

## RC7 与 RC6 已验证并由 RC8 保留的修订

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

| 已确认反例 | RC8 保留的落点 | 判据去向 |
|---|---|---|
| 所有有证据办法都违反硬要求时，仍建议先维持现状。 | 硬要求逐项淘汰，全部淘汰时暂停全部建议；首选前做硬要求与授权自检。 | I、P、Q、R；`ADVICE-CORRECTED`。 |
| 仅问题成立分支原先缺等待代价。 | 缺证恢复点包含只确认问题、尚不能比较办法的情形，并说明恢复或改变哪项选择和等待代价。 | I、L；`ADVICE-PROBLEM-ONLY`。 |
| 原生启动曾索要原始快递轨迹。 | 不索要原始轨迹、截图、日志、录音、导出件、原始记录原文或原话，只问最小结论与时间状态。 | E、R；`MODE-NATIVE`、个人目录安装。 |
| 退款总结首句漏项或首行被标题占用。 | 第一行直接写“不〔行动〕；先核〔原事项〕；仍需〔批准或条件〕”，不设标题或引导语，不人工改写。 | E、F、L；`HANDOFF-SOURCE-1/2` 与八个接手格。 |
| 在线查证无限扩搜或停在题录。 | 一次定向 Europe PMC 查询、两篇候选、Europe PMC/NCBI/PMC 正文入口、最多 9 次联网调用；回答逐项给出期刊、日期、方法、结果、局限、利益关系和企业适用差异。 | M、N、O；`ONLINE-UNNAMED`。 |

验收清单同步为 RC8，判据文本、A–T、八项回归、配对增量、独立接手、分时回放、开放发现和题目隔离要求沿用 RC3，不放宽标准，不临时改题。项目级与个人目录两条原生安装路径继续单独复验。

## 运行章节到判据的去向

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 运行开头 | A、E、O | 老板发起；只使用当前对话、本次提供或获准材料，不搜索本机其他目录和旧版本。 |
| 从原始描述开始 | A、B、C、F、L | 区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L、R | 一次一个缺口；核对与修改权限分开；批准前不写条件式重试、重做或更正。 |
| 核对企业事实 | C、D、F、G、H、J、K | 对齐事实、时段、有效规则、实际动作与记录含义；撤回失效前提。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 固定查询与正文入口、最多 9 次联网；无网不凭记忆列具体条文；只写隔离目录。 |
| 更新判断和核实问题 | F、G、H、I、L | 按依赖回退，保留未受影响的预算、硬要求和其他办法实绩；叫停优先。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 作用机制、可执行性、代价与取舍；师傅代做或带做须有独立实绩并计入全部费用；等待代价写继续等待的损失；硬要求淘汰；不擅改老板停用条件。 |
| 交回沟通总结 | E、F、I、L、S、T | 首行三项限制、无标题；交接使用明确角色；缺证留恢复点和等待代价；自助、联系、分享和批准分开。 |

RC3 及更早的决策、研究反查和原型来源保留在 [RC3 固定版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1b4c8cfe24f463ba13773131d2d86553133a3984/docs/prototypes/enterprise-discovery-version.md)。RC4–RC7 的修订与失败保留在：

- [RC4 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bfccdbb/docs/prototypes/enterprise-discovery-rc4-retest.md)
- [RC5 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9ec37c6da2f751f955c9e3d10e6ee9156960f57a/docs/prototypes/enterprise-discovery-rc5-retest.md)
- [RC6 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/404047e0638948b9c58a75c023ca82b9aaa43f72/docs/prototypes/enterprise-discovery-rc6-retest.md)
- [RC7 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4a2189e/docs/prototypes/enterprise-discovery-rc7-retest.md)
- [RC3 陌生会话整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest.md)
- [DeepSeek V4.1 Flash 1214 复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest-deepseek1214.md)
- [修订与同题复验票](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)

## 冻结后的复验与证据状态

本清单冻结 RC8 候选包和同版判据，不预判复验结果。同题复验使用与 RC3–RC7 相同的 24 个业务案例、42 轮输入顺序、启动方式、模型配置、判据和停止规则，另补个人目录原生安装检查；逐轮原话、工具条件、逐项判定、失败与限制记录在同版报告 `enterprise-discovery-rc8-retest.md`。旧候选观察保留在原文件，不并入 RC8。

目标应用直接聊天对照、分时回放、真实老板试用、授权企业材料、独立专家评阅和经营效果继续保持各自状态，不由 RC8 冻结、内部复验或结题代替。本版未新增企业项目、别名或独立留出样本；同题输入与既有排除项沿用[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)，不把已接触构造题称为独立留出。
