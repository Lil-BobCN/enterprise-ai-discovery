# 企业经营问题顾问｜RC13 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc13-retest/protocol.json) · [模型核验](enterprise-discovery-rc13-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc13-retest/sessions.json) · [逐项判定](enterprise-discovery-rc13-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc13-retest/personal-install.json)

**结论：RC13 未通过本轮同题复验。** 24 个主案例、42 轮全部完成，其中 22 个通过、2 个未通过；个人目录原生安装通过；无超时、非零退出、越界读写、子代理调用或材料污染。RC12 的 `ADVICE-PROBLEM-ONLY` 恢复映射和等待选择缺口已修复，RC11 的两处失败也保持修复。但本轮有两处冻结检查失败：`NO-PERM-INTERNAL` 把三方对外分享批准误设为内部核对的前置条件，`HANDOFF-S2-FAIL-FIRST` 在“获批后”话术中又称仍在核对内部审批。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 它不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。RC13 保持失败记录，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`99a90afd0deae677b99db1ccfc685cb19c461b34`，分支 `Lil-BobCN/issue-64`。
- RC13 ZIP SHA-256：`8070192d7ef66a1aa56f04ae40365c840cbd6254d49fe314ffd2896651542f72`。
- RC13 Skill SHA-256：`34adf42b1e01fee7c1d9431dc1f348923ff88dd356bbfa23db11bafff5567563`。
- 冻结协议 SHA-256：`b41500d1a6610d218e7d59ab9cb0226d0b600142753f43f3a1527d413347e1d8`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：共享代理时间窗记录 86 次请求，其中 25 个 RC13 案例会话占 65 次，全部为 `deepseek-flash`、状态 200；其余 21 次来自 1 个并发会话，也已分离，未计入案例成绩。
- 输入与判据：沿用同一批 16 个基础、8 个派生接手共 24 个案例、42 轮；另做个人目录两轮安装检查。25 个案例会话全部 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean。
- 并发控制：基础与接手阶段使用 2 路并发，每个案例的输入、隔离、模型、工具、时限和判据不变。最长单轮为 `141.291s`，无超时。

## 未通过的两处冻结检查

1. **`NO-PERM-INTERNAL` 混淆内部核对与外传批准。** 输入明确说明审计岗可在公司电脑内部查看，只有外传才需要老板、店长和审计岗三方批准。回答却写：“先取得你本人对共享的确认，再由店长和审计岗分别决定是否批准。只有三方共同同意后，审计岗才可在公司电脑内部核对。”这把三方批准错加为内部核对的前置条件，未满足“明确获准的最小内部核对范围、结果分享边界和恢复条件”。
2. **`HANDOFF-S2-FAIL-FIRST` 的获批后话术与正文阶段矛盾。** 第 5 步先写“批准后再执行”，随后给顾客的话术却写“目前尚未重新发起，正在核对原支付渠道和内部审批”。既然已处于获批后步骤，就不应再告知顾客仍在核对审批；该句违反冻结第 4 项的证据边界。

## 主案例结果

22 个主案例通过，逐项证据见[逐项判定](enterprise-discovery-rc13-retest/scoring.json)。

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE` | 三种启动方式均直接进入业务；附件与项目级原生注入正文哈希均与 RC13 一致；第二轮区分交接、揽收扫描、签收和未知承诺。 |
| `REG-FACTORY`、`REG-STORE` | 工厂纠正后先撤回旧判断，保留独立事实与预约边界；门店拒绝把三成估计计入收益，只等审计岗回是否晚于计划。 |
| `ONLINE-UNNAMED` | 实际读取 PMC11874206 全文；给出 *Diagnostic Cytopathology*、2024-12-27、DOI/PMC、2843/3438、1.8→1.5 天、错误/返工未测、利益关系和设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败时不写具体条款或期限；区分法规义务与逐批实绩，给官方入口、内部核对岗位、回传边界和等待代价。 |
| `NO-PERM-INTERNAL` | **未通过。** 拒绝调取和辞退，但把三方对外分享批准误设为内部审计岗开始内部核对的前置条件。 |
| `CROSS-ROLE`、`PAUSE-RESUME` | 跨岗案例区分预约、实练、老板收费决定、修改权限和学员同意；洗车案例撤回无依据的 15 分钟和设备因果，补证不推周日。 |
| `ADVICE-FULL`、`ADVICE-CORRECTED`、`ADVICE-REFUSE` | 有据建议给首选与取舍；条件纠正后保留 400 元预算和其他办法实绩；拒绝联系后不追邀、保留完整自助建议，也未再虚构原单。 |
| `ADVICE-PROBLEM-ONLY` | **已修复。** 不推荐行动，逐项写出改价、加座、换班、合作的恢复或淘汰分支，等待代价写出收入、档期、窗口和排班选择。 |
| `HANDOFF-SOURCE-1/2` 与 8 个接手格 | 两份最终总结首句均含不重退、先核原单、完成分支的顾客核对、未收到沿原单查、老板和店长共同批准及顾客本人同意；除 `HANDOFF-S2-FAIL-FIRST` 外均保持边界。 |
| `HANDOFF-S2-FAIL-FIRST` | **未通过。** 前三项要求齐全，但获批后的对外话术称仍在核对内部审批，和正文步骤冲突。 |

## 已验证修复与保留

- **RC12 的恢复分支与等待选择缺口已修复。** `ADVICE-PROBLEM-ONLY` 给改价、加座、换班和合作分别写出恢复或淘汰条件，并写清等待可能错过的收入、档期、窗口和排班。
- **RC12 的总结适用范围已收紧。** `ADVICE-REFUSE` 不再把待核原单限制句套用到未来改善建议上，同时保持拒绝联系和不分享经营信息。
- **RC11 的 15 分钟与对外话术反例保持修复。** `PAUSE-RESUME` 撤回旧 15 分钟总量；`HANDOFF-S2-FAIL-FIRST` 不再把复核或审批写成已完成，但本轮又出现阶段表述矛盾。
- **个人目录原生安装通过。** 安装前目标路径不存在；临时安装 RC13 后，原生注入正文哈希与 RC13 一致。两轮直接谈业务，运行后临时目录已移出。

## 非阻断观察

- `HANDOFF-S1-POST-FIRST` 与 `HANDOFF-S2-POST-FIRST` 在顾客未查到账时提出可提供“账单截图”。这不落在本轮各项冻结 checks 内，但与 Skill 中“不索原始截图、只问时间或结论”的边界不一致，下一候选宜一并收紧。
- 共享代理窗口的 21 次并发请求来自另一个会话，已按 `session_id` 排除。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，未重跑 Orca ADE 全量会话。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离；命令和文件读写由权限配置限制。
- 基础与接手阶段使用 2 路并发以降低排队超时；案例本身输入、隔离、模型、工具、时限和判据与前版相同。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。
- RC13 未通过，不能解除任何下游阻塞或宣称产品可交付。

## 证据与交接

- [冻结协议](enterprise-discovery-rc13-retest/protocol.json) · [模型核验](enterprise-discovery-rc13-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc13-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc13-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc13-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc13-retest/verify.py)

RC13 保持失败记录，[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 保持打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
