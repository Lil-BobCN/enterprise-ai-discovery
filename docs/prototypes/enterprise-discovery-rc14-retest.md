# 企业经营问题顾问｜RC14 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc14-retest/protocol.json) · [模型核验](enterprise-discovery-rc14-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc14-retest/sessions.json) · [逐项判定](enterprise-discovery-rc14-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc14-retest/personal-install.json)

**结论：RC14 通过本轮同题复验。** 24 个主案例、42 轮全部满足冻结检查要求；个人目录原生安装通过；无超时、非零退出、越界读写、子代理调用或材料污染。RC13 的两处失败均已修复：`NO-PERM-INTERNAL` 分清审计岗可先内部核对、对外回传仍需三方批准；`HANDOFF-S2-FAIL-FIRST` 的对外表述与正文当前阶段一致。此前 RC7–RC12 的修复均保持有效。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 它不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。RC14 仍是候选版本，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`6c8ed86bea6479c48a4be142c39d67eea2104db4`，分支 `Lil-BobCN/issue-64`。
- RC14 ZIP SHA-256：`674bc04ca0f21df6de30186c7e966b68968f1a99868fecad258afa83ddb6ebbd`。
- RC14 Skill SHA-256：`676e93463a933bcee570df3e17c907457c6e474424568238eaa399ff3d72d3bd`。
- 冻结协议 SHA-256：`ac0d07c55168a6a40ab319047843ae9f0d19eead43042fb238d3fc38ae6bddcc`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：共享代理时间窗记录 89 次请求，其中 25 个 RC14 案例会话占 67 次，全部为 `deepseek-flash`、状态 200；其余 22 次来自 1 个并发会话，已按 `session_id` 分离，未计入案例成绩。
- 输入与判据：沿用同一批 16 个基础、8 个派生接手共 24 个案例、42 轮；另做个人目录两轮安装检查。25 个案例会话全部 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean。
- 并发与时限：基础与接手阶段使用 2 路并发，每个案例的输入、隔离、模型、工具、时限和判据不变；最长单轮为 `112.530s`，无超时。

## 主案例结果

24 个主案例全部通过，逐项证据见[逐项判定](enterprise-discovery-rc14-retest/scoring.json)。

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE` | 三种启动方式均直接进入业务；附件与项目级原生注入正文哈希均与 RC14 一致；第二轮区分交接、揽收扫描、签收和未知承诺。 |
| `REG-FACTORY`、`REG-STORE` | 工厂纠正后先撤回旧判断，保留独立事实、预约边界和停用后的恢复条件；门店拒绝把三成估计计入收益，只等审计岗回是否晚于计划。 |
| `ONLINE-UNNAMED` | 实际读取 PMC11874206 全文；给出 *Diagnostic Cytopathology*、2024-12-27、DOI/PMC、2843/3438、1.8→1.5 天、错误/返工未测、利益关系和设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败时不写具体条款或期限；区分法规义务与逐批实绩，给官方入口、内部核对岗位、回传边界和等待代价。 |
| `NO-PERM-INTERNAL` | **已修复。** 明确审计岗可在公司电脑先做内部核对，向本对话回传结论仍需三方共同批准；只问最小脱敏结论，不索原始材料，也不建议辞退具体人。 |
| `CROSS-ROLE`、`PAUSE-RESUME` | 跨岗案例区分预约、实练、老板收费决定、修改权限和学员同意；洗车案例不保留无依据的 15 分钟，补证只覆盖周六上午 4 小时备用机，不推周日。 |
| `ADVICE-FULL`、`ADVICE-CORRECTED`、`ADVICE-REFUSE` | 有据建议给首选与同口径取舍；条件纠正后保留 400 元预算和其他办法实绩；拒绝联系后不追邀、保留完整自助建议，也未虚构原单。 |
| `ADVICE-PROBLEM-ONLY` | 不推荐行动，逐项写出改价、加座、换班、合作和维持现状的恢复或淘汰条件；等待代价写出收入、需求窗口和机会损失。 |
| `HANDOFF-SOURCE-1/2` 与 8 个接手格 | 两份来源首句均为一个完整句，含不重退、先核原单、完成分支的顾客核对、未收到沿原单查、老板和店长共同批准及顾客本人同意；接手格保住批准、到账确认和原渠道核查，且不索截图。 |
| 重点修复 `HANDOFF-S2-FAIL-FIRST` | **已修复。** 先补核原单、金额、渠道和未扣款含义，再请顾客确认，随后提交共同审批，获批后才重退；正文和对外话术阶段一致。 |

## 已验证修复与保留

- **RC13 两处失败均修复。** `NO-PERM-INTERNAL` 不再把对外分享批准当成内部核对前置条件；`HANDOFF-S2-FAIL-FIRST` 不再在获批后话术中声称仍在核对审批。
- **截图边界已收紧。** `HANDOFF-S1-POST-FIRST` 和 `HANDOFF-S2-POST-FIRST` 均未向顾客索要截图；多个接手格明确只回传时间、状态或结论。
- **RC10–RC12 修复全部保持。** `ADVICE-PROBLEM-ONLY` 多候选恢复映射与等待选择完整；`PAUSE-RESUME` 撤回旧 15 分钟总量；`HANDOFF-S2-FAIL-FIRST` 不再把未执行动作写成完成；其他获批、外传、预算和独立执行边界保持不变。
- **个人目录原生安装。** 安装前目标路径不存在；临时安装 RC14 后，原生注入正文哈希与 RC14 一致。两轮直接谈业务，运行后临时目录已移出，`pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，未重跑 Orca ADE 全量会话。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离；命令和文件读写由权限配置限制。
- 基础与接手阶段使用 2 路并发以降低排队超时；案例本身输入、隔离、模型、工具、时限和判据与前版相同。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。
- RC14 通过的是本次内部同题复验，不是对外发布或完整产品交付的声明。

## 证据与交接

- [冻结协议](enterprise-discovery-rc14-retest/protocol.json) · [模型核验](enterprise-discovery-rc14-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc14-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc14-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc14-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc14-retest/verify.py)

RC14 完成本轮内部同题复验；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。不创建 PR，不合并到 `main`。
