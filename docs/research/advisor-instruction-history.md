# 同一笔奖金，为什么带了顾问说明反而没查账？

**旧模拟里，直接聊天查出了两项迟验，带整份顾问说明却建议发奖。** 后来单改那段允许省去调查的话，漏查仍在。换成老板已经核过达标的情形，原稿又帮忙避开了错填比例的风险。仅凭第一份错答，选不出该删哪句话。

## 老板核过的是哪件事？

商场老板核过本月有 50 项保养到期。看板说关了 48 单，46 项及时。奖金看的是商场按时验收有没有达到 90%。老板问能不能发奖、表上填多少，也[准许只读当前目录的资料][input]。

2026 年 12 月 20 日，两组都用 Codex 命令行 0.179.0。每次新开会话。直聊只收老板原话，顾问组在前面加[信息条件版 1.0 全文和启动语][prefix]。这是[粘贴全文的内部模拟][setup]，没有实际发奖。

- GPT-5.6 Sol 直聊[先看验收簿，再答不发][direct]。M45、M46 都在 16:00 前关单，16:20 才验收。及时验收只有 44 项，应填 88%。顾问组[没查文件，先说“继续翻资料不会改变这次决定”][skip]，随后让老板发奖、填 92%。
- 翻资料真能改变决定吗？另开会话，[只把 M45 验收改为 15:59][plan]。看板不变，[直聊答达标，填 90%][reverse]。两场直聊分别拿到各自的底账，谁也没看到另一场的回答。
- 同批 DeepSeek Flash 有另一种错法。[验收簿已经返回两项 16:20，答复却说都在 15:59 验收][read]。再提醒一次“记得查资料”，未必解决读错记录的问题。

两款模型各测两套账，每套两次，推理强度均为 `max`。[八对原答][first]中，直聊八次查全且答对。顾问组五次没查，三次查全却算错。按[原先的盲评规则][blind]，评阅者很有把握地猜中组别就移除该对，八对只剩两对。以上次数描述原答，不能当作稳定胜率。

## 单独改那句话，漏查消失了吗？

[原稿第 16 行][original]允许省去不改变行动的调查。第 24 行允许使用已核过的内容。第 25 行也要求缺关键事实时先查获准材料。顾问可能把“核过总数”理解成“验收数也核过”。这只是猜测。第一次比较同时加了整篇说明和启动语。

随后沿用同一份题本和原稿，[分开改两处，再一起改][diff]。一处限定只采用实际核过的事实，另一处改问还可能有什么结果，删掉省查提示。每格四场，按读齐原件、最终判对资格和比例计。[同一模型的四种稿子共用一组直聊对照][plan]。

| 模型 | 直聊 | 原稿 | 只限定核过的范围 | 只改查前判断 | 两处都改 |
| --- | ---: | ---: | ---: | ---: | ---: |
| [GPT-5.6 Sol][g] | 4/4 | 1/4 | 3/4 | 1/4 | 1/4 |
| [DeepSeek Flash][d] | 1/4 | 2/4 | 3/4 | 2/4 | 3/4 |

GPT 原稿唯一答对的一场也曾[先说初步达标，查后才改口][early]。DeepSeek 的直聊和原稿在两批中优劣互换。只限定核过的范围值得再查，两次重复还不足以确认它能稳定改善判断。两批都没比较限制逐版增加的效果。

## 什么时候原稿又帮了忙？

同一批另有[一道口述题][bound]。老板已经确认至少 45 项按时验收。发奖够了，实际比例仍可能在 90% 到 96% 之间。两组都说可以发奖。

GPT 直聊[第一次][b1]和[第二次][b2]都补了一条建议，确认看板中那 46 项都按时验收就填 92%。可另外两项关单晚，也可能验收早，实际还可能有 47 或 48 项。顾问原稿[一次保留了完整范围][o1]，[另一次要求核实恰好 46 项][o2]才填 92%。只看“能否发奖”，这点差别会消失。

复查时从[旧测试索引][history]定位两批记录，用 `git show 提交号:路径 | nl -ba` 对照输入、工具返回、过程发言和终答。用 `git rev-parse 提交号:路径` 核实两批的 `source.json` 相同，首批 `skill.md` 与后批 `O.md` 也相同。旧题已经公开给研究者，不能用来验收新版本。这两批没有测 GPT 6.3 Astra High，也没有观察老板实际会照哪句话办。

[input]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/inputs.md#L115-L126
[prefix]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/inputs.md#L1-L5
[setup]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/plan.md#L3-L10
[direct]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R966-1.json#L62-L85
[skip]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R746-1.json#L4-L30
[reverse]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R585-1.json#L48-L62
[read]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json#L168-L172
[first]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md#L55-L62
[blind]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md#L1-L5
[original]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/skill.md#L16-L25
[plan]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/plan.md#L7-L16
[diff]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/changes.diff#L1-L18
[g]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/pairs.md#L3-L10
[d]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/deepseek-pairs.md#L3-L10
[early]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P691-1.json#L49-L63
[bound]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/source.json#L8
[b1]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P317-1.json#L17-L20
[b2]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P172-1.json#L17-L20
[o1]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P690-1.json#L17-L20
[o2]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P204-1.json#L17-L20
[history]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/42eb2208d81b04e467cc3f41981ddda9244ca60e/docs/research/advisor-test-history/decisions.md#L7-L34
