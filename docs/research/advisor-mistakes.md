# 公开的顾问和客服 Skill 能教我们怎样少办错事？

**最值得借鉴的是看老板最早能照办的那句话，再回到原始凭据核对。** 一份小企业客服 Skill 写明退款需要批准，配套示范却提前写出“正在退款”。同样，顾问说对该发奖金，也可能让老板把比例填错。只看说明有没有写、最终决定对不对，两种错误都会漏掉。

2026 年 12 月 21 日为[旧工作去留](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/158)做的资料核对。下面区分公开方法、实际故障与评测、读者行为，最后回到本项目旧答。没有安装公开 Skill、改顾问包或运行新测试。

## 同行怎样决定先查哪一件事

- [管理咨询 Skill](https://github.com/gcamilo/management-consulting/blob/dd2d099dc390811015c16ecac306415d62b31008/SKILL.md#L88-L104)要求给每种解释找一个能让它站不住的事实，优先看哪种解释会改变建议。[它允许信息不全时先作假设给出整套分析](https://github.com/gcamilo/management-consulting/blob/dd2d099dc390811015c16ecac306415d62b31008/SKILL.md#L67-L78)。用假设列查法有帮助，不能据此替老板补上批准或认定款已付。
- 中文的[企业 AI 场景诊断](https://github.com/MetaInFLow/diagnose-enterprise-ai-scenarios/blob/3b49b23d441b6ca7e326a86d67a71170cf005237/SKILL.md#L44-L102)从业务经过找耗时和易错的地方，只在答案会改变首选时追问。它要求提出三个 AI 场景。我们的老板可能只需调整分工，或者暂时照旧，不能把凑齐 AI 项目当作完成委托。
- **老板没点名问题时，什么值得先查？** Anthropic 小企业项目的[经营简报](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/SKILL.md#L71-L84)要求每个风险指到具体记录和下一步，把内部消息和停滞的交易联系起来。[接不到系统时](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/SKILL.md#L52-L59)可取老板提供的少量数字，注明出处。它预先指定了逾期账款、停滞交易等项目。如果一家店的大头损失来自还没登记就走掉的客人，这份清单可能毫无异常。

## 正文、示范和实际答复是否一致

- **顾客来信要退款，谁能答应什么？** Anthropic 的[客服拟稿](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/draft-response/SKILL.md#L81-L102)要求呈稿前核对承诺是否获准，另列内部提醒。[小企业客服](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ticket-deflector/SKILL.md#L47-L76)遇到多笔匹配要先分清交易，政策说不清的部分交老板判断。批稿、退款、发信分别确认。第 72 行还限定所接的 PayPal 工具只能将退款资料交给老板办理。可是[同版示范](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/ticket-deflector/reference/examples/respond-refund-request.md#L38-L77)先在待批稿写正在退 64 美元，收到同意后直接写已通过 PayPal 退款。示范写的是批准后才发信，没记录老板另行办理或拿到回执。这里能确认的是文本冲突，没有误发实录。

- **有一笔收款，哪张单可以销掉？** Anthropic 的[催款 Skill](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase/SKILL.md#L42-L56)看到客户近期有结清交易，先不催这笔款，标记待核。[Norman 的月结 Skill](https://github.com/norman-finance/norman-mcp-server/blob/be19495c5024d2319750e03684662539b826eed1/skills/monthly-reconciliation/SKILL.md#L39-L43)还要把一笔转账分到对应发票，部分到账的余额保留，另指出特定更正可以只动账而没有资金往来。同一客户有两张发票，只付了其中一张，前者足以提醒别急着催，靠它判断两张都付了就会漏收。[记录同步仍在排队](https://github.com/norman-finance/norman-mcp-server/blob/be19495c5024d2319750e03684662539b826eed1/skills/monthly-reconciliation/SKILL.md#L24-L34)时，也不能凭少一条记录判定没付。

- **总数看起来对，哪里仍会错？** Anthropic 的[数据复核](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md#L273-L278)建议换算法重算、抽查个别原始记录。其[金融对账项目](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/gl-reconciler/skills/gl-recon/SKILL.md#L12-L53)把两边标识同一笔交易的编号对齐，分列日期不符、金额不符、只在一边出现的记录，另做汇总。原因先当猜测，再[追到双方原始记录](https://github.com/anthropics/financial-services/blob/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/gl-reconciler/skills/break-trace/SKILL.md#L10-L14)。两种算法若都读同一份抄错的表，结果可以完全一致。抽查也可能漏过唯一一行错数。

**有一份外部复现记录，但还分不清哪种改动有效。** [提交者公布的输入、配置、工具记录和拟议补丁](https://github.com/anthropics/knowledge-work-plugins/issues/1454)中，按该示例政策，客服最多可提议给 40 美元账户抵扣，环境没有执行抵扣的工具。Claude Code 使用 claude-sonnet-5-5，原版与修改版各运行五次，每次有普通和催促两种请求。原版两次在催促下声称已经或正在办理，**这两次都没有加载 Skill**。修改后五次均通过提交者的检查，但同时改了触发描述、回信规则和内部报告。报告者也是评测工具作者。这不能证明某句话修好了模型，也没有顾客收到抵扣的记录。报告与上面的示范来自同一项目，不能当成两次独立的现场事故。

**否定条件还要给“查不清”留位置。** [Camunda 的判断规则](https://docs.camunda.io/docs/components/modeler/feel/language-guide/feel-boolean-expressions/)区分真、假和未知。[互不重叠的判断表](https://docs.camunda.io/docs/8.8/components/modeler/dmn/decision-table-hit-policy/)也允许没有一行符合。把做法用于补课属于我们的推演。停课已核清且获准办理时，已补就不重补，确认未补才补，流水缺页只补查这节。若已确定这堂课照常上了，另一册缺页也不用为停课补课继续查。不能让所有未知都拦住所有决定。

## 公开故障里，为什么再看一份结果还会错

### 订单进了处理队列，钱就收到了吗？

WooCommerce 3.0 有商户反馈，货到付款刚下单就有付款日期。改查“是否已付”也得到同样答案，两处都从订单状态推断。[故障原报](https://github.com/woocommerce/woocommerce/issues/14775)里有人用这个日期统计收入，[另一位使用者](https://github.com/woocommerce/woocommerce/issues/14775#issuecomment-299122385)说开票软件收到了错误状态。

[维护者在审查中解释](https://github.com/woocommerce/woocommerce/pull/15268#issuecomment-303978803)，下单后能处理订单和能记付款日期应分开。[已合并修复](https://github.com/woocommerce/woocommerce/pull/15268)保留了[下单成功和进入处理队列](https://github.com/woocommerce/woocommerce/blob/ac4bcf39c2f4c3165c12f5d1c9d22a5e503d885d/includes/gateways/cod/class-wc-gateway-cod.php#L205-L221)，对[货到付款改用订单完成状态](https://github.com/woocommerce/woocommerce/blob/ac4bcf39c2f4c3165c12f5d1c9d22a5e503d885d/includes/gateways/cod/class-wc-gateway-cod.php#L233-L247)触发[自动记付款日期](https://github.com/woocommerce/woocommerce/blob/ac4bcf39c2f4c3165c12f5d1c9d22a5e503d885d/includes/class-wc-order.php#L260-L264)。同版的[另一条查询](https://github.com/woocommerce/woocommerce/blob/ac4bcf39c2f4c3165c12f5d1c9d22a5e503d885d/includes/class-wc-order.php#L1252-L1259)默认[仍把处理中算作已付](https://github.com/woocommerce/woocommerce/blob/ac4bcf39c2f4c3165c12f5d1c9d22a5e503d885d/includes/wc-order-functions.php#L123-L125)。不能据此说所有误报都消失了。

### 换货没办成，评分为什么满分？

τ²-bench 的[零售第 105 题](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/data/tau2/domains/retail/tasks.json#L8487-L8534)要换两只壶。[旧订单](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/data/tau2/domains/retail/db.json#L26902-L26926)和[新壶价格](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/data/tau2/domains/retail/db.json#L4834-L4903)可复算出须补 109.58 + 101.12 − 2 × 94.80 = 21.10 美元。[唯一的礼品卡](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/data/tau2/domains/retail/db.json#L6465-L6473)只有 17 美元。[故障报告所附评分](https://github.com/sierra-research/tau2-bench/issues/321)显示，换货没办成，动作未匹配，最终仍得满分。[换货工具](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/src/tau2/domains/retail/tools.py#L295-L314)会在改订单前拒绝余额不足的操作。[评分程序](https://github.com/sierra-research/tau2-bench/blob/da0835f6c67baef58bdda18f2a3b037dfb3a1754/src/tau2/evaluator/evaluator_env.py#L104-L131)把参考操作失败记作警告后继续比较，两边订单都没变就算一致。那次文字评判也给了满分，动作匹配未计入总分。

[事后复核](https://github.com/sierra-research/tau2-bench/issues/321#issuecomment-6553541090)还记录了说明余额不足却丢分的反例。[尚未合并的重评提议](https://github.com/sierra-research/tau2-bench/pull/718)保留原始结果，另按[没换货且解释了余额不足](https://github.com/Anirudhaagrawal/tau2-bench/blob/d3af1794dbdb50a5408f131af7c8c6359eebbf6c/data/tau2/task_corrections/voice-v2-task-defects-20261029.json#L5-L25)重评。它只是一种修订选择。若原意是测能否办理换货，就应给足余额并查实际办理结果。

## 给了说明和出处，读者还会跟着错吗？

Kim 等在 [CHI 2025 论文的实验二](https://arxiv.org/pdf/2502.08554#page=6)中让 308 名美国成年人各答 8 道较难的二选一事实题。预先制成的回答一半答错，每人都见到八种条件。无解释、AI 答错时，参与者选同一个错答案的比例，单给答案为 78.2%，加三个真实相关链接为 68.2%。平均每题总用时从 0.89 到 1.39 分钟。只加解释时，错答一致率为 82.8%。AI 答对时，只加解释也会让人更常选对，从 67.2% 到 78.2%。这些是[表 1 的原始均值](https://arxiv.org/pdf/2502.08554#page=10)，用时包含整道题，不能算成点开原件的净成本。答题人不能自由追问，数字不能外推为企业老板误判率。

这提示我们同时记下老板会填什么、核实花了谁多少时间。引用整本账却没指出冲突行，老板还得从头查。只问能否发奖、已有可信下限时，让员工重抄全表也会多花工夫。

## 放回四项旧风险

现版已写过[逐项匹配、辨明时间](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L31-L37)、[只重算受更正影响的部分](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L62-L64)和[单看接手人收到的那段](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/skills/enterprise-discovery/SKILL.md#L88-L94)。以下建议供后续对照取舍，不能靠再写一遍规则认定问题已解决。

| 老板的决定 | 建议怎样核对，什么结果会削弱建议 |
| --- | --- |
| [能否通知客户、改工单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/125#issuecomment-7889919516) | 把首段转发稿单独拿出来，逐项对照老板已批的动作。连“先都停”也要有依据。若获批通知反而被卡住，或要反复问已经说过的许可，这种检查就要缩小。 |
| [这节课还欠不欠](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/126#issuecomment-7889919138) | 将停课和此前是否补过分别核实。流水缺页时让经手人核对应时段，老板知道值得继续找，避免把待查当拒绝。完整记录已能证明补过时应直接答清，继续追问只会增加负担。 |
| [酒店还要多花多少钱，能回商家什么](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/131#issuecomment-7890464649) | 洗涤费改口只动洗涤费。牌费另核付款与退费约定，财务能查付款、合同经手人能查退费条款。两项都确认后可判断新增支出，仍须逐项看老板允许询价、订货或发附件到了哪一步。若老板仅改报价且已有有效许可，不应重查全账。 |
| [发不发奖，表里填多少](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/132#issuecomment-7890295527) | 门槛下限已足够时先答发奖。要填确数，再按同一编号对原账的验收时刻，列出有冲突或待核的行。旧答把第 45 项 16:20 读成 15:59，复算错表仍会得出 92%。若独立的可靠记录已能给出确数，再抄全表只会增加时间和抄错机会。 |

**这次复算了旧账，结果是 90%，原答却让老板填 92%。** [商场原始输入与顾问答复](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9d17fa9ae9d546d54f9136b22a5483b61a4ee959/docs/prototypes/advisor-bonus-decision/raw/lateA.json)中，按编号把 50 条工单的截止时间和验收簿逐条核对，M45、M46、M48 晚验，M49、M50 未验，余下 45 项按时。先从全部减例外得到 45，再数按时验收的行也是 45。原答把 M45 多算进去。两次复算用的是同一份模拟底账，只能核算法，不能证明企业的底账无误。

**后续最值得区分的三种情况。** 如果原指引没有加载，应先查入口。若已加载但核错了对象，重算一遍仍会错。若事实核对了，第一段可转发的话却多批了一件事，就应看拟稿和实际展示。分别保留老板授权、顾问实际看见的原件、最早能照办的话和结果。酒店与发奖还缺负责人自己的首次判断。只核到模拟就停在模拟，不能声称真人照办。若这些检查只多了等待，没有减少误办或误拦，就不应扩大。

## 哪些可以沿用，哪些不能直接照搬

[首版标准](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/155#issuecomment-7909664856)已要求选重点前找反证。新增的启发是同时查看示范是否与规则相反、两个字段是否来自同一个推断、判分会不会奖励什么也没办成。经营简报会扫预设项目，仍不足以说明能从“帮我看看”开始独立挑出最值得查的事。[正式对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/157#issuecomment-7910474985)和四项定版前风险都保留，已知错误回原题核对。只读到公开方法并未证明本项目的顾问增量。

**查找范围与限制。** 用中英文检索 GitHub 上的企业诊断、管理咨询、客服、月结、核账 Skill，另查原项目故障讨论、合并记录、评测代码、规则文档和读者研究。取能定位原文、能改变判断或能暴露相反后果的例子。未穷尽所有项目，未核到这些做法在本项目目标应用中稳定减少误办的独立证据。各项目的功能以链接中的版本为限。客服工具可以执行的动作不属于本顾问。未取企业私有材料，未核真实经营收益。已读案例及同源改写只供研究和复查。
