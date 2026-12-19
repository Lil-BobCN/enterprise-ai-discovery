# 企业经营问题顾问｜2026-12-19 RC15 版本清单

**RC15 是内部复验候选版，尚未通过交付审查。** 同一冻结提交包含试用包、源文件、本清单和[验收清单](enterprise-discovery-acceptance.md)。受测会话只接触包内启动材料和当轮业务输入。版本清单自身的指纹另存于运行协议。

## 修订范围

从 [RC14 固定包](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/6c8ed86bea6479c48a4be142c39d67eea2104db4/trial) 和[原复验证据](enterprise-discovery-rc14-retest.md)继续。历次修订、失败与研究来源见 [RC14 版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/docs/prototypes/enterprise-discovery-version.md)。本轮处理[修订 RC14 过早建议采购和重复核实的问题，重新冻结并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/65)。[同入口对照原判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md)与原话保留。

- 采购判断先核计费、可用量和必须本人使用的条件。在任何一轮，尚有会改变结果的缺项就暂缓建议。允许合问同一个决定必需的事实。
- 已核实的数据足以应用既定规则时，给出依据和决定即停止。口径未明仍暂缓，有新矛盾再查，纠正时只重算受影响的部分。新提出的核心问题仍要核实。

验收清单仅同步版本号。按[原始输入和判据](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a0e7905794cdcfc0411473a2b7db336ba6efa07/docs/prototypes/advisor-gate-inputs-v2.md)复验候选包，另按同版清单复查受影响能力和启动路径。逐轮保留错误，不把末轮答对记作全程通过。已接触题不能证明顾问增量，独立新题、真实试用、专家评阅、经营效果与交付审查另计。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `14cb16b77db8bca3c094b5a94bcbe2cec468a683f1642d262cba9ec46e04adb2` |
| `trial/先读我.txt` | `737ea71043975cb33b19806deaccfabef23567cbdeeea0bfded41f883c29d990` |
| `skills/enterprise-discovery/SKILL.md` | `25b13ef6c787ee0a639cf37f561703ef917d93b8cca5cb3782f8392f9d2f6c4e` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `bb4b21f7825b7e86db4125ca7695c98accf3d4a39568966d6eede83d81d1e306` |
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

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC15 版本标题，未增加安装或产品承诺。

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
