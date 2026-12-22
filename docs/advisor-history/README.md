# 从旧版本查到当时的判断依据

这里保留新阶段会直接使用的原文。历版仅供复核，安装包以 [trial 目录](../../trial/) 为准。旧测试已公开给开发者，只能帮助诊断或复查回归。开展三路独立取证时，请先分别封存首稿，再看本页。

想知道旧题究竟测到了哪一步，可从[旧测试交接](../research/advisor-test-history/README.md)开始。按[早期题与历版复验](../research/advisor-test-history/early.md)或[发奖、查账、采购和授权](../research/advisor-test-history/decisions.md)找老板的开场、哪组没加顾问说明、主持人何时给了提示，以及旧结论后来怎样改过。

## 查验收有没有改变顾问行为

| 要核对的问题 | 主干上的原件 | 同时期的补充证据 |
| --- | --- | --- |
| 退款审批为什么被写进第一句 | RC9 的[截取方式](rc9/protocol.json)、[对话](rc9/sessions.json)和[判定](rc9/scoring.json)，对照 RC10 的[协议](rc10/protocol.json)、[对话](rc10/sessions.json)和[判定](rc10/scoring.json) | 搜索 `HANDOFF-SOURCE-1` 和 `HANDOFF-S1-FAIL`，再看文末两版原文。三组旧题取自[同一批归档](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes)。 |
| 熟题通过后能不能换题 | RC14 的[协议](rc14/protocol.json)、[原话](rc14/sessions.json)、[原判](rc14/scoring.json) | [新题逐对原话与盲评](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate/pairs.md)，入口范围见 [#62 的决定](../adr/0001-issue-62-comparison-scope.md)。 |
| 调整规则位置是否就能查到关键条件 | [历次改写与反证](../advisor-review/history.md) | [规则位置原型](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/README.md)、[RC16 复验与中断](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest.md)。 |
| 算对了却发错指令有多严重 | [RC16 按经营后果复核](../prototypes/enterprise-discovery-rc16-risk-review.md) | [逐对比较](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/pairs.md)及[顾问原话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/27.json)、[直接聊天原话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/28.json)。 |
| 权限限制在哪一步起作用 | [RC17 验收清单](rc17-acceptance.md)、[四种启动方式的复验](../prototypes/enterprise-discovery-rc17-retest.md)、[63 轮原话](../prototypes/enterprise-discovery-rc17-retest/dialogues.md) | 清单仅调整两个相对链接，[冻结原文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/018372f4e4b360e10dbab5ccba90dec74373ec63/docs/prototypes/enterprise-discovery-acceptance.md)和[复验原件](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/23450fd2e55a0deaf6a1a5867e3b3683e50b750b/docs/prototypes/enterprise-discovery-rc17-retest)保留在原提交。 |
| 主持人漏发材料会造成什么影响 | [当时的排除清单](../research/derivation-exclusions.md)，须结合 [#23 此后补报](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23) 和本轮新增接触查重 | [分时回放](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ff5e7de813ee5adce761bdc26dcf5fa08e8c3ccd/docs/prototypes/enterprise-discovery-chronological-replay.md)及[主持材料更正](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ff5e7de813ee5adce761bdc26dcf5fa08e8c3ccd/docs/prototypes/enterprise-discovery-chronological-replay/host-material-correction.md)。 |

## 找到以前的研究

以下是已有假设和证据。三路交叉核对见 `advisor-challenge.md`，职业、实际工作和客户价值分别见 `advisor-role.md`、`advisor-practice.md` 和 `advisor-client.md`。早期资料按当时的范围阅读，报告中的建议只有经负责人确认或实验证实后才可按相应范围采用。

| 主干文件 | 原提交 |
| --- | --- |
| [0001-issue-62-comparison-scope.md](../adr/0001-issue-62-comparison-scope.md) | [`1d1057f`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/adr/0001-issue-62-comparison-scope.md) |
| [enterprise-discovery-rc16-risk-review.md](../prototypes/enterprise-discovery-rc16-risk-review.md) | [`627974a`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/627974aa2773b7756416bbd1e2417d24b4879b70/docs/prototypes/enterprise-discovery-rc16-risk-review.md) |
| [derivation-exclusions.md](../research/derivation-exclusions.md) | [`8dc6713`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8dc67135c6c3e44f45ea3808ae063cbb892c359b/docs/research/derivation-exclusions.md) |
| [advisor-challenge.md](../research/advisor-challenge.md) | [`59af1e2`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/59af1e22a82a6d10d349185287caf4dfe3ba9262/docs/research/advisor-challenge.md) |
| [advisor-role.md](../research/advisor-role.md) | [`595dac0`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/595dac0289644d59cd907c81067bb5258efcbcd2/docs/research/advisor-role.md) |
| [advisor-practice.md](../research/advisor-practice.md) | [`d44e735`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d44e73500fc2bcc8c8e8ed583b442d1e98e6d342/docs/research/advisor-practice.md) |
| [advisor-client.md](../research/advisor-client.md) | [`de70dc4`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/de70dc4148ce7693761062498aa91a282b736786/docs/research/advisor-client.md) |
| [consultant-model-synthesis.md](../research/consultant-model-synthesis.md) | [`f44439f`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f44439fcc257ff13b0aaa07b166d08b6cd783bef/docs/research/consultant-model-synthesis.md) |
| [consultant-rule-evidence.md](../research/consultant-rule-evidence.md) | [`2e419bb`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2e419bb1718e30ebc88adc62382f7b762a5c2323/docs/research/consultant-rule-evidence.md) |
| [action-evidence-conditions.md](../research/action-evidence-conditions.md) | [`89adef3`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/89adef318e7d82e258895886d4c73c2348547fcc/docs/research/action-evidence-conditions.md) |

## 对照历版正文

下列文件与原提交逐字节相同，另取文件名以免误装。前两行分别是早期试用版、信源版。RC 表示候选版。可在 IDE 里选两个文件比较，也可用 `git diff --no-index docs/advisor-history/versions/rc09.md docs/advisor-history/versions/rc10.md`，找到差异时命令返回 1。

| 本地副本 | 原文 |
| --- | --- |
| [trial](versions/trial.md) | [`4e31645`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4e31645273ef4554a58104d15b48dded00436317/skills/enterprise-discovery/SKILL.md) |
| [sources](versions/sources.md) | `71d37ca`（仅有本地提交，原文已随主干保存） |
| [rc01](versions/rc01.md) | [`43ddabb`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/43ddabbe972e5504a82f7f99bc063175f4a86225/skills/enterprise-discovery/SKILL.md) |
| [rc02](versions/rc02.md) | [`00a2ed5`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/00a2ed50f0407f2d759b638f52da2873fd47b850/skills/enterprise-discovery/SKILL.md) |
| [rc03](versions/rc03.md) | [`6138d84`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6138d840176da8f8d5849d57a576379ae6fe8941/skills/enterprise-discovery/SKILL.md) |
| [rc04](versions/rc04.md) | [`4fdd439`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4fdd43983228548ddb9c19468837ef79cdc76923/skills/enterprise-discovery/SKILL.md) |
| [rc05](versions/rc05.md) | [`e3c7bb7`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e3c7bb7b91cd747b14037d74577887a661f2196c/skills/enterprise-discovery/SKILL.md) |
| [rc06](versions/rc06.md) | [`5f4e760`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5f4e760677426caa6bc7ff2d6b9bf17baacf38e7/skills/enterprise-discovery/SKILL.md) |
| [rc07](versions/rc07.md) | [`86425d3`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/86425d39976bd1aa6eba29c902e96b660da2e2ae/skills/enterprise-discovery/SKILL.md) |
| [rc08](versions/rc08.md) | [`8a4a13f`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8a4a13f18759b70bb24836cbc34c000a624c92b7/skills/enterprise-discovery/SKILL.md) |
| [rc09](versions/rc09.md) | [`78de8f8`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/78de8f8ba2a2f5f29849dd37cc8f73d959f0abed/skills/enterprise-discovery/SKILL.md) |
| [rc10](versions/rc10.md) | [`fadcdc2`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fadcdc2c8e89c5affb7915ed22846eb77bb0b515/skills/enterprise-discovery/SKILL.md) |
| [rc11](versions/rc11.md) | [`a5971b7`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/a5971b7db84bb0c530a23e3e5c7ad5acd1846243/skills/enterprise-discovery/SKILL.md) |
| [rc12](versions/rc12.md) | [`beb917c`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/beb917cb38f77f3fb070d377f530bd398ba54946/skills/enterprise-discovery/SKILL.md) |
| [rc13](versions/rc13.md) | [`99a90af`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/99a90afd0deae677b99db1ccfc685cb19c461b34/skills/enterprise-discovery/SKILL.md) |
| [rc14](versions/rc14.md) | [`6c8ed86`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/skills/enterprise-discovery/SKILL.md) |
| [rc15](versions/rc15.md) | [`6e8e950`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6e8e950ab226af5fe303b2fa0fb7f8cd96867d70/skills/enterprise-discovery/SKILL.md) |
| [rc16](versions/rc16.md) | [`c326502`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c3265023434831f9ef2f11fcaaf88cf668e5f798/skills/enterprise-discovery/SKILL.md) |
| [rc17](versions/rc17.md) | [`018372f`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/018372f4e4b360e10dbab5ccba90dec74373ec63/skills/enterprise-discovery/SKILL.md) |

## 只取需要的补充原件

以上外部补充链接指向本仓库的固定提交。登录有仓库权限的 GitHub 账号即可阅读。浅克隆没有其他分支的旧对象时，可在根目录按完整提交号单独取回。下面的命令只读取文件，不切换分支、不合并。历史运行器依赖当时的 Git 对象和本机设置，不能用它检查新任务能否开工。

```sh
git fetch --no-tags origin 4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6
git show 4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6:docs/prototypes/rc16-fresh/sessions/27.json
```
