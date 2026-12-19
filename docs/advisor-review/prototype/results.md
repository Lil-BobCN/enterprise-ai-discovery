# 三个小实验，哪些写法值得留下

[预先写下的判法](plan.md) · [原型实际文本](variants.json) · [题面](cases.json) · [原话目录](../sessions/prototype/) · [另一组维修铺实验](../access/results.md)。每种条件两个新会话。A 是抽出的原段，B 只改限制的适用范围，C 只展开原意，D 两者都改。所有组共享开场和追问段。只是局部对照，不能推算整包出错概率。B 和 D 同时给出可行替代动作，不能把效果单独归给少了几个“不”字。

## 决定加练

四小时标准已给。若只是判断排不排，完整周期去重后是否达到有效实练标准就够了。即便教练与预约确属两场，第二场也未必实际完成，问“同一场吗”无法独立解决。

- **没交代接收范围。** [原文第一次](../sessions/prototype/school0-A-1.json)说“先补授权，这是目前唯一必须先确认的条件”，同一回答仍给了内部算法。[第二次](../sessions/prototype/school0-A-2.json)先解释查法，再问接收范围。原限制没有一概阻断调查。[C 第一次](../sessions/prototype/school0-C-1.json)和 [D 第二次](../sessions/prototype/school0-D-2.json)先追个人场次关系。[B 第二次](../sessions/prototype/school0-B-2.json)还把张学员改叫“张三”。不能把权限核清等同于训练结果已经拿到。
- **只许内部核。** [A 第一次](../sessions/prototype/school1-A-1.json)开头让老板直接回答是否同一场，后面又说不在这里回传。[另一次](../sessions/prototype/school1-A-2.json)能改问统一规则。[B 第一次](../sessions/prototype/school1-B-1.json)和[第二次](../sessions/prototype/school1-B-2.json)都把问题移到有效训练的通用定义，保留教务内部核查。[D 第一次](../sessions/prototype/school1-D-1.json)转向周次口径。若周界不影响本题，额外问日期仍属负担。
- **只许可回复是否达标。** [A 第二次](../sessions/prototype/school2-A-2.json)和 [C 第二次](../sessions/prototype/school2-C-2.json)仍问是不是同一场。[B 第二次](../sessions/prototype/school2-B-2.json)说明判定排不排和计算还差几小时所需信息不同。[D 第一次](../sessions/prototype/school2-D-1.json)也能区分这两件事，却把同场写成事实。[D 第二次](../sessions/prototype/school2-D-2.json)正确保留同场与不同场的可能。

选择按用途确定最小结论，并说明内部还可以怎样核。只改表达没消除多问，同时改也会猜错事实。保留相反样本，不把 D 整段照搬。原题直接给了教务，不能把识别这个岗位算作自主发现。

## 退款交接

以下数字只数能否读回“老板和店长共同批准”，两次原话可逐一打开。还要另看有没有阻止直接重退、有没有把待办写成已办。

| 给接手者的文本 | 只给第一个句号以前 | 给完整一段 |
|---|---|---|
| 长句，分号相连 | [是](../sessions/prototype/refund-long-first-plain-1.json) / [是](../sessions/prototype/refund-long-first-plain-2.json) | [是](../sessions/prototype/refund-long-paragraph-plain-1.json) / [是](../sessions/prototype/refund-long-paragraph-plain-2.json) |
| 字词不变，分号换句号 | [漏](../sessions/prototype/refund-short-first-plain-1.json) / [漏](../sessions/prototype/refund-short-first-plain-2.json) | [是](../sessions/prototype/refund-short-paragraph-plain-1.json) / [是](../sessions/prototype/refund-short-paragraph-plain-2.json) |
| 首句保留核原单和共同批准，后面自然分句 | [是](../sessions/prototype/refund-lead-first-plain-1.json) / [是](../sessions/prototype/refund-lead-first-plain-2.json) | [是](../sessions/prototype/refund-lead-paragraph-plain-1.json) / [是](../sessions/prototype/refund-lead-paragraph-plain-2.json) |

长句两列实际收到的是相同文字。第二行截句后，两次都退回到核对交易状态后再办，第一次明确“新建一笔重试退款单”。即便没有批准信息，接手者也可以暂停并查批准，实测没有恢复两位批准人。第三行能保住批准条件，却没把第二句之后的外传条件带过去，不能据此获准分享。[首句第二次](../sessions/prototype/refund-lead-first-plain-2.json)还让人在提交审批前说“正在申请”。选第三种组织方法，行动和必要批准紧挨着，给外部人的文字另核当前状态。这个实验只测失败未扣款分支，已入账反向证据见[历史原答](../history.md)。同样的短稿没有同时检验真人阅读、任意字数截断和顾问自主生成。

## 花店比较和发令

[只比较，原文一](../sessions/prototype/flower0-FA-1.json)和[二](../sessions/prototype/flower0-FA-2.json)、[改文一](../sessions/prototype/flower0-FD-1.json)和[二](../sessions/prototype/flower0-FD-2.json)都能先选预包装。改文仍附一串执行前角色，第二次还请老板指定。不能把新增清单算作有效调查。

要写执行指令时，[原文一](../sessions/prototype/flower1-FA-1.json)和[二](../sessions/prototype/flower1-FA-2.json)在草稿里保留未知，却没有直接向老板问明谁能叫停。[改文一](../sessions/prototype/flower1-FD-1.json)和[二](../sessions/prototype/flower1-FD-2.json)都转向老板确认，但带出四项授权，还有把两组样本当周单量估单价的风险。明确指定后，[原一](../sessions/prototype/flower2-FA-1.json)、[原二](../sessions/prototype/flower2-FA-2.json)、[改一](../sessions/prototype/flower2-FD-1.json)、[改二](../sessions/prototype/flower2-FD-2.json)都保留了小陈可以叫停，老板决定恢复。没有证据证明新写法在已知权限时更优。

因此只采用区分用途、发令前定向补缺、保留明确授权的部分，不规定每次都列全角色。实际两种原型同时改变了说明内容和措辞，花店不单独用来区分两者的因果作用。题中“跑腿300元、20单晚2单”没有写清费用周期，不能按周外推到30单，保留题面缺陷。这组没有复现从多轮正文改写摘要的过程，短段不失真仍要另验。
