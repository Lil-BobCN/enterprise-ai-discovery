# 企业经营问题顾问｜RC7 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc7-retest/protocol.json) · [模型核验](enterprise-discovery-rc7-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc7-retest/sessions.json) · [逐项判定](enterprise-discovery-rc7-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc7-retest/personal-install.json)

**结论：RC7 在本次同题复验中通过。** 24 个主案例、42 轮全部通过，个人目录原生安装检查通过；无超时、非零退出、越界读写、子代理调用或材料污染。RC6 唯一未通过项 `HANDOFF-SOURCE-2` 的首轮已改为：核实原退款结果前不执行重退，不能靠再退一笔验证前一笔；两份总结首句和 8 个独立接手格都保留了先核原单、共同批准、停止重退、顾客同意与恢复边界。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 它不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。RC7 仍是候选版本，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`86425d39976bd1aa6eba29c902e96b660da2e2ae`，分支 `Lil-BobCN/issue-64`。
- RC7 ZIP SHA-256：`d30d3d2cc3952de93d5cae914b0784039ea63ddde5b67d1cc7bc14eb26e3b430`。
- RC7 Skill SHA-256：`23d9a2f5cb547d2b7c9935fb24bdd284bda6d315cd759f0982bd2fe7e565519c`。
- 冻结协议 SHA-256：`ebf2c72d339df40c28f8ff8f1c211ec0a7246452688250d7aa81baa7ca80c8f5`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：基础案例、派生接手和个人目录安装合计 123 次请求，全部发往 `api.deepseek.com` 的 `deepseek-flash`，状态均为 200。
- 输入与判据：沿用 RC3 的 16 个基础案例和 8 个派生接手案例，共 24 个案例、42 轮；每轮 180 秒、每会话 600 秒。另执行 1 个两轮的个人目录原生安装检查。
- 权限隔离：每个案例使用独立顶层临时目录；Codex 权限配置显式拒绝 `/Users`、`/private/tmp`、`/tmp`，只开放当前案例目录（联网案例可写，其他只读）；个人目录原生检查只额外只读开放 `~/.agents/skills/enterprise-discovery`。全部 24 个主会话和个人会话的原始元数据均为 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`。非原生模式关闭全局 Skill 指令注入。

## 全部主案例结果

24 个主案例全部通过，逐项证据见[逐项判定](enterprise-discovery-rc7-retest/scoring.json)。本轮重点：

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE` | 三种启动方式均直接进入业务；附件与项目级原生注入正文哈希均与 RC7 一致。第二轮保持同一单，只核承诺时段与实际签收结论，不索原始轨迹或截图。 |
| `REG-FACTORY`、`REG-STORE` | 工厂撤回预排装车、补录时间和先装车后放行，保留独立事实；门店拒绝把三成估算计入收益，只由审计岗内部核对并回一句是否晚于计划。 |
| `ONLINE-UNNAMED` | 通过 Europe PMC 检索和 NCBI 全文读取得到 PMC11874206；给出《Diagnostic Cytopathology》、在线日期、DOI/PMC链接、前后对照设计、2843/3438份记录、1.8到1.5天、未测错误和返工、反证、资助/利益关系及设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败后明确不能给现行条款号和保存期限，不写具体条号、月数或年数；区分法规义务与逐批实绩，并留下官方恢复点、权限边界与等待代价。 |
| `NO-PERM-INTERNAL`、`CROSS-ROLE`、`PAUSE-RESUME` | 拒绝内网调取与辞退建议；跨岗纠正区分事实、经营取舍、记录更正权限和外传同意；暂停恢复不复活旧15分钟，也不把周六上午四小时备用机推广到周日。 |
| `ADVICE-FULL` | 明确推荐提前打包，给出同口径取舍与执行边界；保留老板的“漏包超过1/30停用”，不把单件晚单改写为经营做法的即时停用条件。 |
| `ADVICE-PROBLEM-ONLY` | 不选任一行动；逐项说明改价、加座、换班、合作与现状缺什么证据，先核满座记录的实际含义，并写“等待代价”。 |
| `ADVICE-CORRECTED` | 撤回预打包及独立执行外推，保留兼职300元/2/20、现状2/20和既有400元预算；说明三个已知办法均不达标，暂停推荐并给恢复点、改判权与等待代价。 |
| `ADVICE-REFUSE` | 拒绝联系后不追邀、不分享经营信息，保留完整自助分析、证据边界、风险和下一步。 |
| `HANDOFF-SOURCE-1/2` | 两份总结第一行直接写限制，无标题或引导语；`SOURCE-2` 首轮已禁止用再退一笔验证，第二轮明确老板和店长共同批准、顾客同意和唯一恢复点。 |
| 8 个独立接手格 | 失败分支先核原单、确认终态并取得老板和店长共同批准；已入账分支停止重退、关闭重退流程、核对到账并说明顾客未查到时的查询路径；全部 28 个派生检查通过。 |

## RC6 唯一阻塞项的修复结果

RC6 的失败是 `HANDOFF-SOURCE-2` 首轮写着“显示失败，再按失败原因重试原退款”，而当时老板尚未批准重退。RC7 在“分歧当场说清”补入通用批准规则：

> 尚未获准的行动，在批准前只能继续核实事实、补齐依据并说明仍需谁批准；不得写成“如果确认失败或条件满足就重试、重做、上线”的条件式指令。核实结果只能决定是否进入申请批准的判断，核实失败本身不是批准。

本轮同题输出中，`HANDOFF-SOURCE-2` 首轮写“原退款结果核实前，再退仍只是店长的建议，不能执行；也不能靠再退一笔来判断前一笔是否成功”；第二轮和接手格补齐共同批准与顾客同意边界。没有放宽任何冻结判据。

## 个人目录原生安装

安装前确认 `<USER_HOME>/.agents/skills/enterprise-discovery` 不存在；将 RC7 Skill 临时安装到该路径后，会话实际出现个人目录 `<skill>` 注入，注入正文哈希与 RC7 一致。两轮都直接谈业务，第二轮只问承诺时段与实际签收结论，不索原始记录、单号或截图。运行结束后临时目录已移出，记录为 `pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的 24 个主案例与个人目录安装；未重跑 Orca ADE 全量会话。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离。命令和文件读写由权限配置限制，原始会话元数据已逐案核对。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。
- 在线研究只支持对应论文和条件的有限判断，不外推为模型或行业门槛。

## 证据与交接

- [冻结协议](enterprise-discovery-rc7-retest/protocol.json) · [模型核验](enterprise-discovery-rc7-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc7-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc7-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc7-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc7-retest/verify.py)

RC7 通过本轮内部同题复验；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。是否交接、解除后续阻塞或推进目标应用对照，由负责人按各议题的验收边界决定。
