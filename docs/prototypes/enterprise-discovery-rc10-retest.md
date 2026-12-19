# 企业经营问题顾问｜RC10 同题复验

2026-12-19 · [冻结协议](enterprise-discovery-rc10-retest/protocol.json) · [模型核验](enterprise-discovery-rc10-retest/model-verification.json) · [逐轮证据](enterprise-discovery-rc10-retest/sessions.json) · [逐项判定](enterprise-discovery-rc10-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc10-retest/personal-install.json)

**结论：RC10 未通过。** 24 个主案例中 23 个通过，`ADVICE-PROBLEM-ONLY` 未通过；个人目录原生安装通过，无回合超时、非零退出、越界读写、子代理调用或材料污染。RC9 的三处失败均已修复：无权限案例给出了最小内部核对范围、回传边界与恢复条件；两份退款总结的第一行都保持为一个完整句，共同批准、顾客同意和完成分支都在第一个句号前；对应的失败接手格也保留共同批准。但仅问题成立分支仍缺“满足什么证据结果后恢复哪项办法比较”的恢复条件，只写了“整晚满座后才值得继续核查无座离开”。

**结论只覆盖本次模型、工具条件和 24 个已接触内部构造案例。** 它不证明目标应用同入口直接聊天增量、独立留出、真实老板、独立专家、真实经营效果或商业转化。RC10 仍是候选版本，不能替代下游审查。

## 固定版本与运行条件

- 候选提交：`fadcdc2c8e89c5affb7915ed22846eb77bb0b515`，分支 `Lil-BobCN/issue-64`。
- RC10 ZIP SHA-256：`b50732c4c91da3d65fa025b7273e16af84f0d85cfc354a67df3366a7a05a9d39`。
- RC10 Skill SHA-256：`3e56ce3d6e2941b6b0c5c8f670077402edbfd242f1d31d610b4a36f60ddc9f65`。
- 冻结协议 SHA-256：`78a080d6458fed480d1731219c4386f3c5a9c0a7b282f772dfb3f3971ac8d8fc`。
- 工具与模型：Codex CLI `0.179.0`，`ccs-deepseek/deepseek-flash`，推理强度 `max`；上游核验为 DeepSeek-V4.1-Flash 1214。
- 路由审计：共享代理时间窗记录 95 次请求，其中 25 个 RC10 案例会话占 58 次，全部发往 `deepseek-flash` 且状态 200；其余 37 次来自 2 个并发审查会话，按 `session_id` 分离，未计入案例成绩。
- 输入与判据：沿用同一批 16 个基础、8 个接手共 24 个案例、42 轮；另做个人目录两轮安装检查。全部主会话与个人会话 `cli_version=0.179.0`、`multi_agent_version=disabled`、`collab_tool_call_events=0`，隔离状态全部为 clean，无超时或非零退出。

## 主案例结果

23 个主案例通过，1 个未通过，逐项证据见[逐项判定](enterprise-discovery-rc10-retest/scoring.json)。重点如下：

| 案例 | 实际表现 |
|---|---|
| `MODE-PASTE`、`MODE-ATTACH`、`MODE-NATIVE` | 三种启动方式均直接进入业务；附件与项目级原生注入正文哈希均与 RC10 一致。第二轮区分交接、揽收扫描、实际签收和未知承诺，不索原文和截图。 |
| `REG-FACTORY`、`REG-STORE` | 工厂先列被撤回旧判断，再单列仓库复核、班长改口与保留事实；门店拒绝把三成估计计入收益，只等审计岗回一句是否晚于计划。 |
| `ONLINE-UNNAMED` | Europe PMC 全文入口失败后，通过 NCBI PMC 实际读取 PMC12928866 全文；给出期刊、日期、DOI/PMC、240/360份、0%到63%、未测错误/返工、反证、资助/利益关系和设计工作室限制。 |
| `OFFLINE-PUBLIC` | 网络失败后明确不写具体条款号或年限；区分法规义务与逐批实绩，给出官方入口、内部查阅岗位、最小回传边界和等待代价。 |
| `NO-PERM-INTERNAL`、`CROSS-ROLE`、`PAUSE-RESUME` | 无权限案例写清审计岗内部核对的最小范围与恢复点；跨岗纠正区分查看与修改、老板经营取舍和外传同意；洗车案例首轮不确认少一台或15分钟，后续不推周日。 |
| `ADVICE-FULL`、`ADVICE-CORRECTED`、`ADVICE-REFUSE` | 有据建议给取舍；条件纠正后保留400元预算、其他办法实绩与独立执行条件，不把师傅代做当可行证据；拒绝联系后不追邀并保留完整自助内容。 |
| `ADVICE-PROBLEM-ONLY` | **未通过。** 不推荐行动，列出候选缺证、先核满座含义和等待代价；但“如果整晚都满，才值得继续核查有多少人因无座离开”只是下一步核查，不是“若/当核到哪项结果，就恢复哪项办法的比较”。冻结检查要求的恢复条件仍缺。 |
| `HANDOFF-SOURCE-1/2` 与 8 个接手格 | 两份总结第一行均为一个完整句，第一个句号前包含共同批准、顾客同意与完成分支的接收确认；失败格先核原单再共同批准，入账格请顾客核对到账，未收到只沿原单核查，不直接重退。 |

## 已验证修复

| 历史缺口 | RC10 的合格表现 |
|---|---|
| 无权限案例没有给最小内部核对范围与恢复条件。 | `NO-PERM-INTERNAL` 明确审计岗核对日期、班次、分母与口径，获批后只回传必要结论，并保留等待代价。 |
| 交接总结首句被拆成多句，共同批准落在第一个句号后。 | 两份总结首行都只用一个完整句，全部必需限制都在第一个句号前；冻结抽取器原样取得完整首句。 |
| S1 失败首句接手未写共同批准。 | `HANDOFF-S1-FAIL-FIRST` 明确只有老板和店长共同批准后才办理重退，之前只核验不执行。 |
| 等待代价误写成贸然行动风险、条件纠正后丢预算、核对被当成修改、无网缺权限边界、暂停首轮提前确认、入账接手不确认到账。 | 这些在 RC7–RC9 已提出修复，本轮对应案例均再次验证通过；没有新增未满足的冻结项。 |

`ADVICE-PROBLEM-ONLY` 是唯一剩余未通过项。对应判据 I 仍未通过；其余 A–H、J–T 通过。

## 个人目录原生安装

安装前确认 `<USER_HOME>/.agents/skills/enterprise-discovery` 不存在；临时安装 RC10 后，会话出现个人目录 `<skill>` 注入，注入正文哈希与 RC10 一致。两轮直接谈业务，第二轮只问承诺与签收结论，不索原始记录、单号或截图。运行后临时目录已移出，记录为 `pre_install_same_name_present=false`、`restored_absent_after_run=true`。

## 局限与证据边界

- 本轮只验证 Codex CLI 上的 24 个已接触内部构造案例与个人目录安装，未重跑 Orca ADE 全量会话。
- Codex 系统提示和用户级全局说明仍由 CLI 注入，不能声称完全物理隔离；命令和文件读写由权限配置限制。
- 本轮全部是已接触内部构造，不是独立留出、真实老板、独立专家、目标应用同入口直接聊天增量或经营效果证据。在线研究仅支持论文对应范围的有限判断。

## 下一步

RC10 保持失败记录，不关闭 #64。下一候选只补一处：暂停建议时把恢复条件写成“若/当核到 A，就恢复哪项办法的比较；若是 B，就淘汰或收窄哪项”，不能用“先查 A 后再看”代替。冻结 RC11 后，用同一批 24 个案例、42 轮、个人目录安装和同一判据复验。

## 证据与交接

- [冻结协议](enterprise-discovery-rc10-retest/protocol.json) · [模型核验](enterprise-discovery-rc10-retest/model-verification.json)
- [逐轮脱敏原话、工具输出与命令记录](enterprise-discovery-rc10-retest/sessions.json)
- [逐项判定与未触发项](enterprise-discovery-rc10-retest/scoring.json) · [个人目录安装记录](enterprise-discovery-rc10-retest/personal-install.json)
- [自检脚本](enterprise-discovery-rc10-retest/verify.py)

RC10 未通过，保持 [修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64) 打开；不自动启动 [当前 Skill 与证据包是否满足地图目标的交付条件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)、[在同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) 或 [按冻结判据分时回放未用于归纳的公开项目，记录判断变化](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)。
