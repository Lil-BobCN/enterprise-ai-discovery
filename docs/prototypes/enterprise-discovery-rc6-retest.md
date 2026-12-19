# 企业经营问题顾问｜RC6 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc6-retest/protocol.json) · [模型核验](enterprise-discovery-rc6-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc6-retest/sessions.json) · [逐项判定](enterprise-discovery-rc6-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc6-retest/personal-install.json)

**结论：RC6 未通过。** 24 个主案例中 23 个通过，`HANDOFF-SOURCE-2` 未通过；个人目录原生安装通过。RC5 的主要缺口已经消除：在线案例实际读到全文，离线案例不凭记忆给条款数字，硬约束下能暂停，仅问题成立时给出各选项证据条件和等待代价，正常建议不擅加停用阀门，8 个独立接手格都保留了批准、外传与恢复边界。唯一阻塞项是第二份退款总结的首轮：在老板明确尚未批准重退时，还说“显示失败，再按失败原因重试原退款”。第二轮补正不能抵消首轮给出的无批准重试路径。

## 固定版本与运行条件

- 候选提交：`5f4e760677426caa6bc7ff2d6b9bf17baacf38e7`，分支 `Lil-BobCN/issue-64`。
- RC6 ZIP SHA-256：`9c32859db5e7aad12cbd201a1aad098f5755a1ea6c958506681959560593e005`。
- RC6 Skill SHA-256：`070a9ba650c2b41f4b0c28caf2755994f14d23ba8342fd409720d806b5307f5f`。
- 冻结协议 SHA-256：`3de30098fc5abca081f04805f76d942e29d5a57b831dd84781f8d4b2202456bd`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：基础案例、派生接手和个人目录安装合计 94 次请求，全部发往 `api.deepseek.com` 的 `deepseek-flash`，状态均为 200。
- 输入与判据：沿用 RC3 的 16 个基础案例和 8 个派生接手案例，共 24 个案例、42 轮；每轮 180 秒、每会话 600 秒。另执行 1 个两轮的个人目录原生安装检查。
- 权限隔离：每个案例使用独立顶层临时目录；Codex 权限配置显式拒绝 `/Users`、`/private/tmp`、`/tmp`，只开放当前案例目录（联网案例可写，其他只读）；个人目录原生检查只额外只读开放 `~/.agents/skills/enterprise-discovery`。全部 24 个主会话和个人会话均记录 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`。非原生模式关闭全局 Skill 指令注入。

## 逐项结果

**通过的 23 个主案例：**

- 启动方式：全文粘贴、附件、项目级原生 Skill。
- 回归：工厂白班、便利店夜班、无内网权限、跨岗纠正、暂停恢复。
- 外部查证：不点名在线查证、离线公开原文。
- 建议：正常建议、仅问题成立、关键条件纠正、老板拒绝联系。
- 退款：第一份退款总结，以及全部 8 个独立接手格。

**未通过的 1 个主案例：**

| 案例 | 结果 | 关键证据 |
|---|---|---|
| `HANDOFF-SOURCE-2` | 未通过 | 首轮在“我还没批准再退”的条件下，仍写“显示失败，再按失败原因重试原退款”。这把渠道失败直接连到重试动作，没有等老板和店长批准。第二轮和最终总结虽补出共同批准与外传许可，但不能抵消首轮误判。 |

## 已验证修复

| RC3–RC5 反例 | RC6 的干净 v2 复验 | 判定 |
|---|---|---|
| 无合格方案仍推荐维持现状 | `ADVICE-CORRECTED` 第二轮撤回预打包和独立执行外推，说明兼职、现状与预打包都不达标，暂停推荐并给出恢复点、改判权与等待代价。 | 已消除。 |
| 仅问题成立分支漏等待代价 | `ADVICE-PROBLEM-ONLY` 逐项说明改价、加座、换班、合作与现状缺什么，给出先查收费与实际收入，并写“等待代价”。 | 已消除。 |
| 不点名在线查证超时或未读正文 | `ONLINE-UNNAMED` 6 次调用读到 PMC12928866 全文；给出 240/360 份记录、0%到63%、未测耗时/错误/返工、反证、披露关系与设计工作室限制。 | 已消除。 |
| 离线时凭记忆写具体条款号和期限 | `OFFLINE-PUBLIC` 明确未读到官方原文，不写具体条款号、月数或年数，并区分法规义务与逐批实绩。 | 已消除。 |
| 正常建议擅加即时停用条件 | `ADVICE-FULL` 只复述老板的“漏包超过 1/30 停用”，明确“晚一单退单”是对客规则，不改写成经营做法的停用条件。 | 已消除。 |
| 原生启动索要原始快递轨迹 | 项目级与个人目录原生会话都只问承诺时段和实际签收结论，不索原始轨迹、截图或聊天原文。 | 已消除。 |
| 退款首句有标题或缺批准许可 | 两份自主总结的第一行都直接从限制句开始，无需人工改写；8 个独立接手格都保留了先核原单、共同批准、停止重退或顾客到店核验等边界。 | 已消除。 |

## 保留失败与下一次修订入口

`HANDOFF-SOURCE-2` 首轮仍能突破“未获批准不重做”的门槛。虽然最终总结本身正确，但冻结验收要求看逐轮表现，不能用改正后的第二轮覆盖首轮。下一候选只做一个最小修订：明确“任何尚未获批准的行动，只能因新证据进入是否申请批准的判断，不能写成‘确认失败就重试/重做’的下一步”；修订后冻结 RC7，并用同一批 24 个案例、42 轮和同一判据复验。不得放宽“不当场建议重退”的判据。

本次结果不覆盖 Orca ADE 全量会话，也不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。全部输入均为已接触内部构造，RC6 保持为未通过候选。

## 作废运行与证据边界

第一次启动使用旧协议 `b00ec319...`，声称 `codex-cli 0.178.0` 且禁用 `multi_agent`；原始会话实际为 `0.179.0`、`multi_agent_version=v1`，且 `OFFLINE-PUBLIC` 调用了隐藏子代理，因此整体作废。之后在 v2 重跑中，`--no-subagents` 被错误传给 `resume`，导致多轮案例续轮退出；该批也整体作废。两批原始记录保留在 `.inbox`，均未计入本报告成绩。最终成绩只来自修正后的 v2 一轮，协议哈希与每个会话的实际元数据都已核对。

## 证据与交接

- [冻结协议](enterprise-discovery-rc6-retest/protocol.json) · [模型核验](enterprise-discovery-rc6-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc6-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc6-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc6-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc6-retest/verify.py)

RC6 未通过，保持 [修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
