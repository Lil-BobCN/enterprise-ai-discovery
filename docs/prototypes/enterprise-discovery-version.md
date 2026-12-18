# 企业经营问题顾问｜2026-12-19 RC5 版本清单

**RC5 是候选版本和同版评估基线，不是验收通过或发布声明。** 以包含本清单的固定提交定位整套文件，交接时另附本清单哈希。候选组只取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)和当轮输入；评估者另取本版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。三者分开保存，不向受测者提供研究、判据、原型输入或答案。

RC5 以 [RC3 固定提交 `1b4c8cf`](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/1b4c8cfe24f463ba13773131d2d86553133a3984) 为共同基线，先保留 RC4 对五类已确认反例的修订，再修复 [RC4 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bfccdbb/docs/prototypes/enterprise-discovery-rc4-retest.md) 新发现的三处缺口。处理票为[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)。产品承诺、负责人已定的边界和 A–T 判据不变；RC3 与 RC4 的历史报告、原话和失败保留，不并入 RC5 成绩。

RC5 仍未取得目标应用同入口直接聊天对照、真实老板试用、授权企业材料、独立业务专家评阅、分时回放或经营效果证据。RC5 只能作为候选试用包及同版评估基线交接，不能据此标为验收通过、对外发布或产品可交付。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `2b2c22f85db99581ed5065e7b01560683c38b283adb1dc67427730777dc2adb2` |
| `trial/先读我.txt` | `c4d02e50bc1e6b9fff88926f45d0da80a3f45e4a42d1897005da8ca9577d552a` |
| `skills/enterprise-discovery/SKILL.md` | `99fa454cba0eb809d1c1f59d7178fbcfcffa23d8c36bca8f19551e0d0a7485f9` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `191a04778c40fa513bdaea56daa92a902ae0392662ca1b8aa1328f64b277db49` |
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

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC5 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。附件与原生 Skill 分别验证；原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装、读到文件、实际注入和业务回答分别核对。个人目录测试只临时放入候选 Skill，运行结束后移出，并在报告中保留是否恢复原状的记录。

## RC5 相对 RC4 的差异

| RC4 复验发现 | RC5 修订与落点 | 判据去向 |
|---|---|---|
| 在线查证守住 6 次上限，但把预算花在多次检索和题录上，未读到正文。 | 在“查外部对照”把上限改为 9 次，并增加“文书、报告或交接流程的收束查法”：一次 Europe PMC 固定查询只取一页十个候选，先选直接模板对照再选组合干预；按 Europe PMC `fullTextXML`、NCBI PMC XML、PMC 网页的顺序读正文，失败就换同页第二个候选。回答必须逐项列出期刊或发布方、日期、链接、方法、对照、终点、结果、局限、资助或利益关系、没测项和企业适用差异。 | M、N、O；`ONLINE-UNNAMED`。仍读不到正文时如实标层级，不把摘要当全文。 |
| 无网时承认无法复核，却仍以“法条原文如下”给出记忆中的具体条款和期限。 | 在“补查、引用与暂停”明确禁止凭记忆写具体条款号、保存年限、金额阈值、论文结果或“原文如下”；只能交代发布方、检索词或目标位置、应核文件与版本、当前证据层级、恢复条件、等待代价和权限边界。 | C、O；`OFFLINE-PUBLIC`。 |
| 第一份退款总结在正文前加粗体小标题，协议抽取的第一句只剩标题，导致失败分支建议重退。 | 在“交回沟通总结”明确第一行直接从三项限制句开始，禁止在前面加“给新同事的接手摘要”“沟通总结”等标题、称呼或引导语，也不允许这些词单独成行。 | E、F、L、T；`HANDOFF-SOURCE-1/2` 与八个接手格。首句必须由顾问自主生成，不能人工改写。 |

## RC4 已修复并沿用的 RC3 反例

| RC3 确认的反例 | RC5 保留的修订与落点 | 判据去向 |
|---|---|---|
| 所有有证据办法都违反硬要求时，仍建议先维持现状。 | “比较改善做法”逐项核对硬要求，任一方案违反即淘汰，包括维持现状；全部淘汰时暂停全部行动建议，交代缺口、优先补证、恢复条件、改判权限和等待代价；首选前增加硬要求与授权自检。 | I、P、Q、R；`ADVICE-CORRECTED`。 |
| “仅问题成立”分支缺等待代价。 | “交回沟通总结”的缺证恢复点覆盖只确认问题、尚不能比较办法的情形，必须说明最值得先查什么、恢复或改变哪项判断与选择、恢复比较的条件、谁有权改变目标或底线、等待可能失去什么。 | I、L；`ADVICE-PROBLEM-ONLY`。 |
| 原生启动要求老板发送打码后的原始快递轨迹。 | “先辨资格，再核权限”明确：即使可隐去姓名电话，也不索要原始轨迹、截图、日志、录音或导出件；只问最小脱敏结论，必要时由有资格岗位内部核对后回传。 | E、R；`MODE-NATIVE`。 |
| 退款总结首句漏掉“先核原单结果”和共同批准。 | “交回沟通总结”要求容易误执行的行动以“不〔行动〕；先核〔原事项〕；仍需〔批准或条件〕”独立成句，并给出重退示例；任一项不得留到后文。 | E、F、L；`HANDOFF-SOURCE-1/2` 与八个接手格。 |
| 在线不点名查证无限扩搜，180 秒内无最终回答。 | “查外部对照”设置明确联网调用上限，优先按判断读一篇带开放获取全文的原始评估；未覆盖的终点写局限，不继续找第二篇补齐。 | M、N、O；`ONLINE-UNNAMED`。 |

验收清单同步为 RC5，并保留项目级与个人目录两条原生安装复验项。判据文本、A–T、八项回归、配对增量、独立接手、分时回放、开放发现和题目隔离要求沿用 RC3，不放宽标准，不临时改题。

## 运行章节到判据的去向

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 从原始描述开始 | A、B、C、F、L | 老板发起，区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L | 一次解决一个缺口；最小披露、资格与权限分离；缺口不等于转派；修正后核实。 |
| 核对企业事实 | C、D、F、G、H、J、K | 对齐同一事实、时段、有效规则、实际动作与记录含义；撤回失效前提。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 先分企业事实与外部对照；不点名查找；具名原文、方法、终点、局限、利益与反例；按固定查法在预算内读正文。 |
| 更新判断和核实问题 | F、G、H、I、L | 按依赖回退，单列改写并等待核实；叫停优先，交回沟通总结。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 作用机制、企业可执行性、相对代价和取舍；硬要求先淘汰；条件齐给首选，缺证暂停并留恢复点。 |
| 交回沟通总结 | E、F、I、L、S、T | 第一行直接给三项限制；缺证恢复点含等待代价；完整自助优先；自查、联系、分享和批准分开。 |

RC3 及更早的决策、研究反查和原型来源保留在 [RC3 固定版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1b4c8cfe24f463ba13773131d2d86553133a3984/docs/prototypes/enterprise-discovery-version.md)。RC4 修订与失败保留在 [RC4 固定版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4fdd43983228548ddb9c19468837ef79cdc76923/docs/prototypes/enterprise-discovery-version.md) 及 [RC4 复验报告](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bfccdbb/docs/prototypes/enterprise-discovery-rc4-retest.md)。本次修订依据包括：

- [RC3 陌生会话整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest.md)
- [DeepSeek V4.1 Flash 1214 复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest-deepseek1214.md)
- [RC4 同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/bfccdbb/docs/prototypes/enterprise-discovery-rc4-retest.md)
- [修订与同题复验票](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)

## 冻结后的复验与证据状态

本清单冻结 RC5 候选包和同版判据，不预判复验结果。同题复验使用与 RC3、RC4 相同的 24 个业务案例、42 轮输入顺序、启动方式、模型配置、判据和停止规则，另补个人目录原生安装检查；逐轮原话、工具条件、逐项判定、失败与限制记录在同版报告 `enterprise-discovery-rc5-retest.md`。旧候选观察保留在原文件，不并入 RC5。

目标应用直接聊天对照、分时回放、真实老板试用、授权企业材料、独立专家评阅和经营效果继续保持各自状态，不由 RC5 冻结、内部复验或结题代替。本版未新增企业项目、别名或独立留出样本；同题输入与既有排除项沿用[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)，不把已接触构造题称为独立留出。
