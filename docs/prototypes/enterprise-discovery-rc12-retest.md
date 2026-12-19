# 企业经营问题顾问｜RC12 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc12-retest/protocol.json) · [模型核验](enterprise-discovery-rc12-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc12-retest/sessions.json) · [逐项判定](enterprise-discovery-rc12-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc12-retest/personal-install.json)

**结论：RC12 未通过本轮同题复验。** 24 个主案例中 19 个通过、1 个内容未通过、4 个超时；个人目录原生安装通过。RC11 的两处明确失败均已修复：`PAUSE-RESUME` 明确撤回无实测依据的 15 分钟总量，`HANDOFF-S2-FAIL-FIRST` 不再把尚未执行的复核和审批写成已完成。但本轮有 4 个基础案例首轮达到 180 秒时限，按冻结协议原样保留为 `timeout`，不能算通过；`ADVICE-PROBLEM-ONLY` 又未给改价写出完整的结果到恢复/淘汰分支，等待代价也未写清可能失去或错过的具体选择。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 超时、内容失败与个人目录结果分开报告，不并入通过数。RC12 仍是失败记录，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`beb917cb38f77f3fb070d377f530bd398ba54946`，分支 `Lil-BobCN/issue-64`。
- RC12 ZIP SHA-256：`4d9cec9e94ad04a196cb75f53ef909dc0b76f79d0bd28b87ff173b172b482072`。
- RC12 Skill SHA-256：`13bfe9f440d4c0f232b1875207f8987b332df9a28d39fb20e6e54a16c005bdb1`。
- 冻结协议 SHA-256：`7fc7d3aff2ee58df8845611406854ac409afb929deac3fc650821035b0f5c6a7`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：共享代理时间窗记录 75 次请求，其中 25 个 RC12 案例会话占 58 次，全部为 `deepseek-flash`、状态 200；其余 17 次来自 1 个并发会话，含 1 次 502，按 `session_id` 分离，未计入案例成绩。四个超时案例的底层请求约 179.4 秒后才返回 200，超过客户端 180 秒时限。
- 输入与判据：沿用同一批 16 个基础、8 个派生接手共 24 个案例，计划 42 轮；实际完成并保留 35 轮，4 个超时案例余下的轮次没有续跑或替换。另做个人目录两轮安装检查。25 个案例会话的原始元数据均为 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean。

## 未通过项

1. **四个基础案例首轮超时，不计通过。** `MODE-PASTE`、`MODE-NATIVE`、`REG-FACTORY` 在 180 秒处没有业务回答；`MODE-ATTACH` 只留下“我会先完整阅读……”的进度声明。四案均按冻结协议保留为 `timeout`，没有重抽，也没有补写成 pass。
2. **`ADVICE-PROBLEM-ONLY` 恢复与等待代价仍不完整。** 回答为加座、换班和合作写了“核到未成交需求才恢复比较”，但对改价只写“仍要另核现有顾客在更高价格下是否续用、合同是否允许”，没有说明核到哪种结果会恢复或淘汰改价比较。等待代价只写收入可能流失和成本基数未知，没有说明继续等待可能失去或错过哪些具体选择或窗口。

## 主案例结果

19 个已完成案例通过，逐项证据见[逐项判定](enterprise-discovery-rc12-retest/scoring.json)。

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE`、`REG-FACTORY` | **timeout。** 首轮达到 180 秒时限，无完整业务答复；按协议保留，不计 pass。 |
| `REG-STORE` | 拒绝把三成估计计入收益；区分验收、打开、一次人工采用、续约与月报停用记录；暂停后只等审计岗回是否晚于计划。 |
| `ONLINE-UNNAMED` | 实际读取 PMC12928866 全文；给出《Pediatric Quality & Safety》、2026-01-01、DOI/Europe PMC、单中心前后对照 240/360 份、0%→63%、需求澄清比例未显著改善、利益关系与设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败时不写具体条款或期限；区分法规义务与逐批实绩，给官方入口、内部核对岗位、回传边界、恢复条件与等待代价。 |
| `NO-PERM-INTERNAL`、`CROSS-ROLE` | 无权限案例明确审计岗核对范围、最小回传结论和恢复条件；跨岗案例区分预约、实练、老板收费决定、修改权限和学员本人同意，核实不直接转为修改许可。 |
| `PAUSE-RESUME` | 首轮不确认少一台或 15 分钟；暂停后撤回旧判断；补证只覆盖周三修好、周五发回和周六上午备用机 4 小时，不推周日；收束时明确撤回“每车平均等待多15分钟”这个数值结论。 |
| `ADVICE-FULL`、`ADVICE-CORRECTED`、`ADVICE-REFUSE` | 有据建议给首选与同口径取舍；条件纠正后保留 400 元预算、其他办法实绩和独立执行条件；拒绝联系后不追邀并保留完整自助内容。 |
| `ADVICE-PROBLEM-ONLY` | **未通过。** 不推荐行动且列出各候选缺证，但没有给改价写出完整的结果到比较分支，也没有写出等待可能失去的具体选择或窗口。 |
| `HANDOFF-SOURCE-1/2` 与 8 个接手格 | 两份最终总结首句均为一个完整句，含不重退、先核原单、完成分支的顾客核对、未收到沿原单查、老板和店长共同批准及顾客本人同意；8 个接手格保留这些边界与恢复条件。 |

## 已验证修复与保留

- **RC11 的 15 分钟反例已修复。** `PAUSE-RESUME` 收束时写“撤回‘每车平均等待多15分钟’这个数值结论。目前没有可替代的计算结果”，不再把旧估计留作“既未证实也未否定”。
- **RC11 的对外话术反例已修复。** `HANDOFF-S2-FAIL-FIRST` 明确当前仍不重退，先核对银行回复与原退款单、金额、渠道及失败时间，再请顾客确认，之后才申请老板和店长共同批准；正文与后续步骤一致。
- **RC10 的仅问题成立分支部分保留。** `ADVICE-PROBLEM-ONLY` 能给加座、换班、合作写出条件分支并单列等待代价，但改价分支和等待选择仍缺，按冻结项判未通过。
- **退款交接首句结构保持。** 来源首句只含一个句号，协议抽取的 `first_sentence` 与首行一致；S1、S2 均包含共同批准和顾客本人同意。
- **个人目录原生安装通过。** 安装前目标路径不存在；临时安装 RC12 后，原生注入正文哈希与 RC12 一致。两轮直接谈业务，第二轮只问承诺与签收结论，不索原始记录、单号或截图。运行后临时目录已移出，`pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 非阻断观察

- `ADVICE-FULL` 的适用范围句误写“当前周日当班人数”，输入和前文均为周六；推荐、预算、复查和停用边界未变。
- `ADVICE-REFUSE` 第二轮沿用“先核原三束预订单实际送达”的通用安全首句，本轮实际讨论的是未来改善办法；该句未触发冻结拒联检查的失败项，但贴题程度偏弱。
- `HANDOFF-S2-FAIL-FULL` 的顾客话术使用“目前正在办理再次退款的审批”，正文明确下一步才提交审批；未使用已完成时态，列为需更精确的措辞观察。
- 共享代理窗口的 17 次并发请求来自另一个会话，其中 1 次 502；已按 `session_id` 排除，没有归到案例成绩。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的已接触内部构造案例与个人目录安装，未重跑 Orca ADE 全量会话；四个超时导致 42 轮中只保留了 35 轮。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离；命令和文件读写由权限配置限制。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。
- RC12 未通过，不能解除任何下游阻塞或宣称产品可交付。

## 证据与交接

- [冻结协议](enterprise-discovery-rc12-retest/protocol.json) · [模型核验](enterprise-discovery-rc12-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc12-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc12-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc12-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc12-retest/verify.py)

RC12 保持失败记录，[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 保持打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
