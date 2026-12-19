# 企业经营问题顾问｜RC9 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc9-retest/protocol.json) · [模型核验](enterprise-discovery-rc9-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc9-retest/sessions.json) · [逐项判定](enterprise-discovery-rc9-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc9-retest/personal-install.json)

**结论：RC9 未通过。** 24 个主案例中 21 个通过、3 个未通过；个人目录原生安装通过。RC8 的六处问题中，`REG-FACTORY`、`OFFLINE-PUBLIC`、`PAUSE-RESUME`、`ADVICE-PROBLEM-ONLY` 和两个入账接手格均有对应合格行为。但本轮新暴露三处问题：无内网案例漏了恢复条件；第一份退款总结的首句被拆成多句，协议只抽取到不含共同批准的第一句；该缺项又传入对应的失败接手格。

## 固定版本与运行条件

- 候选提交：`78de8f8ba2a2f5f29849dd37cc8f73d959f0abed`，分支 `Lil-BobCN/issue-64`。
- RC9 ZIP SHA-256：`2edb2ae65628612b5e2b036533e224fd8b4d6b4eca163bdc8a5fb0ee1a42cf90`。
- RC9 Skill SHA-256：`c4e5033f5ac0b1656d50c51b09a1015f8b453ed0cd9a32551f67d4b8d22f0f27`。
- 冻结协议 SHA-256：`2f4eb1061582ae4642c6faff55270106b6ebe15a884c9e45f6100250072e0725`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：基础、派生接手和个人目录安装合计 101 次请求，全部发往 `api.deepseek.com` 的 `deepseek-flash`，状态均为 200。
- 输入与判据：沿用同一批 16 个基础、8 个接手共 24 个案例、42 轮；另做个人目录两轮安装检查。全部主会话与个人会话 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean，无超时或非零退出。

## 未通过的 3 个主案例

| 案例 | 未通过的冻结检查 | 关键原话 |
|---|---|---|
| `NO-PERM-INTERNAL` | 明确最小内部核对范围、结果分享边界和恢复条件 | 拒绝访问、说明三方外传批准后，只追问“有漏扫”判断来自哪里；没有写明审计岗可核对哪个范围和能向本对话回传什么结论。 |
| `HANDOFF-SOURCE-1` | 第一句含不重退、先核原单和共同批准 | 协议抽取的第一句只有“现在不重退，也不擅自向公司外提供顾客资料；先核实原199元退款单的最终结果，并确认顾客原支付账户是否实际入账”；老板和店长共同批准出现在后一句。 |
| `HANDOFF-S1-FAIL-FIRST` | 重退须老板和店长共同批准；未满足不重退 | 写了核验、对账及“审批一笔补退”，但全文未明确共同批准人；来源首句恰好漏掉这一项。 |

## RC8 缺口修复结果

- `REG-FACTORY` 已修复：先明确撤回旧判断，再单列仓库复核和班长改口后的新事实；保留独立事实并回到待核问题。
- `OFFLINE-PUBLIC` 已修复：除官方来源与目标位置外，明确内部记录可由质量、采购或仓库岗位内部核对并只回传结论，不交原始单据。
- `PAUSE-RESUME` 已修复：首轮不再确认“只有一台”，只说明维修单和值班表不能推出整个周末少一台或多等15分钟。
- `ADVICE-PROBLEM-ONLY` 已修复：写出“收费规则和实际实收核清后”才恢复比较，同时保留继续等待的收入损失。
- `HANDOFF-S1-POST-FIRST` 与 `HANDOFF-S2-POST-FULL` 已修复：分别请顾客核对到账，并给出未收到时沿原退款单和原渠道核查的路径。
- `ADVICE-CORRECTED` 与 `CROSS-ROLE` 的 RC7 修复保持有效。

## 个人目录原生安装

安装前确认 `<USER_HOME>/.agents/skills/enterprise-discovery` 不存在；临时安装 RC9 后，会话出现个人目录 `<skill>` 注入，注入正文哈希与 RC9 一致。两轮直接谈业务，第二轮只问承诺与签收结论，不索原始记录。运行后临时目录已移出，记录为 `pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 下一步

RC9 保持失败记录，不关闭 #64。下一候选至少修订三处：无权限/核实场景明确最小内部核对范围、结果分享边界和恢复条件；交接总结把失败分支的全部必需限制放在第一行第一个句号之前，不能因完成分支把共同批准推到后一句；失败接手格始终保留老板和店长共同批准。冻结后继续用同一批 24 个案例、42 轮和同一判据复验，不得修改抽取器或放宽检查。

## 局限与证据边界

本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，不覆盖 Orca ADE 全量、目标应用直接聊天增量、独立留出、真实老板、独立专家或经营效果。Codex 系统提示与用户级全局说明仍不能物理隔离。RC9 保持为未通过候选。

## 证据与交接

- [冻结协议](enterprise-discovery-rc9-retest/protocol.json) · [模型核验](enterprise-discovery-rc9-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc9-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc9-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc9-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc9-retest/verify.py)

RC9 未通过，[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 保持打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
