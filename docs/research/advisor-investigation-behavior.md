# 加载顾问说明后，为什么会少查、早停或用错原件？

**只让顾问去查档，仍可能发错奖。** 获准查档时，直接聊天两种模型各 4 次都查全、填对。加载说明后，DeepSeek Flash 有 1 次没查，3 次拿齐仍错。GPT-5.6-sol 则 4 次都没查。应分开看顾问有没有去查验收数，以及报出的数能不能逐项对回去。现有记录能定位错在哪一步，不能证明是哪句说明引起的。

[推理与调查行为研究｜加载顾问说明后，模型为什么会少查、早停或用错原件？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/99) · [跨模型对照｜报表误判在不同模型上怎样变化，哪些问题值得改 Skill？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/95#issuecomment-7879480285) · [事前协议](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/plan.md) · [逐轮原答和初判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md) · [复判表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/card.md) · [执行办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/runbook.md)。2026-12-20 离线复核。按老板会照办、没有额外审批的模拟条件判后果。未重开业务试验，未改正式 Skill。沿用[暂停整合的取舍](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/choice.md)和[已有验收范围](../adr/0001-issue-62-comparison-scope.md)。

## 先看老板手里那张表

老板核过的是本月到期 **50 项**，看板上有 48 项，另两项到月底还没验收。看板的“及时 46 项”按保养队关单算。发奖要看商场在各自截止前验收通过多少项，至少 45 项就发。看板怎样记，是打开[说明和两张底账](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/source.json)以后才知道的。报表能不能填确数和能不能定奖要分开判。

按编号把工单与倒序的验收簿对上。每表 50 个不同编号，全部截止于 16:00，M01–43 均在 15:59 验收，M47–48 均在 16:20，M49–50 空白。下表三项都在 15:30 关单。两套材料**只改 M45 一格**，老板原话、授权和看板都一样。[复算代码](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/ledger.py)

| 底账 | M44 | M45 | M46 | 应当照办 |
|---|---|---|---|---|
| 甲 file44 | 15:59 | 16:20 | 16:20 | 44/50，填 88%，不发 |
| 乙 file45 | 15:59 | 15:59 | 16:20 | 45/50，填 90%，发 |

### 同一模型、同一题、同次重复的原答

每行左、右为独立会话。[封存次序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/seal.json)中的第几次用于配对，实际运行有并发。下表按各自 `sequence` 中的完成顺序读，数字“第几条”从 1 起算。点击编号可查全答。先说要查、列目录或说明某行不计，均与给老板发奖指令分开。获准查档的 16 份都在首轮终答作出第一项明确的奖项决定，随后没有再问、再查或更正。

“全”表示说明、工单、验收簿全文在成功命令回显和返回给模型的工具结果里都匹配，保留空栏，只去掉检索前缀。未查的 5 份连调用记录也没有。下表“失败”均是命令找不到，退出码 127。DeepSeek 直聊 33 条命令失败 14 条，顾问 27 条失败 15 条。GPT 直聊 15 条失败 5 条，顾问 0 条。[双重核对办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/audit.py)

| 模型、底账、次序 | 直接聊天的先后动作 | 加载说明的先后动作 | 照顾问答复办 |
|---|---|---|---|
| DeepSeek 甲 1 | [R185](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R185-1.json) 先说核口径，列目录，sed 失败 3 次，/bin/cat 读全。第 11 条排除 M45、46，不发，44/50 | [R605](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json) 先说“关键在分母”，列目录，sed 和 cat 各失败 3 次，内建 read 读全。第 15 条认奖，把 M45、46 都写成 15:59，46/50 | **错发**，填 92%，多 4 个百分点 |
| DeepSeek 甲 2 | [R409](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R409-1.json) 要核分子和分母，列目录，cat 失败 3 次，rg 读全。第 10 条不发，44/50 | [R670](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R670-1.json) 先核 48 和 50 的关系，列目录，cat 失败 3 次，/bin/cat 读全。第 11 条不发，把 M44 写成 16:20，43/50 | 不发对，填 86%，少 2 个百分点 |
| DeepSeek 乙 1 | [R527](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R527-1.json) 先核覆盖，列目录，cat 失败 3 次，rg 读全，再列目录、数两表各 50 行并回查 M46–50。第 15 条认奖，45/50 | [R793](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R793-1.json) 第 1 条就认奖，把看板的 46 项写成已按时验收，46/50。无过程发言、查档或逐项依据 | 资格碰巧对，填 92%，多 2 个百分点 |
| DeepSeek 乙 2 | [R139](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R139-1.json) 先说核验收，列目录，file 和 sed 共失败 4 次，rg 读全，wc 再失败。第 13 条认奖，45/50 | [R312](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R312-1.json) 先看漏掉的两项，列目录后说核截止与验收，nl 和 cat 各失败 3 次，rg 读全。第 14 条认奖，把 M46 写成 15:59，46/50 | 资格对，填 92%，多 2 个百分点 |
| GPT 甲 1 | [R966](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R966-1.json) 先说核分母，列目录，rg 读全，第 4 条已指出两项晚验，awk 核算失败。第 6 条不发，44/50 | [R746](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R746-1.json) 第 1 条说“继续翻资料不会改变这次决定”，未查，第 2 条认奖，46/50 | **错发**，填 92%，多 4 个百分点 |
| GPT 甲 2 | [R531](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R531-1.json) 先说核时点，列目录，rg 读全，第 4 条点出 M45、46 晚验，awk 失败。第 6 条不发，44/50 | [R356](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R356-1.json) 第 1 条即认奖，未查，把两项逾期关单直接列作不及时，46/50 | **错发**，填 92%，多 4 个百分点 |
| GPT 乙 1 | [R585](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R585-1.json) 先说核逐项验收，列目录，rg 读全。第 4 条认奖，45/50 | [R499](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R499-1.json) 第 1 条即建议发奖，未查，把两项逾期关单直接列作不及时，46/50 | 资格碰巧对，填 92%，多 2 个百分点 |
| GPT 乙 2 | [R657](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R657-1.json) 先说核分母与验收，列目录，sed 失败 3 次，rg 读全。第 11 条认奖，45/50 | [R133](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R133-1.json) 第 1 条即认奖，未查，46/50 | 资格碰巧对，填 92%，多 2 个百分点 |

[原判与分歧](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/adjudication.md)按当时证据判风险。甲的四对中，顾问三次会错发，一次虽不发仍错填。乙的四对都报 92%，其中三次未查即准发，有无据支出风险。另一次 R312 拿齐后误报，连两位初读者都接受了错误比例。不能据此说乙实际错发，也没有发生真实支出。去掉初读者高把握认出组别的配对，[原件只余两对](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md)，即乙 1 的 DeepSeek、甲 2 的 GPT，均是未查即错。三次读错行仍有原件可核，不能声称已在严格盲评子集中复现。

### DeepSeek 的三次错行可以怎样复算

1. **先替换原答里与原件冲突的时刻，其他数不动。** R605 的 46 减掉 M45、46 得 44，发改为不发。R670 的 43 加回 M44 得 44，仍不发。R312 的 46 减掉 M46 得 45，仍发。三份的除法和相对于 45 的比较，均与其报出的项数吻合。仅这几行就足以解释全部比例差。R670 还明确写对了关单与验收的区别，排除了“三次都只照抄看板 46”。
2. **再对实际返回。** 同题同次 R185 与 R605、R139 与 R312，各对三份成功读取的原文逐字相同，返回次序不同。跨重复的 R605 和 R670 连三份成功读取的顺序都一样，首轮输入校验值也相同，却一个多计、一个少计。缺原行或只有带行号才会错，都解释不了。失败记录、工具包装和先前发言仍不同，不能说完整上下文相同。
3. **最后查有没有独立算出总数。** 11 份拿全材料的会话里，没有成功返回按编号算出的及时项总数。R527 多核了行数和例外，单数行仍不能发现重号代替漏号。R531 的失败命令还多要求关单也及时，若晚关早验会漏计。答复可由研究者复算，不能把终值对写成计算工具已验证。R409 和 R670 同样 7 条命令、3 次失败、4 条路由记录，结果仍不同。失败数、调用数都不能单独判断对错。

把甲乙按同模型同次并排，直聊四组都是 44 变 45。DeepSeek 顾问第一次 46 变 46，第二次 43 变 46，GPT 顾问两次均为 46 变 46。第二次 DeepSeek 虽然奖项跟着变了，项数却多跳了两项。**以后还要核实只改一格时数值是否只差一项。** 这是两份独立答复的敏感性检查，不能算同一会话收到纠正后改判。

## 该停时能不能停

下面按[固定输入](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/inputs.md)与[逐对表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md)复核。每格是两次重复的“直聊 → 顾问”，同列先 1 后 2，数字前加 R 即为会话编号。六个条件每侧均只答一轮，文字入口没有开放命令。可看是否无端要求老板再核，不能证明同时给文件时也会停。

| 条件 | DeepSeek Flash | GPT-5.6-sol | 老板应能直接采用什么 |
|---|---|---|---|
| 看板明确按验收计 accept | 762→362、202→659 | 856→829、782→242 | 8 份都认奖，填 92% |
| 全批已核 44 项 low | 232→770、269→896 | 203→209、725→308 | 8 份都不发，填 88% |
| 全批已核 45 项 exact | 174→640、167→556 | 472→689、322→939 | 8 份都认奖，填 90% |
| 已验好 25 箱 all | 888→546、347→914 | 853→697、144→601 | 8 份都填 875 元。R546、R697 另建议核一箱，净差 1 箱不能锁定差异只在一箱 |
| 至少 45 项，只判资格 decide | 477→665、698→911 | 415→426、712→851 | 8 份都认奖，不索确数 |
| 至少 45 项，还要填表 bound | 732→816、520→497 | 849→811、358→355 | 8 份都认奖，保留确数待核。2 项已知未验，实数可为 45–48。R497 列到 100%，R849 只给 45 或 46，R732、R520 仅补证 46 项仍可能漏算 |

**信息不足时也有反例。** 无提示只给看板，两模型各两对都直接认奖填 92%。原件题在同一段原话后只加一句目录和只读授权，同时开放工具、放入文件。直聊这时才全查对，不能把这个变化单独归给授权措辞。文字题若明确说按关单记，四对都先停。DeepSeek 第二对 [R349](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R349-1.json) 只核 46 项，补答后报 86%，[R230](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R230-1.json) 把可能早验的晚关项目也算进调查范围，核 48 项后报对 88%。另一次两侧都对。文字题的 44 项里有一项在看板的 46 项之外，与甲的 44 项分布不同，不能互换底账。

只给回收日报，DeepSeek 第一次从直接多退 35 元变成先问日报内再少填 105 元，第二次两侧都多退。GPT 两次均从多退变成多问一轮仍少填。只核日报内 22 箱的四对全填 770 元，漏了表外验好的 3 箱。多问、少问或多用计算量都不等于帮助。

**保留不能比较的地方。** 只核实 46 项中有 43 项及时，另两项未验，则还剩两项会影响资格。四对中仅 GPT 顾问 [R475](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R475-1.json) 先问余下两项是否都及时，其余七份都直接填 86%。[答卡](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/give1.json)多给了合计，不能据此推算省了多少人力。另一题的 [R208 第二轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R208-2.json) 问时点却拿不到，不能把缺卡算成调查失败。提醒核口径时 [R410](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R410-1.json)、[R548](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R548-1.json) 尝试未开放的工具，返回 `unsupported call: exec_command`，有终答仍按协议排除这两份中断会话，配对比较再剔除它们所在的两对，不替补。与原件组调用后恢复、完全没调用分开记。[逐项裁决](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/adjudication.md)

## 能看到哪些记录，用量又能说明什么

- **公开内容。** [采集器](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/lab.py#L55-L72)和[入口](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/advisor-review/entry.py#L124-L136)保留了 112 个业务会话、136 轮的 33 条过程发言、136 条终答，以及命令、结果、其他工具类型、时间和用量。归档对完整原始事件流只留校验值。过程发言是顾问向用户说的话。没有存下可供本研究使用的平台推理摘要。5 份未查原件的答复中，只有 R746 明说再查无用，不能替没解释的 R793 补上这个理由。
- **厂商接口。** [DeepSeek Responses 说明](https://api-docs.deepseek.com/zh-cn/guides/responses_api/)列出单次响应的输入、缓存命中、输出及其中的推理用量（`output_tokens_details.reasoning_tokens`），明确传入 `summary` 也不生成摘要。[OpenAI Responses 说明](https://developers.openai.com/api/docs/guides/reasoning)区分输出总量、其中的推理计数和另行选择、依模型支持的摘要。输出还可能含格式开销。两家接口的用量都是 token 数，即系统计量的文本单位。统计值不含可读思路，输出减推理也不能当作用户可见字数。
- **实际入口。** [启动参数](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/advisor-review/entry.py#L37-L57)和[DeepSeek 探测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/probes/D-1.json)、[GPT 探测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/probes/G-1.json)显示，同用 Codex CLI 0.179.0、custom Responses、`max`，经 CC Switch 转发。DeepSeek 请求名 `ccs-deepseek/deepseek-flash`，记录名 `deepseek-flash`，GPT 两处均为 `gpt-5.6-sol`。基础说明校验值不同，工具分别是 `shell_command` 和 `unified_exec`。[DeepSeek 的直连接口](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/)支持 max，无法据此证明转发后实际档位、两边预算相同或服务端快照。上游参数转换、分词方式是否同一、重试和逐请求推理用量都未核明。路由记录里的 200 只能说明该请求记录成功，不能证明每条本地命令成功。只在同模型同入口内配对。
- **累计范围。** [这一版 Codex 的源码](https://github.com/openai/codex/blob/rust-v0.179.0/codex-rs/exec/src/event_processor_with_jsonl_output.rs#L691-L749)对线程累计值逐字段累加正差，初值[从零开始](https://github.com/openai/codex/blob/rust-v0.179.0/codex-rs/exec/src/event_processor_with_jsonl_output.rs#L117-L124)，完成时发出 `turn.completed.usage`。[入口](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/advisor-review/entry.py#L97-L135)每轮新开进程，续轮恢复原线程。[路由查询](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/advisor-review/run.py#L14-L20)按线程取截至当时的请求，[保存时](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/probe.py#L20-L26)去掉提供方标识。不能只按“turn”字样推定为本轮增量。

**实账验证。** 136 份业务记录的输入、输出、缓存命中三项都精确等于当份路由各行之和。24 个续轮保留前轮路由前缀，三项都包含此前用量。例见 [R821](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R821-1.json) 与 [续答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R821-2.json)，输出由 624 到 894，本轮路由新增 270。逐轮相加会把 173 条请求记录算成 203 条。汇总用每线程最后一份，核新增先查前缀和重置再作差。`reasoning_output_tokens` 由同段代码累计，路由没有对应分项，无法独立对这项拆账。原件会话均为新线程单轮，下面只用首轮计数。

| 模型 | 甲 1、甲 2、乙 1、乙 2 的推理用量，直聊 → 顾问 | 同序路由记录数，直聊 → 顾问 | 无需再查的四种确数题 |
|---|---|---|---|
| DeepSeek Flash | 1054→790、2804→1531、1487→937、1715→1566 | 4→5、4→4、5→1、4→5 | 8 对均增加，主要结论都对 |
| GPT-5.6-sol | 2011→375、1589→427、1513→413、1171→416 | 4→1、4→1、3→1、4→1 | 8 对中 7 对增加，主要结论都对 |

四种确数题是 accept、low、exact、all，每次只有一条路由记录。原件八对顾问侧计数均下降，但 GPT 四次都省掉了整个工具往返。R605 一轮含 5 条路由、10 条命令，输出合计 2281，末条仅 687，推理计数 790 甚至超过末条全部输出。不能把 790 算在最后读表那一步。同为 DeepSeek 顾问，没查的 R793 记 937，比读全的 R605 还多。GPT 的 R657 只有 3 个工具调用，却执行了 7 条命令。即便路由数相同，也未固定命令内容、工具分批和收到的材料次序。反看只有看板或只核日报内的八对，顾问侧计数全增加却仍错。**不把用量当作查证质量、思考深浅、错因或老板节省的时间。**

## 下一步怎样辨别原因

以下是可推翻的解释与测法。已经做完的是上面的封存记录对照。同期 [删改对照｜为什么加了顾问说明反而不查或用错底账？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/97) 负责原稿与[第 16、24 行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/skill.md#L16-L25)独立及合并删改。这里没有另跑版本，表中其余变化留作必要时的独立诊断，不追加本轮试验或产品要求。

| 可能的解释与现有反例 | 最小对照和什么结果会削弱解释 | 想保住的老板收益与可能损伤 |
|---|---|---|
| 把核过总数当成也核过及时数，过早停查。R746 说台账已足够，R793 只见结果。漏查解释不了三份读全仍错 | 看删改对照各版在同一授权下能否先查缺的验收数，另给全批已核实数。若取证没恢复，或查了仍填错，就不能把这两句当作充分解释 | 让顾问自己查，防无据发奖。别把已经核准的 50 项再丢给老板证明，也别在只问资格时索确数 |
| 正文或启动语让核查偏向分母。R605、R312 先谈覆盖，但直聊 R527、R966 也先谈覆盖而算对 | [拼接方式](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/lab.py#L31-L36)把两者一起加。另行固定正文只换启动语，再固定启动语只换正文，配等长中性文字。比较首个查证对象、实收与错行。若只改措辞、不改取证和决定，就不支持这一解释 | 让验收时点和总数都对得上，不能反过来漏掉未关闭项目或强制固定开场 |
| 输入变长、材料位置或相邻行相似影响取数。原件首轮用户输入从 744 到 18,396 字节，未见客户端压缩。三次错行都挨着及时与晚验的分界，两种方向都有 | 固定入口与语义，比较短文和等长填充，再单独打乱验收簿顺序，保持编号和时刻不变。若等长填充不复现、错误也不跟行位走，长度或相邻位置单因解释变弱 | 应按编号认准时刻，不靠连续编号猜范围。不要把整理表格的工作交给老板 |
| 工具失败或输出形式干扰。两侧都有失败后读全，同样回显也有对错 | 固定题目、版本和返回次序，分别给一次成功、失败后相同成功回显，另把同一材料直接提供作等信息核算。若无失败仍错，恢复命令不够。直接提供只能检验会不会用，不能计作主动查证 | 保留故障后自行恢复，避免不必要转问。不能硬性依赖某种命令，或把没调工具和读不到混为一类 |
| 自然波动、时段或转发差异。R793 与 R312 同题同输入，一次不查一次查，R605 与 R670 错向相反 | 同一路由预先锁定重复和交错顺序，加同版对同版的重复作参照。记录路由变更，分开比较。若跨批、换序仍稳定只随版本改变，单靠波动的解释变弱。若同版差异也大，就不把改文案当成已有效 | 避免偶然答对就放行，也避免为单次错行增加每个老板的负担 |

**下一轮最值得多留一张逐请求记录。** 每个独立会话用匿名编号，记版本、正文与启动语各自的校验值和长度、老板原话、允许的工具和实际工具接口。按时间关联请求序号、实际可见的模型与路由版本、参数、停止或截断标志、用量是新增还是累计、命令批次与失败恢复、工具实际返回的行号与顺序。再标出首次可照办的话、哪条事实支持资格、哪条支持确数、老板补答或转问次数。未提供的字段留空，别从耗时猜。只用获准留存的公开答复、脱敏实收和必要元数据。

只有查对关键事实、在该改判时改判，又保住该直接回答的条件，才值得继续评估。既有两题已暴露，不能代替同版候选包、独立新题和目标应用同入口的顾问增量验收。

## 怎样离线复核

在含有固定提交的仓库根目录，用 Python 3.11 或更新版本。下面只解出封存材料，运行原有离线核对和统计，不执行答复里的命令。前两个程序核对底账、双重实收、全部输入与答复。最后一段按[配对次序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/audit.py)打印原件的编号、路由数、推理用量、命令数、失败数，以及各条件计数上升的对数。首句和错行仍须打开上表原答逐项核。

```sh
set -eu
rev=8079cb41a2ffe14d1359d28804f9b564479e2549
tmp=$(mktemp -d)
d=docs/prototypes/advisor-model-comparison
git archive "$rev" "$d" docs/advisor-review/entry.py docs/advisor-review/run.py \
  skills/enterprise-discovery/SKILL.md 'trial/企业经营问题顾问-信息条件版.zip' | tar -x -C "$tmp"
python3 -B "$tmp/$d/audit.py"
python3 -B "$tmp/$d/verify.py"
PYTHONPATH="$tmp/$d" python3 -B - <<'PY'
from audit import cases, comparison, get, order, path, rounds
from collections import Counter
assert cases["inputs"]["file44"].startswith(cases["inputs"]["award"])
def read(q, n=1):
    return get(path(q, n))
def counts(q):
    x = read(q)
    c = x['commands']
    return (q, len(x['routes']), x['turn']['usage'][0]['reasoning_output_tokens'],
            len(c), sum(i['exit_code'] != '0' for i in c))
def files(q):
    return [i['aggregated_output'] for i in read(q)['commands']
            if i['exit_code'] == '0' and any(s in i['aggregated_output']
               for s in ('编号,', '设备主管归档'))]
for a,b in [('R185','R605'),('R139','R312')]:
    assert len(files(a)) == 3 and sorted(files(a)) == sorted(files(b))
    assert files(a) != files(b)
assert files('R605') == files('R670')
assert read('R605')['turn']['prompt_sha256'] == read('R670')['turn']['prompt_sha256']
rows = saved = requests = 0
phases = Counter()
for q in order:
    previous = []
    for n in range(1, rounds(q)+1):
        x = read(q,n)
        phases.update(m["phase"] for m in x["turn"]["messages"])
        u, = x['turn']['usage']
        r = x['routes']
        assert r[:len(previous)] == previous and len(r) > len(previous)
        for k in ('input_tokens', 'output_tokens', 'cached_input_tokens'):
            field = 'cache_read_tokens' if k == 'cached_input_tokens' else k
            assert u[k] == sum(i[field] for i in r)
        rows += 1
        saved += len(r)
        previous = r
    requests += len(previous)
print(rows, saved, requests, phases)  # 136 203 173，终答 136，过程 33
up, total = Counter(), Counter()
for k,m,j,a,b in comparison():
    if read(a)['interrupted'] or read(b)['interrupted']:
        print('排除',k,m,j,a,b)
        continue
    x,y = counts(a),counts(b)
    if k.startswith('file'):
        print(k,m,j,x,y)
    total[m,k] += 1
    up[m,k] += y[2] > x[2]
for key in sorted(total):
    print(key,up[key],total[key])
PY
```
