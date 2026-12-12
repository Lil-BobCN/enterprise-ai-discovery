# 低压影响生产时，什么信息改变了调查方向？

[不套用已有模型，真实项目中哪些信息让顾问改变了下一步？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/26)｜D1、D3｜独立初稿

只比较工厂为稳定生产请人调查供气异常的过程。这里的顾问是做现场评估的压缩空气审计人员，不是 FDE。依据[公开材料边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/8)，区分公开图表、作者复盘与企业同期记录。只从 `72b6b29:docs/research/public-enterprise-ai-cases.md` 提取表格首列去重。已知地图目标和术语，未读旧规则和地图决议。作者已知结局，本稿是按事件重排，不是盲测。

## 逐次判断

每行先读左栏，右侧才揭示新增记录。中两栏均转述该行所列原件；引号内是作者原文，不是客户原话。末栏全是研究者推断，备选动作不是项目史。页码为刊印页。psi 是压力单位，cfm 是每分钟立方英尺。两厂均无可核对的客户逐字稿、具名核实人或老板确认记录。

### A　乳品厂：两台机组运行仍有低压，管内还有水

[A 原刊，2019-11，Ron Marshall，Marshall Compressed Air Consulting，第 38–42 页](https://www.airbestpractices.com/sites/default/files/magazines/2019-11/CABP_2019_11November_LR.pdf#page=38)。厂方请人评估并为未来设备定规模。只跟到问题核实。A1→A2 是读同批记录的逻辑顺序。A3、A4 是另两条线，彼此先后未知。

|当时已知、缺什么及为何查|实际动作与新增记录|判断变化、核实边界|当时也可做什么；如何检查|
|---|---|---|---|
|A1（38–39，Pressure and Power Profile）厂内人员怀疑流量太大，管道送不过来。单看车间低压分不出哪里开始降。|审计人员在机组出口、干燥机后、低压区域记录压力，同时记录两台机组功率。图 2 三处压力“track each other”。|作者确认低压，但不支持所测管段或干燥机有明显压降。不是员工撤回说法。|也可先向当班人员取异常时刻，再对齐历史曲线。只给一个点时不能排除沿途损失。|
|A2（39，Low Pressure Impacts Productivity）三处一起降，是否一直供应不足？这决定调查整班还是少数时段。|报告比较需求和运行机组能力。峰值 1,190 cfm，超过两机能力的情况只占 2% 时间。低于 100 psi 导致停机用的是“reportedly”。|作者把全厂低压主要归于峰时供需缺口。停机因果仍是转述。没有逐次配对表。|也可从停机记录反查同刻压力。要同时找低压不停机、停机不低压的时段；不能把 2% 当停机率。|
|A3（41–42，Poor Local Connection Practices Revealed）员工特别指出一台机器。全厂解释是否覆盖它？|该机记录显示主管到支管下引处无明显损失。再往后可见塑料软管。作者写“likely”，并要求对照机器峰时需求进一步分析。|前段有记录，最后一段只有怀疑。没有披露运行时末端读数，也不知道员工是否认可。|可先取这台机器工作时的入口记录。若没有，停在最后一个实测点，不把目视印象写成结论。|
|A4（40–41，检索 manual drain）另见手动排水口微开。它是异常的起点还是应对动作？|访谈提示有人想缓解管内积水。进一步检查发现 75 马力机组的湿储气罐排水失效，罐内几乎满水。|作者解释为该机大流量时带水。访谈只提示动机，没说明谁开的、是否有逐次带水记录。|也可先查积水与操作的时间，再问当班人。检查是否把事后应对误写为最初原因。|

### B　加拿大玻璃钢客车零件厂：工具变慢、停转，单件加工时间变长

[B 原刊，2016-03，Ron Marshall 代表 Compressed Air Challenge，第 39–44 页](https://www.airbestpractices.com/sites/default/files/magazines/2016-03/CABP_2016_03March_LR.pdf#page=39)。只按该版排顺序，不用其他报道填空。

|当时已知、缺什么及为何查|实际动作与新增记录|判断变化、核实边界|当时也可做什么；如何检查|
|---|---|---|---|
|B1（40–41，Load Increase、Salvaged）机组设到 140 psi，主管仍常低至 80 psi。扩大供应能否解释全部表现？|厂方先启用旧机，出现故障。记录显示峰时既有上游部件间约 20 psi 压差，也有需求超过供应。又加一台旧机，关键模具处仍不好用，遂请审计人员。|厂方尝试未消除症状。没有证据说顾问主持了前段，也不能据此否认峰时缺口。|可先定位哪台工具、何时停转。不能把设定值与另一个时刻的读数直接相减当同段实测。|
|B2（41，Compressed Air Audit Finds Excessive Pressure Differential）初始记录支持冷却器堵塞和控制器异常。它们是否足以解释工具问题？|文中称处理这两处后“did not completely solve”工具问题。调查转到用气端，在工具最终连接前比较静止与工作状态。|上游问题没有被推翻，改变的是它能解释多少。没有说明谁判定剩余症状或减少多少。|也可从一开始同时查工具端。只要能比较同一工况下原症状是否还在，就不要求先做上游处理。|
|B3（41–42，图 2 前后）同一入口，闲置时读数是否代表工作时？|静止 118 psi，工作 44 psi，额定 90 psi。沿连接回查到软管和接头，作者称计算与压差相符。|支持该工具运行时入口压力不足。计算细表、逐件工时与客户对问题陈述的答复未见。|可先查已有带载记录；只有静止读数时不能判正常。两种状态之差不等于同时测出的两点压差。|

## 对照、反查和停止位置

- A1 的同向变化让调查转向峰时供需；B1 同时有供需缺口和沿途损失。两种解释能共存。A3 到了支管就没有实测支持，B3 则多了运行时入口读数。**相同的局部怀疑，在一家该停在待查，在另一家可缩小到具体工况。** 不能把 B 的答案交给 A。A4 提醒先问可疑操作发生前出了什么事。
- 反查“先查末端”和“只看增容”。[2014-01-31，Don’t Ignore the Basics，Poor Performance、P1 to P3 及 second test](https://fluidpowerjournal.mediaos.pro/dont-ignore-basics/) 记工具供应商因投诉联系审计人员，复测后生产人员不愿撤掉试验布置。这是被转述的反应，不是客户签认。[2016-02-08，The Dirty 30，special test](https://fluidpowerjournal.mediaos.pro/the-dirty-30/) 直接叙述工具测试，未证明现场跳过上游。[2021-04-01，Paul Heney，True story](https://www.fluidpowerworld.com/how-do-you-select-compressed-air-hose-sizes/) 写三个接头，B 写四个；2014 版写 60 英尺，B 写 50 英尺一段。总长与分段可能不同。按玻璃钢、44 psi、工具等重合保守合并，不拼出统一配置或唯一时序。
- [Sanmina，Oswego 电路板厂，美国能源部技术案例，第 2 页 Project Overview](https://www.compressedairchallenge.org/data/sites/1/media/library/casestudies/sanmina.pdf#page=2)：员工要求增容，公司转请独立顾问评估。高流量时一处降到 76 psig，报告称避免了增购。与 A2 的峰时缺口对照，诉求不能替代测量。政府项目摘要没有逐轮反馈，不能证明顾问按什么先后排除增容。
- [杭州山立，海宁企业空压站，2026-06-12，01 现场诊断、02](https://www.hzsljh.com/news/yongqiboazhang-151.html)：六台设备运行三年后多台异常。供应商称受邀实测后查到换热管损坏、气水互窜。可与 A4 比较水气异常，不等于相同流向或相同原因。未给中间读数、排查顺序和客户每轮答复。“多轮技术沟通”不能证明客户核实了原因。备选是向厂方索取首份异常记录与对应检测单，缺两者不能还原改判。

后见信息隔离：A 表 1 的 52% 是估算。B 第 43 页报告工具工作时达到 90 psi，第 44 页是多项改动合计，不能归给单项或当产量证据。海宁成效是销售方自述。均不据此选择方案。未核实延期、整项失败或实际经营净影响。

## 取材记录和移交

2026-12-13（上海）公开网页检索。英文 `pressure audit initially thought pressure drop data logging`、`site:airbestpractices.com "further investigation" low pressure`、`site:compressedairchallenge.org pressure measurements plant consultant`。A 单篇页面未能直接打开，核对原刊整期和图注。两篇同刊同作者，含现场图表，但没有证据确认作者就是每次记录的执行人。咨询服务与节能推广有展示收益的动机，不能算两个独立团队复证。中文 `空压站 节能诊断 现场测试 压力 企业 泄漏 实测` 追到山立原文，有设备销售利益。

反查客户与原件：`fiberglass "44 psi" Manitoba Hydro customer cutting tool`、`"milk products" "190 cfm" dairy plant customer Ron Marshall report`（均排除原刊域名）、`site:sanmina.com Oswego compressed air plant audit`、`海宁 山立 250立方 换热器 干燥机 验收 招标`（排除山立域名）。未取得匹配的客户复盘、会议纪要、实测原表、现场演示或逐轮访谈。匿名厂无法可靠锁定客户；不猜企业名。未联系企业、未查私有系统或付费档案。可比转折和相反结果已出现，到此停止。若要核实客户是否改口，需经作者或服务方联系厂方具名当班负责人，获授权后按匿名设备号和相对时间对齐原始曲线、停机单及反馈原文，保留工况，去掉人名和商业标识。

归纳集增量（含别名及同项目转载，不作独立留出）：A＝Milk Products Plant／food processor；B＝Fiberglass Parts Plant／Canadian bus parts／上述三篇疑似同案；Sanmina＝Oswego PCB；海宁＝山立六台 250 立方零气耗干燥设备。另接触检索摘要，不作过程证据：食用油厂合并气路、豆类种子加工厂、金属制品厂控制器、苏州计量院在线诊断、东莞复盛 PCB、北岳汽车零部件、AIRScan 电力公司。匿名同厂关系未定，后续按特征排重。
