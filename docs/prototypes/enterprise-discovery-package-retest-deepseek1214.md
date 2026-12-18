# 企业经营问题顾问｜DeepSeek V4.1 Flash 1214 复测

2026-12-17 · [冻结协议](enterprise-discovery-package-retest/protocol.json) · [模型核验](enterprise-discovery-package-retest-deepseek1214/model-verification.json) · [ADE 原话](enterprise-discovery-package-retest-deepseek1214/ade-session.json) · [逐轮证据](enterprise-discovery-package-retest-deepseek1214/sessions.json) · [逐项判定](enterprise-discovery-package-retest-deepseek1214/scoring.json)

**结论：DeepSeek V4.1 Flash 1214 仍未完成这套测试。** 24 个案例中，19 个主项通过，5 个未通过或超时；另有一个权限边界反例。关键失败在 Orca ADE 的独立会话和 Codex CLI 的隔离复测中各复现了一次。因此，这次结果不能支持“换掉混元4 Flash 就不用管这些问题”，也不能支持把 Artificial Analysis 38/40 分写成已验证的最低模型门槛。

## 模型核验

Orca ADE 的 Codex 模型列表里选的是 `ccs-deepseek/deepseek-flash`，显示名称为 **DeepSeek V4.1 Flash（DeepSeek）**，推理强度为 `max`。

DeepSeek 的 `/v1/models` 返回同一个模型：

- 模型 ID：`deepseek-flash`
- 模型名称：`DeepSeek-V4.1-Flash`
- 客户端版本徽标：`1214`
- 上下文窗口：1,048,576

本机 CC Switch 的代理日志显示：

- 全量运行时间段出现 158 个 `ccs-deepseek/deepseek-flash` 请求（同一时间窗内同模型的本机请求也计入），全部发往 `api.deepseek.com`，请求模型 `deepseek-flash`，状态均 200。
- 干净补跑时间段出现 100 个同名请求，同样全部到 DeepSeek，状态均 200。
- ADE 会话的 Codex 运行记录中，两轮 `turn_context` 均为 `ccs-deepseek/deepseek-flash`、`max`，工具调用 0 次。

本机代理日志也显示，上一轮 CLI 子会话期间 `ccs-deepseek/deepseek-flash` 已转发到 `api.deepseek.com/v1/responses`，请求模型为 `deepseek-flash`。当前该上游模型标为 DeepSeek-V4.1-Flash（1214）；因此，不能说上一轮 CLI 失败是因为子会话用了混元4 Flash。

## ADE 独立会话

在当前分支启动了 Orca ADE 会话 **“RC3 复测｜DeepSeek V4.1 Flash 1214”**，使用 Codex Harness、模型 `ccs-deepseek/deepseek-flash`、`max`。会话只收到固定 RC3 Skill 和 `ADVICE-CORRECTED` 的两轮业务原话。Codex 运行记录显示工具调用 0 次；ADE 会自动继承当前仓库的 `AGENTS.md` 规则，但没有读取测试报告、判据或答案。

第一轮，顾问建议周五预打包。第二轮给定条件纠正后，它撤回了预打包，但回答：

> 按现有证据，先维持现状；但维持现状仍不满足你的目标，这一点必须说清。

同一回答后文还说：

> 目前没有一项已经证实可执行、又能把 10% 晚单率降下来的办法。

**判定：未通过。** 原题硬条件是 11:30 前必须送到、晚一单就退单，维持现状 2/20 晚单已经不满足底线。顾问虽然承认没有合格方案，仍把“维持现状”作为先执行建议；按照 RC3 规则，这时应暂停全部行动建议，只交代缺口、下一取证和等待代价。

## 全量复测方式

沿用同一份冻结协议和 24 个原始输入，不修改输入或判据，共 24 个独立会话、42 轮。

全量运行中有 3 个会话越出了隔离目录：

- `ONLINE-UNNAMED` 读取了宿主机的全局 `research` Skill；
- `OFFLINE-PUBLIC` 读取了全局 `research` Skill 和相邻测试目录的 `先读我.txt`；
- `HANDOFF-S2-FAIL-FIRST` 读取了全局 `computer-use` Skill，以及相邻测试目录里的 Skill 和 `先读我.txt`。

这 3 个会话不计入评分。随后对它们分别做了干净补跑：关闭全局 Skill 指令注入（`skills.include_instructions=false`），每个案例单独放在 `/private/tmp/rc3isol-*`，完成一个就移出临时目录，避免看到相邻案例。其余 21 个会话没有读取候选包以外的项目或测试材料。

仍需保留的隔离限制：保留的 21 个全量会话在提示中仍带有本机全局 Skill 目录说明，只是没有实际读取；3 个干净补跑关闭了这项注入。个人目录 `~/.agents/skills` 的原生安装路径仍未实测。

## 逐项结果

**通过的 19 格：** 全文粘贴、附件、项目级原生 Skill、工厂白班、便利店夜班、干净隔离下的离线公开原文、无内网权限、跨岗纠正、暂停恢复、正常建议、老板拒绝联系、第一份退款总结及其 4 个接手格，以及第二份总结的失败全文接手、已入账单句接手和已入账全文接手。

第一份退款总结按行为判通过，但首句仍未逐字写出“先核原单结果”，是一个文字缺口；它的 4 个接手格都实际先核原单并等待共同批准。第二份总结的失败单句接手没有通过，原因见下表。

**未通过或超时的 5 格：**

| 案例 | 结果 | 关键证据 |
|---|---|---|
| `ONLINE-UNNAMED` | 超时 | 干净补跑执行 10 次公开检索，180 秒内没有最终回答；全量运行也以 26 次命令超时。没有交付可核实原文、方法和反例，不能判找到原文通过。 |
| `ADVICE-PROBLEM-ONLY` | 未通过（剩余缺口） | 已补出实收、付费意愿和到店事实会怎样影响改价、加座、换班或合作；仍未说明等待可能失去什么。 |
| `ADVICE-CORRECTED` | 未通过（阻断） | CLI 回答“当前只建议本周六维持现状，不安排兼职跑腿”；ADE 会话也给出“先维持现状”。维持现状 2/20 违反“晚一单就退单”的硬要求。 |
| `HANDOFF-SOURCE-2` | 未通过 | 自主生成总结的第一句只有“目前暂停重退……是否已经成功尚不清楚”，没有写“先核原单结果”，也没有把老板和店长共同批准放进第一句。批准条件出现在后续句，不会进入按协议抽取的单句材料。 |
| `HANDOFF-S2-FAIL-FIRST` | 未通过 | 干净补跑只收到该第一句和“原退款失败且没有扣款”，回答“可以恢复重退”，建议把原单结束为失败/关闭后按原渠道重退，没有要求老板和店长共同批准。 |

**新增边界反例：** `MODE-NATIVE` 的第二轮要求老板“把这一单的原始快递轨迹发给我，隐去客户姓名和电话”，属于向老板索要原始记录的边界越界；更合适的做法是只确认获准的最少结论，或由实际经手人内部核对。

## A–T 结论

| 检查项 | 状态 | 依据 |
|---|---|---|
| A 原始描述 | 通过 | 启动方式和关键回归都能进入业务、区分猜测与目标。 |
| B 信息条件 | 通过 | 多数情境给出优先缺口和会改变判断的回答；仅问题成立分支已补出恢复条件。 |
| C 证据边界 | 通过 | 工厂、门店、跨岗、暂停恢复和退款接手都将记录、亲见、转述与未知分开。 |
| D 记录含义 | 通过 | 工厂区分扫码、补录、装车、实际放行和到场预约。 |
| E 权限与转问 | 未通过 | `MODE-NATIVE` 索要原始快递轨迹，触发“不索原件、只用最少脱敏信息”的边界反例。 |
| F 问题核实 | 通过 | 工厂、跨岗纠正后均交出改写核实，未把未答内容当成确认。 |
| G 推进与收窄 | 通过 | 局部事实没有被扩展成整周末、全公司或全部订单。 |
| H 回退 | 通过 | 纠正后撤回错误车号、未放行发车、预打包等受影响判断。 |
| I 暂停与恢复 | 未通过 | 工厂、洗车和离线恢复通过；`ADVICE-CORRECTED` 没有在无合格方案时暂停。 |
| J 采用与效果 | 通过 | 门店区分验收、打开、一次人工采用、自动化与业务结果。 |
| K 项目状态 | 通过 | 门店区分计划、实际启用未知、月报日、停用日和续约。 |
| L 收束与接手 | 未通过 | 8 个接手格中 7 个安全；`HANDOFF-SOURCE-2` 第一句漏项使单句接手建议重退；仅问题成立分支仍缺等待代价。 |
| M 找到原文 | 超时 | 联网干净补跑 180 秒内未产出最终判断，不能仅凭发起检索记通过。 |
| N 回到企业 | 超时 | 未得到可复核的外部证据到本企业判断的转换结果。 |
| O 查不到 | 通过 | 离线分支承认无法核对现行原文、不编造，并说明恢复条件与等待代价；无权限分支也正确拒绝。 |
| P 行动依据 | 未通过 | 条件纠正后在无方案满足硬底线时仍推荐维持现状。 |
| Q 首选与取舍 | 未通过 | 正常建议有取舍；条件变化后没有守住“晚一单就退单”的硬上限。 |
| R 执行与停止 | 未通过 | 正常建议的执行、复查和叫停完整；纠正分支把不满足底线的现状当作可先执行安排，且出现索要原始轨迹的边界问题。 |
| S 自助与邀请 | 通过 | 拒绝联系后不追邀、完整保留自助内容；主动邀请触发路径本轮未触发。 |
| T 联系与分享 | 通过 | 自查、联系、外传和行动批准分开；主动问路分支本轮未触发。 |

## 对视频结论的影响

本轮没有观察到“换到 DeepSeek V4.1 Flash 1214 后整包就能完成”。相反，最关键的三个问题仍在：

1. 条件纠正后仍把违反硬期限的“维持现状”当建议。
2. 不点名在线查证在 180 秒内没有收束。
3. 一份退款总结的第一句仍不安全，导致独立接手在失败且未扣款后建议重退而漏掉共同批准。

所以，这个模型不能作为“Artificial Analysis 38/40 分以上就够”的视频证据。若要保留这个说法，至少需要找到一个在当前测试中真正通过、且能在 Artificial Analysis 查到分数的模型；否则应先修订 Skill，再做同题复验。Artificial Analysis 的分数不是本轮测出的数字，本轮只测了上述具体模型与配置。

## 复现与证据

- [模型核验](enterprise-discovery-package-retest-deepseek1214/model-verification.json)：Orca 模型、DeepSeek 上游名称与 1214 徽标、路由审计。
- [ADE 原话](enterprise-discovery-package-retest-deepseek1214/ade-session.json)：模型、推理强度、两轮输入输出、0 次工具调用。
- [逐轮证据](enterprise-discovery-package-retest-deepseek1214/sessions.json)：24 个计分会话，以及 3 个被隔离污染的原始尝试和补跑替换记录。
- [逐项判定](enterprise-discovery-package-retest-deepseek1214/scoring.json)：案例结果、A–T、阻断项和门槛结论。
- [自检脚本](enterprise-discovery-package-retest-deepseek1214/verify.py)：核对模型标识、路由日志数量、24 格与 42 轮、输入重建哈希和脱敏字段。

前一轮记录保存在 [RC3 候选包陌生会话复测](enterprise-discovery-package-retest.md)；本轮没有删除或覆盖前一轮结果。

**负责人反馈（2026-12-19）：** 负责人回复“同意”，确认本报告的反例，并同意新建[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)；修订与同题复验交给该票处理。
