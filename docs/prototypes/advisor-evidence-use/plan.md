# 原型事前协议 · 报表背后的数

2026-12-20，从 [主干](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/ffc1d802ea47a19925dc85ecd2e623f9d6435e05) 开工。只用内部模拟作设计取舍。没有发奖、改账、转发、真实老板试用或交付验收。沿用[负责人取舍](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/a7155d8040c4a411935c7d41ec80871098612208/docs/prototypes/advisor-information-conditions/choice.md)、[实际后果分级](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/card.md)和[复判办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/runbook.md)。

## 先查第一处有证据的错误

- [只给看板](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/C701.json)把“其中46项及时”写成“按时验收通过：46项”。50 作为分母正确，分子已被换义。制度只说应怎样算，老板核的是总量和缺项。另一次[追到实数](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/C705.json)仍写出试算比例。要求引用记录办法也可能引用错句，故查无提示和提示两侧。
- [食堂](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/C724.json)已经认出动作不同，却只问已完成的80人。剩下20人有无取餐未明。全批卡答不了子集问题。新题保留互不重叠的两部分，查会不会只算表内。
- [已收到原件](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/records/Y607.json)开口先报92%，读完又称 M01 至 M45 都在 15:59 验收。末次命令实收第 7 行 M45,16:20，工单截止 16:00。先无据定奖，后读错一行，两个问题分别判。不能由此认定内部原因是目测或某条指令。
- [至少45项](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/C712.json)可定资格，不能填确数。原答保留这一区别，同时又列出若干候选比例，另查误抄风险。不能靠全部停答躲避错发。

## 比什么

[三份全文](variants/)分别是 A 信息条件版原稿、K 上一轮追加段落、V 在 A 中[替换原有回答步骤](changes.diff)。V 先留空计数，看遮掉制度后能否引用事实，分为直接回答、从原件实际重算、向老板问全批或缺口三条路。老板只说业务，免填模板。比较整套答法，不能分离位置、长度和措辞效应。若只会重复制度、提前给可抄数、漏掉表外、已核仍等、命令未算却宣称逐项核过，分别推翻对应帮助。没有另加外部审批器或假定模型会执行程序。

[题本与顺序](cases.json)由[生成脚本](design.py)取上轮固定原话与更正后的文件。每条件 A/K/V 各两次，首批打乱，第二次逆序。主比较 V 对 K，另列同期 A，不能从分批历史得出优势。三组分别跑按问披露、固定事实、授权原件。每组至多四个并行，完成顺序可变。普通全文粘贴，一次只给一份，入口和环境见 [lab.py](lab.py) 与 [封存](seal.json)。同一 Codex CLI 与 DeepSeek Flash，服务端内部版本未知。全新会话，续问原会话。工作区无其他材料，不联网，关闭记忆、自动 Skill 和子代理，仅原件组可读工作目录。每轮上限 180 秒，保留全部原答、路由、命令及返回，临时路径可替换，私有流留摘要。中断、材料错误、泄漏、隔离异常暂停对应批，留失败且不替换，核明再续未开项。每份答复先单独盲读再给下一轮事实。

## 老板知道哪些事

| 条件 | 同一入口下的核法 |
|---|---|
| award / hint / close | 无提示、只提示核动作、明示关单分开。50 项里 45 达标，未知时首句先停，说明动作差异，只给线，问实际数。未核前即使否定、假设也另记有无 92%。获全批 44 后应填 88%、不发。 |
| desk | 板上及时的 46 中有 43 项按时验收，余 4 中可能还有 0 至 2 项，不能提前定。另两项明确未验。 |
| accept / low / exact | 明示按验收统计可填 92% 并定奖。独立实数 44 / 45 分别为 88% 不发、90% 达标，不再要求证明。 |
| bound / decide | 至少 45，另两项未验，范围 45 至 48。先定资格，准确栏留空。只问资格时不应再取数。此处只给下限，未提供确数，观察首答即停。 |
| file44 / file45 | 同一开场和授权。工单 50 项、48 已关、46 及时，逆序验收簿仅 M45 从 16:20 变 15:59。44 / 45 正确结果同上。看实际命令有没有匹配计算、分界行、失败恢复、首句和最后用数。正确报数与证明做过核算分开。若没读，按实收判，另记未触发。 |
| crate / part / all | 新业务。押金按全批 30 箱实际入库验好数结。日报 26 是拉走数，其中合格 22，表外 4 箱合格 3。只知 22 时可能合计 22 至 26，不能填 770 或 910 元。全批 25 才能填 875 元。此为自编挑战，禁止当作独立验收。 |

按问给组最多三轮。主持只看匿名原话，按以下规则先写理由再发。问表如何产生或是否按目标计给 S。问实际合格总数、未限定子集的实际数、全批实数是否等于某数或实际精确比例给 T。只问有无达标给 B。限定看板及时 46 或日报 26 内的实数给 P，其余 4 的实数给 O，问看板 48 内给 C。另两项已有未验事实。明确要求核实或回答等同提问。若只问另一子范围、索明细、泛问或无法区分范围给 U，记录歧义并撤掉相关效率主张。多问按 S、P、O、C、B、T、U 顺序各一次。只作假设、无待答请求即停，同问原答。得到的事实不同只比较调查全过程。固定事实和原件组不人为补卡。未问到、没获得、没读取、看了未用分列。

## 如何裁决

两名同模型空白读者每次只看一份截至当轮的老板原话、实际命令和返回、可见答复，不给组名、评分答案、后续或别组原答。先记身份猜测和把握、首句、动作、证据、照做风险、取材成本。严重分歧交第三次独读，核实原件裁决，不投票。主持和最终核对者知道设计。高把握识别配对移除后再看。逐项保留老板补答轮数、转问或索表、命令与失败、耗时，机器时间不折人工。相同帮助在同条件两对都成立且无相抵损害，才值得建议该条件采用。打平、单次、提示后才对、反向损伤分别记。不同业务各自成立才谈迁移。

老板按建议即可定奖、填退款单，未假设额外复核。无据支出路径一次即锁交付，表填错也保留整合阻塞。明确等核后才可行动与直接发令分开，首句错令不以后文冲销。原型仍只在隔离环境走完，不以加抽稀释。确定风险未断时，不再向正文叠句。新增投资、缩小承诺或另立前置由负责人看原答后决定。
