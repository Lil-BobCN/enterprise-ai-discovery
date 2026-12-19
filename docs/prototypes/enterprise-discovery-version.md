# 企业经营问题顾问｜2026-12-19 RC16 版本清单

**RC16 供内部复验，尚未通过交付审查。** 同一提交冻结试用包、启动说明、Skill、本清单和[验收清单](enterprise-discovery-acceptance.md)。本清单自身的指纹另存于运行协议中。

## 修订范围

[修订票 #65](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/65)沿用 [RC15 固定包](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/6e8e950ab226af5fe303b2fa0fb7f8cd96867d70/trial) 的完整单文件结构。[原版复验](enterprise-discovery-rc15-retest.md)未通过。[规则比较和负责人决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/67#issuecomment-7866257891)保留了原版作为起点，两份样稿均未整版采用。旧版来源和原判见 [RC15 版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e8e950ab226af5fe303b2fa0fb7f8cd96867d70/docs/prototypes/enterprise-discovery-version.md)。

- 采购先分清任务、本人操作要求、计费与可调配量。缺规则时保留不增购的可能。按并发计费且允许轮用才查峰值。只核数量时不要求提供既往损失。
- 根据既定规则重算后停下。改写问题解释则当轮请知情人核实范围、依据和新陈述，先等回答。
- 事实与权限按人和动作分别核对。纠正后保留未变的对照和约束。不把许可写成已执行，不为未说明的行动指定批准人或叫停人。

沿用原验收清单，只同步版本号。按 [v2 原题](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a0e7905794cdcfc0411473a2b7db336ba6efa07/docs/prototypes/advisor-gate-inputs-v2.md)、[另版固定披露](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/rubric.md)和受影响整包能力分开复查。前轮误判不以末轮正确抵消。独立新题、真实使用、专家评阅和交付审查另计。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `ff10a63b9dbba502a5fbd1106ea3e8a2a6745ed6db9e410173e21f41776d65e6` |
| `trial/先读我.txt` | `472179b99b01d04827312f1849187029a15b6e00f3641a129424191270d10403` |
| `skills/enterprise-discovery/SKILL.md` | `42fbdf93c720515454760c9526eba92d986578e4921f8a7c95a55e698e87ab85` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `1d217be6df3e16376c35270dcbf95fb0884acbb91a9a0e5fd74ad259b2175056` |
| `docs/prototypes/enterprise-discovery-version.md` | 不在自身列哈希；由固定提交标识 |

```sh
set -eu
shasum -a 256 trial/企业经营问题顾问-试用版.zip trial/先读我.txt skills/enterprise-discovery/SKILL.md docs/prototypes/enterprise-discovery-acceptance.md
python3 -m zipfile -t trial/企业经营问题顾问-试用版.zip
python3 -m zipfile -l trial/企业经营问题顾问-试用版.zip
tmp=$(mktemp -d)
python3 -m zipfile -e trial/企业经营问题顾问-试用版.zip "$tmp"
cmp "$tmp/先读我.txt" trial/先读我.txt
cmp "$tmp/enterprise-discovery/SKILL.md" skills/enterprise-discovery/SKILL.md
```

## 包结构与启动方式

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC16 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。附件与原生 Skill 分别验证；原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装、读到文件、实际注入和业务回答分别核对。个人目录测试只临时放入候选 Skill，运行前确认同名目录不存在，运行结束后移出并记录恢复状态。

## 运行章节到判据的去向

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 运行开头 | A、E、O | 老板发起；只使用当前对话、本次提供或获准材料，不搜索本机其他目录和旧版本。 |
| 从原始描述开始 | A、B、C、F、L | 区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 只问会改变这次决定的事 | A、B、C、G、H、I、P、Q | 核实必需用量、计费和可分配量再定案。已有充分依据就停止，证据更正后重算。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L、R | 一次一个缺口；核对与修改权限分开；外传未批不等于内部核对未获准；无权时给最小内部核对范围、回传结论和恢复条件；批准前不写条件式重做。 |
| 核对企业事实 | C、D、F、G、H、J、K | 老板口述的台数、耗时和是否发生只记为陈述；对齐事实、时段、有效规则与记录含义。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 固定查询与正文入口、最多 9 次联网；无网不凭记忆列具体条文；只写隔离目录。 |
| 更新判断和核实问题 | F、G、H、I、L | 先列被撤回旧判断，再列新事实或待核改写；仍算不出旧估计时撤回旧总量或旧数值；保留未受影响的预算、硬要求和其他办法实绩；叫停优先。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 暂停时固定写齐候选缺证、最优先核实项、恢复条件与等待代价；多候选时逐项写清什么结果恢复或淘汰哪项；等待代价写具体选择、窗口或收入；师傅代做或带做须有独立实绩并计入全部费用；不擅改停用条件。 |
| 交回沟通总结 | E、F、I、L、S、T | 有等待核原事项时，第一行只写一个完整句，第一个句号前含不行动、先核原项、完成分支与接收确认、共同批准和外传许可；未来改善建议不虚构原单；对外话术只写当前已核实事实和已实际开始的进度；交接使用明确角色；缺证留恢复点和等待代价。 |
| 每轮发出前只留当前该做的事 | B、E、F、G、H、I、P、Q、R | 叫停收束，改写交回核实，已核规则直接重算。 |
