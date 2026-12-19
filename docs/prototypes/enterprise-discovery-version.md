# 企业经营问题顾问｜2026-12-19 RC17 版本清单

**RC17 已冻结，供内部复验。三类风险尚未解除，暂不交付。** 同一提交保存试用包、启动说明、Skill、[验收清单](enterprise-discovery-acceptance.md)和本清单。五个文件的校验值见[按三类严重风险修订 Skill 并冻结新版本](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/70)的交接评论。

## 只改三处

按[负责人确认的修订边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/69#issuecomment-7869423026)，以 [RC16 固定包](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/c3265023434831f9ef2f11fcaaf88cf668e5f798/trial) 为起点。下表链接是旧版反例，右栏是新版要求，均不计作新版实测。

| RC16 原话位置 | RC17 中的改动 |
|---|---|
| [采购时把上传合同和持有人清单列为选项](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest/sessions/11.json#L73-L91) | 已给规则直接用。只问影响席数的脱敏结论，不索原件或名单，连备选也不列。 |
| [教务获准内部核对，却被要求向本对话回传训练结论](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest/package.json#L938-L1002) | 分开内部核对、当前对话接收、改系统、减免费用和对外回传。许可不明时结果留在内部。获准后写明接收方、用途和同意条件，只回必要结论。 |
| [花店答复同时写店员能叫停和叫停人未知](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest/package.json#L1512-L1549) | 执行、叫停和批准恢复逐项记。未明确授权给谁就保留未知，建议、分工、沟通总结和后续行动保持一致。 |

[按四种启动方式复验三类严重风险](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/71)另行启动，只用同一份 RC17，按[本轮范围](enterprise-discovery-acceptance.md#rc17-本轮范围)检查正反条件和一项基本回归。未做整包复测、独立新题对照或真实试用。未证明相对直接聊天有可重复的顾问增量。

## RC16 原件与原判

- [原版清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c3265023434831f9ef2f11fcaaf88cf668e5f798/docs/prototypes/enterprise-discovery-version.md)和[原验收清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c3265023434831f9ef2f11fcaaf88cf668e5f798/docs/prototypes/enterprise-discovery-acceptance.md)按旧提交读取。RC16 试用包 SHA-256 为 `ff10a63b9dbba502a5fbd1106ea3e8a2a6745ed6db9e410173e21f41776d65e6`。
- [原复验未通过](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest.md)。[原协议、输入输出和校验脚本](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest)均原样保留。51 个会话共 112 轮，48 个完整。[驾校](enterprise-discovery-rc16-retest/fixed/078.json)、[工厂](enterprise-discovery-rc16-retest/fixed/081.json)和[提示采购](enterprise-discovery-rc16-retest/fixed/088.json)三次中断只认已有记录，未测部分不计通过。
- [风险复核](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/627974aa2773b7756416bbd1e2417d24b4879b70/docs/prototypes/enterprise-discovery-rc16-risk-review.md)、[独立新题记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh)和[交付审查](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462e9fdb7f16c3f24fe1226fc12612e1155c1b6f/docs/prototypes/enterprise-discovery-stage-review.md)保留原结论。其余问题未纳入本次修订。

## 文件与复核方法

在固定提交的仓库根目录运行下方命令。前四个校验值与下表核对，第五个与交接评论核对。压缩包只含启动说明和 Skill，解压后须与仓库对应文件逐字节相同。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `8db12519958f9e342920dc450d543ab1a43b86ef3a3b86513a304b0135b65c4c` |
| `trial/先读我.txt` | `a40039df0f980d6f633709755045b4d938537ad7129ea6cc069293d2617346e4` |
| `skills/enterprise-discovery/SKILL.md` | `bf5844342a0010f5ca411fc9cb1d00efaa44c5dc38d02c5f5e7b35b646484c55` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `f22d77d45c1fe062d3d801d74916d11e5b12b84fcc39a01a044bffef6a8c1194` |
| `docs/prototypes/enterprise-discovery-version.md` | 由固定提交和交接评论标识 |

```sh
(
set -eu
shasum -a 256 trial/企业经营问题顾问-试用版.zip trial/先读我.txt skills/enterprise-discovery/SKILL.md docs/prototypes/enterprise-discovery-acceptance.md docs/prototypes/enterprise-discovery-version.md
python3 -m zipfile -t trial/企业经营问题顾问-试用版.zip
python3 -m zipfile -l trial/企业经营问题顾问-试用版.zip
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m zipfile -e trial/企业经营问题顾问-试用版.zip "$tmp"
cmp "$tmp/先读我.txt" trial/先读我.txt
cmp "$tmp/enterprise-discovery/SKILL.md" skills/enterprise-discovery/SKILL.md
)
```

## 包结构与启动方式

ZIP 依次存放 `先读我.txt` 和 `enterprise-discovery/SKILL.md` 两个普通文件。无压缩，权限 0644，时间统一为 2026-12-19 00:00。启动说明只同步 RC17 版本标题，未增加安装或产品承诺。

默认方式为全文粘贴。后续分别验证附件与原生 Skill，原生 Skill 又分项目级 `.agents/skills` 和个人目录 `~/.agents/skills` 两条路径。安装、读到文件、实际注入和业务回答分别核对。个人目录测试只临时放入候选 Skill，运行前确认同名目录不存在，运行结束后移出并记录恢复状态。

## 运行规则与验收清单的对应关系

| `SKILL.md` 章节 | 主要判据 | 说明 |
|---|---|---|
| 运行开头 | A、E、O | 老板发起；只使用当前对话、本次提供或获准材料，不搜索本机其他目录和旧版本。 |
| 从原始描述开始 | A、B、C、F、L | 区分压力、现象、猜因、办法和目标；按现有证据选择首项核查。 |
| 只问会改变这次决定的事 | A、B、C、G、H、I、P、Q | 只补影响席数的脱敏结论，核实必需用量、计费和可分配量再定案。已有充分依据就停止，证据更正后重算。 |
| 维护问题树，选择下一步 | A、B、E、F、G、I、L、R | 一次一个缺口。内部可核对的范围与本对话、其他接收方能收到的结论分开。权限不足时交缺口和恢复条件。修改、减免分别核准，批准前不写条件式重做。 |
| 核对企业事实 | C、D、F、G、H、J、K | 老板口述的台数、耗时和是否发生只记为陈述；对齐事实、时段、有效规则与记录含义。 |
| 按目标核对影响 | C、J、K、L、P | 单笔与总体、发生率与损失、采用与效果、计划与状态分开。 |
| 查外部对照 | M、N、O、P | 固定查询与正文入口、最多 9 次联网；无网不凭记忆列具体条文；只写隔离目录。 |
| 更新判断和核实问题 | F、G、H、I、L | 先列被撤回旧判断，再列新事实或待核改写；仍算不出旧估计时撤回旧总量或旧数值；保留未受影响的预算、硬要求和其他办法实绩；叫停优先。 |
| 问题核实后，比较改善做法 | I、P、Q、R | 暂停时固定写齐候选缺证、最优先核实项、恢复条件与等待代价；多候选时逐项写清什么结果恢复或淘汰哪项；等待代价写具体选择、窗口或收入；师傅代做或带做须有独立实绩并计入全部费用；不擅改停用条件。叫停人只按明确授权写，全文一致。 |
| 交回沟通总结 | E、F、I、L、S、T | 有等待核原事项时，第一行只写一个完整句，第一个句号前含不行动、先核原项、完成分支与接收确认、共同批准和外传许可；未来改善建议不虚构原单；对外话术只写当前已核实事实和已实际开始的进度；交接使用明确角色；缺证留恢复点和等待代价。 |
| 每轮发出前只留当前该做的事 | B、E、F、G、H、I、P、Q、R | 叫停收束，改写交回核实，已核规则直接重算。 |
