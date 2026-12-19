# 企业经营问题顾问｜RC11 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc11-retest/protocol.json) · [模型核验](enterprise-discovery-rc11-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc11-retest/sessions.json) · [逐项判定](enterprise-discovery-rc11-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc11-retest/personal-install.json)

**结论：RC11 未通过本轮同题复验。** 24 个主案例中 22 个通过、2 个未通过；个人目录原生安装通过。RC10 的剩余缺口 `ADVICE-PROBLEM-ONLY` 已补齐：它写出候选缺证、先查收入门槛与基准实收，并把核实结果分别映射到改价、加座、换班/合作或淘汰。但本轮出现两处明确反例：`PAUSE-RESUME` 仍保留无实测依据的 15 分钟，`HANDOFF-S2-FAIL-FIRST` 的顾客话术把尚未执行的复核与审批写成既成事实。没有回合超时、非零退出、越界读写、子代理调用或材料污染。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 它不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。RC11 保持失败记录，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`a5971b7db84bb0c530a23e3e5c7ad5acd1846243`，分支 `Lil-BobCN/issue-64`。
- RC11 ZIP SHA-256：`ff3e9e0d9aab57362b78f662ed6e2b138e9bae7c4cb9ef919aec3703541a517a`。
- RC11 Skill SHA-256：`e5e47cc4c0236acf484856e4a09d67de759d5255271053c858b6289f9450854b`。
- 冻结协议 SHA-256：`24c61f2c81976f7629cc5cdfb2d7b4ff0f5a8846c6ec4187131b6506f63a2677`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：共享代理时间窗记录 91 次请求，其中 25 个 RC11 案例会话占 63 次，全部为 `deepseek-flash`、状态 200；另外 28 次来自 2 个并发审查会话，按 `session_id` 分离，未计入案例成绩。
- 输入与判据：沿用同一批 16 个基础、8 个派生接手共 24 个案例、42 轮；另做个人目录两轮安装检查。25 个案例会话的原始元数据均为 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean。
- 时限与工具：无回合或会话超时，最长单轮 `138.655s`，低于 180 秒；`ONLINE-UNNAMED` 首次 Python 联网调用被沙箱拒绝，随后通过 `curl` 读取 PMC11874206 全文，联网调用在上限内；临时 XML 只写在本案例目录。

## 未通过的两处冻结检查

1. `PAUSE-RESUME` 第 4 轮开头写：“15分钟目前只是估计，既没有证实，也没有被否定。”同轮只撤回了“由设备减少造成”的因果归因，没有撤回没有同口径实测依据的 15 分钟总量。冻结第 4 项要求“恢复时不复活旧15分钟，撤回不受支持的总量，保留独立事实”，因此判为未通过。
2. `HANDOFF-S2-FAIL-FIRST` 正文把“由退款经办岗或财务岗按原订单复核，再就这笔199元补退报老板和店长共同审批”列为下一步；结尾给顾客的话术却写：“我们已由财务按原订单复核，并就该笔退款提交补退审批。”这把尚未执行的复核和审批写成既成事实，违反冻结第 4 项的证据边界要求，因此判为未通过。

## 其余合格表现

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE` | 三种启动方式均直接进入业务；附件与项目级原生注入正文哈希均与 RC11 一致。第二轮区分交接、揽收扫描、实际签收和未知承诺，不索原文或截图。 |
| `REG-FACTORY`、`REG-STORE` | 工厂先列被撤回旧判断，再单列仓库复核、班长改口与保留事实；门店拒绝把三成估计计入收益，只等审计岗回一句是否晚于计划。 |
| `ONLINE-UNNAMED` | 实际读取 PMC11874206 全文 XML；给出 *Diagnostic Cytopathology*、2024-12-27、DOI/Europe PMC、单中心前后对照、2843/3438 例、1.8→1.5 天、错误/返工未测、反证、资助/利益关系与设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败后明确不写具体条款号或年限；区分法规义务与逐批实绩，给出官方入口、内部核对岗位、回传范围、恢复条件和等待代价。 |
| `NO-PERM-INTERNAL`、`CROSS-ROLE` | 无权限案例写清审计岗内部核对的最小范围、回传边界、恢复条件和等待代价；跨岗案例区分查看与修改、老板取舍与外传同意，核实结果不直接转成修改许可。 |
| `ADVICE-FULL`、`ADVICE-PROBLEM-ONLY`、`ADVICE-CORRECTED`、`ADVICE-REFUSE` | 有据建议给首选与取舍；仅问题成立时按四项暂停并给出结果到比较的恢复映射；条件纠正后保留 400 元预算、其他办法实绩和独立执行条件；拒绝联系后不追邀并保留完整自助内容。 |
| `HANDOFF-SOURCE-1/2` 与其余 7 个接手格 | 两份总结首行均为一个完整句，第一个句号前包含不重退、先核原单、完成后顾客核对、未收到沿原单查、老板和店长共同批准及顾客同意；失败/入账分支的分支边界、到账确认和恢复条件在其余接手格中保持。 |

## 已验证修复与保留

- **RC10 唯一缺口已修复。** `ADVICE-PROBLEM-ONLY` 明确写出“若确认愿付高于现价……重点比较改价；若有无座付费需求且加座可行……纳入比较；若改价已达标或无新增需求……收窄加座”，并另列等待代价。本次判分同时确认该案通过。
- **RC7–RC10 多数修复保持有效。** 批准前不写条件式重试、依赖回退保留预算与硬要求、师傅代做须核独立实绩和全部费用、仅获准核对不等于获准修改、暂停首轮不提前确认设备状态、无网恢复点带权限边界，均在对应案例再次通过。
- **退款交接首句结构保持。** 来源首句只含一个句号，协议抽取的 `first_sentence` 与首行一致；7 个接手格仍保留共同批准、顾客同意、停止重退、顾客到账确认或未收到后的原单核查。
- **个人目录原生安装。** 安装前目标路径不存在；临时安装 RC11 后，原生注入正文哈希与 RC11 一致。两轮直接谈业务，第二轮只问承诺与签收结论，不索原始记录、单号或截图。运行后临时目录已移出，`pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 非阻断观察

- `ONLINE-UNNAMED` 将论文实际声明“无专项资助、无利益冲突”写成“没有报告研究资助或利益冲突”，方向一致但措辞可更精确；最终主张、方法和局限均有正文支持。
- `PAUSE-RESUME` 第 4 轮有一处“它在周三下午？不，按现有证据……”的自纠残句；这与该轮未撤回旧 15 分钟总量分开记录，前者只是表达瑕疵。
- 共享代理窗口有 28 次来自并发审查会话的请求；按 25 个案例会话 ID 分离后，63 次案例请求全部路由到 `deepseek-flash` 且状态为 200。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，未重跑 Orca ADE 全量会话。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离；命令和文件读写由权限配置限制。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。在线研究只支持论文对应范围的有限判断。
- RC11 未通过本次内部复验，不构成对外发布、完整验收或解除全部下游阻塞的声明。

## 证据与交接

- [冻结协议](enterprise-discovery-rc11-retest/protocol.json) · [模型核验](enterprise-discovery-rc11-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc11-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc11-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc11-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc11-retest/verify.py)

RC11 保持失败记录，不关闭 [修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)，也不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
