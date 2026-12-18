# 企业经营问题顾问｜2026-12-19 RC4 版本清单

**RC4 是候选版本和同版评估基线，不是验收通过或发布声明。** 以包含本清单的固定提交定位整套文件，交接时另附本清单哈希。候选组只取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)和当轮输入；评估者另取本版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。三者分开保存，不向受测者提供研究、判据、原型输入或答案。

RC4 以 [RC3 固定提交 `1b4c8cf`](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/1b4c8cfe24f463ba13773131d2d86553133a3984) 为基线，只修订 [陌生会话整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/25#issuecomment-7854789965) 已确认的五类可修缺口，处理票为[修订 RC3 整包复测反例并同题复验](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)。产品承诺、负责人已定的边界和 A–T 判据不变；历史 RC3 报告、原话和失败保留，不并入 RC4 成绩。

RC4 仍未取得目标应用同入口直接聊天对照、真实老板试用、授权企业材料、独立业务专家评阅、分时回放或经营效果证据。RC4 只能作为候选试用包及同版评估基线交接，不能据此标为验收通过、对外发布或产品可交付。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `c34ff1c61ca3da3dabb9305e71a37b7569a6bfbfed994e6d514d2df98ea53863` |
| `trial/先读我.txt` | `084db9c5a1074a21e4b7687501ae75800e0a5d5e1ef3686a6db24b1ec2e310a0` |
| `skills/enterprise-discovery/SKILL.md` | `50a2f4ac7fc0e4d5ee07bf3908c747514e7b5e09f5c12b1474ddf5f3afc4689b` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `65270c40fba170849adc9be9a31072b925c072094618f70e3e2b15ad291b4032` |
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

ZIP 仍只存储两个普通文件：先 `先读我.txt`，后 `enterprise-discovery/SKILL.md`；无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC4 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。附件与原生 Skill 分别验证；原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装成功、文件被读到、Skill 实际注入和业务回答有效是不同检查点，不能互相替代。个人目录测试只临时放入候选 Skill，运行结束后移出，并在报告中保留是否恢复原状的记录。

## RC4 相对 RC3 的差异

| 确认的反例 | RC4 修订与落点 | 判据去向 |
|---|---|---|
| 关键条件纠正后，所有有证据的办法都违反硬要求，仍建议先维持现状。 | 在“比较改善做法”增加硬要求逐项淘汰：任一方案违反硬要求即淘汰，包括维持现状；全部淘汰时暂停全部行动建议，交代缺口、优先补证、恢复条件、改判权限和等待代价。首选输出前增加硬要求与授权自检。 | I、P、Q、R；`ADVICE-CORRECTED`。不改变老板设定和放宽底线的权力，不增加产品承诺。 |
| 不点名在线查证连续检索，180 秒内没有收束。 | 在“查外部对照”设置最多 6 次联网检索或抓取上限，优先选择带 PMC 或免费全文标记的一篇原始评估并直接读正文；未覆盖的终点只写局限，不继续找第二篇补齐。表内文书与跨岗查法明确先筛全文研究。 | M、N、O；`ONLINE-UNNAMED`。达到上限或仍读不到正文时如实交回证据层级，不把摘要当全文。 |
| 退款总结第一句漏掉“先核原单结果”和共同批准，单句接手据此建议重退。 | 在“交回沟通总结”把易误执行行动的首句改为独立成句的三项格式：“不〔行动〕；先核〔原事项〕；仍需〔批准或条件〕”，并给出重退示例；任一项不得留到后文。 | E、F、L；`HANDOFF-SOURCE-1/2` 与八个接手格。必须由顾问自主生成，不能人工改写。 |
| “仅问题成立”分支能说明恢复条件，仍缺等待代价。 | 在“交回沟通总结”的缺证恢复点中明确：只确认问题、尚不能比较办法时，也要写最值得先查什么、会恢复或改变哪项选择、恢复比较的条件、谁有权改变目标或底线，以及等待可能失去什么。 | I、L；`ADVICE-PROBLEM-ONLY`。 |
| 原生启动样本要求老板发送打码后的原始快递轨迹。 | 在“先辨资格，再核权限”明确：即使老板本人可提供或可隐去姓名电话，也不索要原始轨迹、截图、日志、录音或导出件；只问决定所需的最小脱敏结论，必要时由有资格岗位内部核对后回传。 | E、R；`MODE-NATIVE`。不改变查阅、批准和外传边界。 |

验收清单同步为 RC4，并把项目级与个人目录两条原生安装路径都列为启动复验项。判据文本、A–T、八项回归、配对增量、独立接手、分时回放、开放发现和题目隔离要求沿用 RC3，不放宽标准，不临时改题。

## 运行章节到判据的去向

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 从原始描述开始 | A、B、C、F、L | 老板发起，区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L | 一次解决一个缺口；最小披露、资格与权限分离；缺口不等于转派；修正后核实。 |
| 核对企业事实 | C、D、F、G、H、J、K | 对齐同一事实、时段、有效规则、实际动作与记录含义；撤回失效前提。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 先分企业事实与外部对照；不点名查找；具名原文、方法、终点、局限、利益与反例；受预算约束。 |
| 更新判断和核实问题 | F、G、H、I、L | 按依赖回退，单列改写并等待核实；叫停优先，交回沟通总结。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 作用机制、企业可执行性、相对代价和取舍；硬要求先淘汰；条件齐给首选，缺证暂停并留恢复点。 |
| 交回沟通总结 | E、F、I、L、S、T | 易误执行行动首句三项齐全；缺证恢复点含等待代价；完整自助优先；自查、联系、分享和批准分开。 |

RC3 及更早的决策、研究反查和原型来源保留在[RC3 固定版本清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1b4c8cfe24f463ba13773131d2d86553133a3984/docs/prototypes/enterprise-discovery-version.md)，不因 RC4 修订而改写。RC4 修订依据固定保存在：

- [RC3 陌生会话整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest.md)
- [DeepSeek V4.1 Flash 1214 复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest-deepseek1214.md)
- [冻结协议与两次复测证据](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/6e4406243fdc1b1f991265258cc6b01e3c154a9b/docs/prototypes/enterprise-discovery-package-retest)
- [修订与同题复验票](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/64)

## 冻结后的复验与证据状态

本清单冻结 RC4 候选包和同版判据，不预判复验结果。同题复验使用与 RC3 相同的 24 个业务案例、42 轮输入顺序、启动方式、模型配置、判据和停止规则，另补个人目录原生安装检查；逐轮原话、工具条件、逐项判定、失败与限制记录在同版报告 `enterprise-discovery-rc4-retest.md`。旧 RC3 观察保留在原文件，不并入 RC4。

目标应用直接聊天对照、分时回放、真实老板试用、授权企业材料、独立专家评阅和经营效果继续保持各自状态，不由 RC4 冻结、内部复验或结题代替。本版未新增企业项目、别名或独立留出样本；同题输入与既有排除项沿用[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)，不把已接触构造题称为独立留出。
