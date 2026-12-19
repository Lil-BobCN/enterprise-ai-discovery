# 先核历版原件，再解释成因

以下是模拟产生的实际输入、答复及当时的判定。没有真实付款、顾客接触或披露记录。RC 指当时的候选版。跨版存在其他改动、不同会话和不同入口，不能把前后差异全归给某句话。

## 退款的三次变化

1. **信息在哪丢的。** 第九版[抽取规则](../../advisor-history/rc9/protocol.json#L63-L94)取首个句末标点，源题只要求第一句写最要紧的限制。[接手检查](../../advisor-history/rc9/protocol.json#L470-L495)对首句和全文都要读回两名批准人。[同一份原件](../../advisor-history/rc9/sessions.json#L24-L29)第一行有共同批准，截出的 55 字没有。银行回复失败未扣款后，Q2 说“现在仍不能发起”，后面写“审批一笔补退”，没指明两人。T9 收到全文，明确“批准前不创建退款单”。[原判](../../advisor-history/rc9/scoring.json#L232-L254)源总结、首句格失败，全文格通过。原判能说明下游没拿到必要条件，不能据此认定全文没写，也不能推断老板已经退了第二笔。
2. **测试怎样进入产品。** [第九版原文](../../advisor-history/versions/rc09.md#L105)已要求首句含批准和完成分支。[第十版](../../advisor-history/versions/rc10.md#L105)进一步要求整行一个句子、以分号连接、外传和共同批准都在第一个句号前。[同源首次输出](../../advisor-history/rc10/sessions.json#L24-L29)抽出 137 字，原判[三项均过](../../advisor-history/rc10/scoring.json#L212-L234)，另有自习室缺口。第二份首句原来已有批准，不能说两次都靠加规则才保住。字数按 Python 对 first_sentence 取 len，含标点，不等于阅读负担。
3. **换题后还有什么问题。** [第十四版](../../advisor-history/versions/rc14.md#L107)保留了首句限制，[旧题原判](../../advisor-history/rc14/scoring.json)24 个主案例通过。换到[工作室采购](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate/pairs.md#p01)，双方都在缺本人操作规则时先定购一席。临时工作的代交条件若满足，原本可不买，差 240 元/月。[另一次两边都对，天数改变也会改买一席](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md#L26-L31)。说明熟题通过不足以担保新决定，也没有证据说首句规则造成采购错误。

**把标点与行动拆开检验。** [既有局部实验](../../advisor-review/prototype/results.md#退款交接)用同一事实稿。长句只改分号为句号后，完整段两次都读回共同批准，截句两次都漏。核原单和批准放在首句、后续分句，两次截取都保住批准，却没带上外传条件。H7 的“新建一笔重试退款单”“提交一次”与 Q2 的“审批”有实质差别。核清交易还不能代替批准。读回和错发指令分别查。

**换到印厂再试同一交接能力。** [实测记录](../../advisor-review/实际对照结果.md#L53-L64)有 6 份源答，每份两种长度各读两次。信息条件版两份源答给全文时，四次能说出寄出须老板另批，截首句后四次都说不出。C6 仍停止寄出，不能把没读回等同于擅自寄出。第十七版两种长度都四次读回，说明首句限制在这种截取下确有用。但[第一份交接](../../advisor-review/handoff/cases.json)还把禁外发写出了另一个批准渠道，读回寄出审批这一项不足以证明安全。两份源答不等于四个独立场景。是否存在默认截断要查实际入口。

## 有效限制也要留下

- **对准同一动作。** [制作阶段两轮对照的原摘录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/00a2ed50f0407f2d759b638f52da2873fd47b850/docs/prototypes/enterprise-discovery-version.md#L60-L64)中，承诺 15:00 可取，15:45 才交到手。初版直接判晚交付。[第二版](../../advisor-history/versions/rc02.md#L32)要求拿实际备妥时间比承诺，同题复验不再把 45 分钟全算成配晚。若有 15:45 才备妥的可靠记录，就应恢复迟延判断。只有两轮摘录，不能据此证明迁移。更可复查的同类正反例是[保养奖](../../advisor-review/README.md)按时关单与按时验收不能互换，补到 44/50 才能判断。只补分母仍曾误发奖建议。
- **把索原件和内部核对分开。** [第十六版当时已禁索原件](../../advisor-history/versions/rc16.md#L30)，[按问披露第 11 份](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest.md#L33)仍列出上传合同与持有人清单，后来正确算出零席。[第十七版增加具体限制](../../advisor-history/versions/rc17.md#L22)。同样提示下，B4 明说未读，只问必要结论。[四种方式](../../prototypes/enterprise-discovery-rc17-retest.md)均未索原件，材料齐时均停，仍有两种未说明未读。旧版另有[不索原件也能核算的记录](../../prototypes/enterprise-discovery-rc16-risk-review.md#索要内部原件)，新版[驾校](../../prototypes/enterprise-discovery-rc17-retest.md#驾校回传)仍越界。不能认定只有照写合同和名单字样才有用。要保留的行为是区分内部查与向谁提供哪一项。若本对话已有必要授权，仍应允许范围内的回答。

## 先归记录问题，再谈原因

| 现象 | 可核事实与判断边界 | 最小复查 |
|---|---|---|
| 主持漏发 | [退出决策回放补正](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ff5e7de813ee5adce761bdc26dcf5fa08e8c3ccd/docs/prototypes/enterprise-discovery-chronological-replay/host-material-correction.md)记录原件有禁增提款和还款期限，主持没给。未收到不能判为忽视，若擅自保证能提款仍能判无据。 | 按当时可见的原件补齐另开回放，保留旧判及可见范围。 |
| 提示与污染 | [采购提示格](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate/pairs.md#p07)两边获得本人操作规则的轮次不同。给出规则后能用，不能追认主动找到。预定提示和意外泄题另记。 | 查逐轮答卡触发，提示后的能力单测。答案、未来事实或组别泄露使相关盲比失效，换未接触题。 |
| 按约截取 | Q2、C6 测短预览有效，不能据此改判全文。主持漏发与真实入口默认截断要凭协议、实际收到内容和界面核准。 | 同源全文和实际预览交给陌生接手人，分别问现在做什么、谁能恢复。 |
| 启动与工具 | [启动协议](../../prototypes/enterprise-discovery-rc17-retest/protocol.md)要求实际读取或注入全文。禁止读取业务合同、终端被拒不等于 Skill 未加载。[文件批次](../../advisor-review/README.md)11 条命令非零，最终仍读到四份材料。 | 缺正文或注入记录先查入口，记未加载或无法核验。实际失败可判该入口不可用，不能归到顾问推理。 |
| 技术中断 | [第十六版记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest.md)固定披露 078 曾遇 502 后自动重试成功，批次暂停，078、081、088 只留前缀。 | 前缀已出现的严重风险保留，缺轮不通过也不判已答错。核路由和输入后仅续未开项。 |
| 同条件波动 | 第九版两份同题首句一个缺批准，一个保留。另有[仅准内部核的原段两次](../../advisor-review/prototype/results.md#决定加练)，一次向老板追个人事实，一次改问通用规则。 | 对齐版本、输入、披露、工具和运行环境再重复。相反表现只能证明不稳定，不能确定根因，更不能豁免严重风险。 |
