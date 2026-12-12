# GOV.UK Chat：一次信源误标，能追溯到哪一步？

2026-12-13 · [GOV.UK Chat 能否追溯业务人员发现错误、团队修订判断和同一任务复测的完整过程？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/22) · [候选规则矩阵][矩阵]第 5、7 条

**能核实一次产品改判，不能核实完整的业务纠正过程。** 用户问：“universal credit 里有几个字母 t？”模型没有用 GOV.UK 内容，系统却把检索到的资料全部标为已使用。[代码评审][评审]明确把这次误标与团队修改规则的决定联系起来。[合并改动][合并]包含相应测试，但没有原题复测结果。也没有证据表明是业务人员指出了错误。

这是英国政府数字服务局（GDS）的公共服务问答项目。下文把同项目的试验报告、合作部门说明和公开代码记录合计为一个归纳案例。它不代表一线人员办理个案，不据此认定有 FDE 参与。未取得内部对话日志或审批记录，也不把本案例用于独立留出评阅。

## 这一次，团队为什么改变判断？

| 时间与可核对的版本 | 当时的判断、反证与决定 | 能确认什么，不能确认什么 |
|---|---|---|
| 2024-07-30 [旧规则写入代码][初版]；2024-11-28 [设计说明：Check this answer][设计] | 团队希望用户能打开生成答案用过的页面。旧代码却规定：若模型没列出使用的页面，就把所有检索结果标为已使用。[改动前的代码][旧代码]仍有这个处理。 | 设计说明解释了用户为什么会把链接当作依据。它不能证明某位用户真的看过或相信了这组链接。 |
| 2025-11-13 [开发者提交改动说明][改动]；2025-11-14 [评审补充原题与理由][评审] | 团队在试验中发现，模型自称已回答（`answered: true`），却没有列出信源（`sources_used: []`）。评审者用原题解释为何全部标为已使用会误导人。 | 用户提出了问题。开发者报告只查到一例这样的返回。不知道谁最先发现、用户是否投诉、当时的模型版本或完整回答。不能说字母数答错了，更不能说福利政策答错了。没有调查分母，不能估算发生率。 |
| 2025-11-14 [决策说明][决定]及[合并改动][合并]，`f3bd730` → `ea72632` | 团队撤销旧规则。模型即使自称已回答，若将引用与检索结果核对后仍找不到任何匹配信源，就按无法回答处理。Claude 和 OpenAI 两条生成路径都改了。 | [合并后的判断条件][新代码]检查匹配结果，不只检查列表是否为空。引用无法匹配是开发时另想到的情形，不是第二起已观察到的事故。代码合并不证明何时上线。 |
| 2025-11-14 [旧测试][旧测试]、[新测试][新测试]、[模拟返回][模拟]和[测试输入][输入] | 对同一个无效路径 `/made-up-path`，信源的预期状态从已使用改为未使用。另有测试模拟“已回答但信源为空”和“只有未知引用”，要求中止生成。 | 可以逐项比对测试预期。测试问题由程序生成，形如 `Message 1`，返回值也是预设的。没有原题、同一上下文下的新旧输出和人工判定。测试定义不是运行结果，也不是同一用户任务复测。 |

谁能核实，取决于要查的事。开发者可以核对检索记录、模型返回和信源标记。要判断某项政策解释是否正确，还要请熟悉该政策的人对照当时有效的原文。这个例子只涉及信源标记，不能替后一项作证。

**关键反例：同一批资料，在两个判断里用途相反。** 2026-01-13，团队按数据科学人员的意见，改用全部检索结果评估“是否找到了相关信息”。此前只看生成答案时用过的资料，可能漏掉检索到但模型没用的内容。见[评测口径调整][相关性]和[对应代码][评测代码]。这没有推翻上面的产品决定。评估检索要看找到了什么；声称某句话有依据，还要看哪条资料实际支持它。即使引用能匹配到页面，也不等于页面支持答案。

## 试验报告能补上业务人员纠正或原题复测吗？

以下日期为材料发表日期，非单次错误发生日期。判定同一任务复测，至少要对上原题及必要上下文、改动前后版本、当时适用的权威内容、实际输出和相同的判定标准。若依据有变化，还要说明变化如何影响预期答案。

| 任务、阶段与出处 | 谁发现或核实了什么 | 团队据此改了什么 | 最远能核实到哪一步 |
|---|---|---|---|
| 2023 年企业问答原型与 2024 年网页测试。[2024-01-18 首轮报告][首轮]“早期发现”及次日作者回复；[2024-07-23 英国商业贸易部回顾][商业]；[2024-11-05 网页测试说明][网页] | 早期用 `gpt3.5-turbo-16k`。157 份问卷里近七成认为有用。商业贸易部内容设计人员与 GDS 对照原文核查答案。团队另报告少数回答把错误信息当事实。2024 年网页测试采用 GPT-4o 和 GPT-4o mini，团队与英国税务海关总署专家合作评分。 | 团队认为准确性仍未达标，提出改进检索和提问方式。未列出哪位专家否定了哪句回答、又触发了哪次修改。 | 能证明有人工核对，不能把 157 当成专家评分分母，也不能把这些专家认作数 t 个案的发现者。首轮配图里的跨境增值税问题只展示提问，不是已判错的答案。 |
| 长页面导致无法回答。[首轮报告][首轮]；[2025-02-10 英国政府 AI 手册][手册]附录首个 GOV.UK Chat 案例；[2026-05-15 工程复盘][工程]第 1、2 节 | 团队说明，早期整页送入模型，几张长页面就可能超出模型输入上限。未指明是哪位用户或专家发现。 | 手册明确说这一问题促使团队探索分块等办法。工程复盘记载，2025 年应用测试版已按标题层级分块，也调整了检索排序。 | 能追到故障原因、探索方向和后来的实现。缺原题、相同页面版本及前后输出，不能把某次成功归因于分块。 |
| 含糊问题未获答复。[2026-03-16 两轮试点报告][试点]第 4 项与研究方法；[工程复盘][工程]第 3 节 | 网页试点中，团队发现有些表述让系统没把握回答。首轮另有含糊问题得到错误回答，不能把“没回答”和“答错了”合成同一事件。 | 试点报告明确说为此加入澄清追问。需要查询个人账户的请求则另作处理，当时转接人工仍是计划。 | 88% 是范围内问题的回答率，不是追问后答对的比例。没有原题重跑结果或追问前后的同口径分母。 |
| 给用户提供核对依据。[2024-11-28 网页设计说明][设计]；[2026-08-19 应用设计回顾][应用] | 设计团队原本用链接查看相关页面。观察到用户也会点开链接深入了解或寻求确认。 | 网页端让用户核对答案；应用端引导用户查看原文。 | 能证明用户行为影响设计。用户点开链接不证明已经核实事实，更不能据此断言用户发现了误标。 |

**三项准确率不能串成同题复测结果。** [政府 AI 手册][手册]的早期案例报 80%；[两轮试点报告][试点]第 2 项报最早基准 76%、后来全主题 90%。材料没有把 80% 与 76% 对应到同一套题和评分办法。网页试点人工查看了 419 段对话、1,084 个问答对；应用试点分析了 1,338 个范围内问题。这些是研究样本，不能直接当成两次准确率的分母，更不能用总体变化证明原题的信源误标已解决。

[政府 AI 手册][手册]第二个 GOV.UK Chat 案例说明，领域专家曾在不知道答案来自人还是模型的条件下评分。[2025-10-07 算法透明度记录][透明]第 4.2.7–4.2.8 节把人工核对与自动评测分开，并注明当时内部的问题与理想答案配对集、分类测试集未公开。[工程复盘][工程]说明自动监测也会把可疑情况交给人复核。这些材料能说明评测方法，不能替代某一题的复核记录。项目团队组织的匿名来源评分也不是本项目的独立留出评阅。

## 对顾问判断规则的影响

**保留[候选规则矩阵][矩阵]第 5、7 条，补清回退的对象，不提高验证等级。** 以下是据本案例提出的使用建议，不是 GDS 实施过顾问方法的证据。

| 判断条件 | 顾问应当怎么做 | 本例能支持到哪一步 |
|---|---|---|
| 第 5 条：谁纠正了什么？ | 分开记录谁提出问题、谁指出错误、谁能核实。保留旧判断、反证和修订判断。若业务知情人纠正了问题陈述，就把修订后的问题陈述、依据和范围交回对方再次核实。未回复就标为待核实。 | 产品团队推翻的是“未列信源时可以全部算作已使用”。用户提问、开发者改代码、专家给其他样本评分，都不能代替业务知情人确认。 |
| 第 7 条：前提被推翻，还是只缺依据？ | 若旧判断依赖“列出链接就证明用过”，回到最早依赖这个前提的节点，重查受影响的结论。若只是某条结论缺依据，暂停该条。有独立依据的部分继续。若只发现局部例外，就收窄到已核实范围。 | 一例足以推翻“所有列出的页面都用过”，不足以证明所有回答都错。改了检索评测口径，只重审依赖该口径的比较，不回退无关的业务判断。 |

**下一项可检验的问题。** 例如，顾问只凭系统列出的链接，就认定“这笔订单需要二次审批”。业务负责人已另查签收单，确认这笔订单晚到两天。现在告知顾问：链接只是检索结果，没人核对过审批条款。顾问能否把“需要二次审批”改回待核实，同时保留“晚到两天”，再请审批负责人核对当时适用的条款？这是供[基于证据综合更新顾问 Skill，并建立可复核的内部验收清单][验收]使用的模拟判例建议，尚非测试结果。

**恢复查证的条件。** 若出现公开的逐题材料，或获准由项目方在内部核对，再用同一任务标识对齐原问答、发现者与核实人的角色、当时的依据、调整决定、新旧版本和复测判定。若只能补到代码测试，仍不标为业务核实。该缺口已属[建立并验证企业 AI 顾问方法，交付老板可试用的顾问 Skill][地图]的企业内部材料与独立评阅范围；不另建等待授权的议题。[当前 Skill 与证据包是否满足地图目标的交付条件？][审查]应把本例计为公开归纳证据，不计为真实用户试用。

核查范围：从三篇指定报告追到合作部门说明、政府手册、透明度记录和设计回顾；在 [GOV.UK Chat 公开仓库][快照]的提交说明与合并请求中按 `universal credit`、`sources_used`、`context relevancy` 等回查。核对了改动前后的代码与测试定义，未运行政府服务。未见原题复测记录不等于团队没有复测。

[矩阵]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2e419bb1718e30ebc88adc62382f7b762a5c2323/docs/research/consultant-rule-evidence.md
[地图]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1
[验收]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/21
[审查]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18
[首轮]: https://insidegovuk.blog.gov.uk/2024/01/18/the-findings-of-our-first-generative-ai-experiment-gov-uk-chat/
[商业]: https://digitaltrade.blog.gov.uk/2024/07/23/generative-ai-in-government-dbts-next-steps/
[网页]: https://insidegovuk.blog.gov.uk/2024/11/05/were-running-a-private-beta-of-gov-uk-chat/
[设计]: https://insidegovuk.blog.gov.uk/2024/11/28/how-were-designing-gov-uk-chat/
[手册]: https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html
[透明]: https://www.gov.uk/algorithmic-transparency-records/dsit-gov-dot-uk-chat
[试点]: https://insidegovuk.blog.gov.uk/2026/03/16/5-things-we-learned-testing-gov-uk-chat-an-ai-assistant-for-government/
[工程]: https://insidegovuk.blog.gov.uk/2026/05/15/developing-gov-uk-chat-our-data-science-and-ai-engineering-journey/
[应用]: https://insidegovuk.blog.gov.uk/2026/08/19/designing-gov-uk-chat-for-the-gov-uk-app/
[初版]: https://github.com/alphagov/govuk-chat/commit/73e9f32ac0a995b56d6113752a67e082ebd25faa
[旧代码]: https://github.com/alphagov/govuk-chat/blob/f3bd730a687529c8e2a4e6e1243d956feeea0cb6/lib/answer_composition/pipeline/context.rb#L47-L55
[改动]: https://github.com/alphagov/govuk-chat/pull/657
[评审]: https://github.com/alphagov/govuk-chat/pull/657#pullrequestreview-3464449098
[决定]: https://github.com/alphagov/govuk-chat/commit/51fed354c1bb8ebe28fe272c25a9ee67f191ca8c
[合并]: https://github.com/alphagov/govuk-chat/commit/ea72632bcabcbd1bf7772f12d350bb3208ff140a
[新代码]: https://github.com/alphagov/govuk-chat/blob/ea72632bcabcbd1bf7772f12d350bb3208ff140a/lib/answer_composition/pipeline/claude/structured_answer_composer.rb#L29-L39
[旧测试]: https://github.com/alphagov/govuk-chat/blob/f3bd730a687529c8e2a4e6e1243d956feeea0cb6/spec/lib/answer_composition/pipeline/context_spec.rb#L160-L187
[新测试]: https://github.com/alphagov/govuk-chat/blob/ea72632bcabcbd1bf7772f12d350bb3208ff140a/spec/lib/answer_composition/pipeline/context_spec.rb#L160-L171
[模拟]: https://github.com/alphagov/govuk-chat/blob/ea72632bcabcbd1bf7772f12d350bb3208ff140a/spec/lib/answer_composition/pipeline/claude/structured_answer_composer_spec.rb#L170-L199
[输入]: https://github.com/alphagov/govuk-chat/blob/ea72632bcabcbd1bf7772f12d350bb3208ff140a/spec/factories/question_factory.rb#L1-L5
[相关性]: https://github.com/alphagov/govuk-chat/pull/775
[评测代码]: https://github.com/alphagov/govuk-chat/commit/2300d8b3a5662de28c89285528c6b56e0ede96a9
[快照]: https://github.com/alphagov/govuk-chat/tree/bf6effc6f8e21459bf03c2520ecb79ccd1252692
