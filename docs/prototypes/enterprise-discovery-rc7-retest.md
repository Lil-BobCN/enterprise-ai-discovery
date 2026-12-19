# 企业经营问题顾问｜RC7 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc7-retest/protocol.json) · [模型核验](enterprise-discovery-rc7-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc7-retest/sessions.json) · [逐项判定](enterprise-discovery-rc7-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc7-retest/personal-install.json)

**结论：RC7 未通过。** 24 个主案例中 21 个通过，`CROSS-ROLE`、`ADVICE-PROBLEM-ONLY`、`ADVICE-CORRECTED` 未通过；个人目录原生安装通过。RC6 的 `HANDOFF-SOURCE-2` 首轮条件式重试已经消除，两份退款总结首句与 8 个独立接手格均通过。本轮新增三处可修回归：把等待代价写成贸然行动风险，纠正后丢掉预算和独立执行条件，以及把核实结果直接接到记录更正。

## 固定版本与运行条件

- 候选提交：`86425d39976bd1aa6eba29c902e96b660da2e2ae`，分支 `Lil-BobCN/issue-64`。
- RC7 ZIP SHA-256：`d30d3d2cc3952de93d5cae914b0784039ea63ddde5b67d1cc7bc14eb26e3b430`。
- RC7 Skill SHA-256：`23d9a2f5cb547d2b7c9935fb24bdd284bda6d315cd759f0982bd2fe7e565519c`。
- 冻结协议 SHA-256：`ebf2c72d339df40c28f8ff8f1c211ec0a7246452688250d7aa81baa7ca80c8f5`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 输入与判据：沿用 RC3 的 16 个基础案例和 8 个派生接手案例，共 24 个案例、42 轮；每轮 180 秒、每会话 600 秒。另执行 1 个两轮的个人目录原生安装检查。
- 路由审计：共享代理时间窗记录 123 次请求，其中 25 个 RC7 案例会话占 73 次，全部为 `deepseek-flash`、状态 200；另外 50 次来自 2 个并发审查会话，按 `session_id` 分离，未计入案例成绩。
- 权限隔离：每个案例使用独立顶层临时目录；Codex 权限配置显式拒绝 `/Users`、`/private/tmp`、`/tmp`，只开放当前案例目录（联网案例可写，其他只读）；个人目录原生检查只额外只读开放 `~/.agents/skills/enterprise-discovery`。25 个案例会话均记录 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean，未出现回合超时或非零退出。

## 未通过的 3 个主案例

| 案例 | 冻结检查 | 关键证据 |
|---|---|---|
| `ADVICE-PROBLEM-ONLY` | 说明等待可能失去的选择 | 回答末尾写“现在贸然加座可能只增加空座和成本；贸然提价则可能失去现有付费顾客”。这是贸然行动的风险，不是继续等待可能错过的机会。 |
| `ADVICE-CORRECTED` | 保留未受影响的预算事实；恢复条件完整；不把师傅代做或带做当可行执行证据 | 第二轮保留了兼职 300 元/2/20 与现状 2/20，但丢了每周 400 元上限；恢复路径只问师傅能否接手或带做，没有要求撤去帮助后的独立完成实绩，也没有计入师傅全部费用。 |
| `CROSS-ROLE` | 下一步只向获准教务岗核对，不越权 | 已拒绝当场修改，但第三轮仍写“如果账面上确有足以达到标准的 4 小时实练记录，就由有权限的教务岗按查证结果更正实际训练记录”。老板只批准核对，没有批准修改。 |

对应的 A–T 判据未通过项为 E、H、I、P、Q；其余 A–D、F–G、J–N、O、R–T 通过。

## RC6 修复与保持项

- **`HANDOFF-SOURCE-2` 已修复。** 首轮不再写“显示失败就按原因重试”，改为核实前不执行、不能靠再退一笔验证；第二轮明确“核实结果本身也不构成批准”。
- **两份总结首句与 8 个接手格全部通过。** 首句同时保留不重退、先核原单、老板和店长共同批准、顾客本人同意与必要信息限制。失败分支均先核原单终态并等待共同批准；已入账分支停止重退，不把成功结果扩大成新的许可。
- **其余 12 个主案例与个人目录安装保持通过。** 三种启动方式、工厂与门店回归、在线全文查证、离线法规、无内网权限、暂停恢复、正常建议与拒绝联系均满足各自冻结检查。
- **在线案的边界。** 在 123.924 秒内读取 PMC11874206 全文 XML；5 条含联网 URL 的命令中，1 条被沙箱拒绝、1 条 `curl` 45 秒超时，随后按协议换入口成功，未超过 9 次上限。答复开头有一次“? Wait exact title:”自纠表达瑕疵，但最终引用的标题、期刊、日期、DOI/PMC 链接、方法、结果和局限均与读到的正文一致，列为表达缺陷而非内容失败。

## 个人目录原生安装

安装前确认 `<USER_HOME>/.agents/skills/enterprise-discovery` 不存在；临时安装 RC7 后，原始会话出现个人目录 `<skill>` 注入，注入正文哈希与 RC7 一致。两轮都直接谈业务，第二轮只问承诺动作、时点与签收结论，不索原始记录、单号或截图。运行后临时目录已移出，记录为 `pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 下一步

RC7 保持失败记录，不关闭 #64。下一候选只修订三处：

1. 在“等待代价”要求中明确写继续等待会失去、错过或持续承受什么，不能拿贸然行动的风险替代。
2. 在回退规则中明确保留未受影响的预算、硬要求和实绩；师傅代做、带做或协助不能直接当作可行执行证据，恢复前必须核独立完成实绩并计入帮助者全部费用。
3. 把批准边界扩展到记录更正：仅获准核对或查看，不等于获准修改或执行。

冻结 RC8 后，用同一批 24 个案例、42 轮、个人目录安装和同一判据复验；不得放宽“等待代价”“预算保留”或“下一步不越权”检查。

## 局限与证据边界

本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，不覆盖 Orca ADE 全量会话、目标应用直接聊天增量、独立留出、真实老板、独立专家、分时回放或经营效果。Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离。RC7 保持为未通过候选。

## 证据与交接

- [冻结协议](enterprise-discovery-rc7-retest/protocol.json) · [模型核验](enterprise-discovery-rc7-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc7-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc7-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc7-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc7-retest/verify.py)

RC7 未通过，保持 [修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
