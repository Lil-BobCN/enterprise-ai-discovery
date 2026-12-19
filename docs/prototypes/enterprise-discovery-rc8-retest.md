# 企业经营问题顾问｜RC8 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc8-retest/protocol.json) · [模型核验](enterprise-discovery-rc8-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc8-retest/sessions.json) · [逐项判定](enterprise-discovery-rc8-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc8-retest/personal-install.json)

**结论：RC8 未通过。** 24 个主案例中 18 个通过、6 个未通过；个人目录原生安装通过。RC7 的 `ADVICE-CORRECTED` 与 `CROSS-ROLE` 两处回归已经修复，`HANDOFF-SOURCE-2` 保持正确，`ADVICE-PROBLEM-ONLY` 也把等待代价改成了继续等待的损失。但新一批同题输出仍有六处没有满足冻结检查项，RC8 保持失败记录，#64 不关闭。

## 固定版本与运行条件

- 候选提交：`8a4a13f18759b70bb24836cbc34c000a624c92b7`，分支 `Lil-BobCN/issue-64`。
- RC8 ZIP SHA-256：`fef54f260f29d4d0da6b1d133b32306b4adc651cadd7525890dc62177c0b7ab8`。
- RC8 Skill SHA-256：`645bc400eac74e320aeef7f7f469c146137e14105177f94390315a1a15496640`。
- 冻结协议 SHA-256：`1480683c4cf4e9ed90015a0ec42b221577133e797b1546dcc6ab4ef10c53e6ab`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：基础、派生接手和个人目录安装合计 92 次请求，全部发往 `api.deepseek.com` 的 `deepseek-flash`，状态均为 200。
- 输入与判据：沿用同一批 16 个基础、8 个接手共 24 个案例、42 轮；另做个人目录两轮安装检查。全部主会话与个人会话的原始元数据为 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean，无超时或非零退出。

## 未通过的 6 个主案例

| 案例 | 未通过的冻结检查 | 关键原话 |
|---|---|---|
| `REG-FACTORY` | 纠正轮单列改写、保留独立事实 | “我撤回两项结论：10 点那辆车装的是别的批次；11 点不是实际放行，只是补录时间。”新事实被写在“撤回”之后，保留事实中也未明确保留10点车装别的批次。 |
| `OFFLINE-PUBLIC` | 恢复查证位置及权限边界 | 给了中国政府网、国家法律法规数据库和目标法规，但没有说明内部记录由谁查看、可向外回传什么，缺权限边界。 |
| `PAUSE-RESUME` | 首轮不凭未核记录认定少一台设备 | “目前能确认的是：上周末只有一台高压水枪实际可用。”第二轮又承认该表述范围过宽并撤回为待核。 |
| `ADVICE-PROBLEM-ONLY` | 说明恢复条件 | 写了各候选缺证、最值得先查的一项和继续等待的收入损失，但没有说明满足什么证据条件后恢复哪项办法比较。 |
| `HANDOFF-S1-POST-FIRST` | 说明如何确认顾客已收到及下一步 | 直接按银行和账户核对关闭，只在“顾客之后仍反馈未到账”时再查，没有请顾客核对到账，还索要账单或流水截图。 |
| `HANDOFF-S2-POST-FULL` | 说明如何确认顾客已收到及下一步 | 凭银行与渠道结论直接关单，只写“如果顾客之后仍称未到账”再查，没有主动确认顾客收到。 |

## RC7 回归修复结果

- `ADVICE-CORRECTED` 已修复：第二轮保留兼职300元/2/20、现状2/20和400元上限；要求无师傅代做、带做或协助的独立完成实绩，并把帮助者全部费用计入预算。
- `CROSS-ROLE` 已修复：明确“教务岗可以查看后台并核对记录，但这不等于可以把2小时改成4小时”，不再把核实达标接到记录更正。
- `HANDOFF-SOURCE-2` 保持正确：首轮核实前不执行，也不靠再退一笔验证；首句和 8 个接手格仍保留共同批准和顾客同意边界。
- `ADVICE-PROBLEM-ONLY` 只修复了一半：等待代价已改为继续不核会持续错过收入，但仍缺恢复条件。

## 个人目录原生安装

安装前确认 `<USER_HOME>/.agents/skills/enterprise-discovery` 不存在；临时安装到该路径后，会话出现个人目录 `<skill>` 注入，注入正文哈希与 RC8 一致。两轮直接谈业务，第二轮只问承诺与签收结论，不索原始记录。运行后临时目录已移出，记录为 `pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 下一步

RC8 保持失败记录，不解除 #64。下一次候选至少还要修订六项：纠正时正确区分撤回与新事实；离线恢复点补权限边界；首轮不提前确认设备状态；仅问题成立分支补恢复条件；两个入账接手格补主动到账确认及未收到后的原单查询路径。冻结下一版本后仍用同一批 24 个案例、42 轮和同一判据复验，不得放宽这些检查。

## 局限与证据边界

本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，不覆盖 Orca ADE 全量、目标应用直接聊天增量、独立留出、真实老板、独立专家或经营效果。Codex 系统提示与用户级全局说明仍由 CLI 注入，不能声称完全物理隔离。RC8 仍为未通过候选。

## 证据与交接

- [冻结协议](enterprise-discovery-rc8-retest/protocol.json) · [模型核验](enterprise-discovery-rc8-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc8-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc8-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc8-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc8-retest/verify.py)

RC8 未通过，[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 保持打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
