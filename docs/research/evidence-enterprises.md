# 企业如何把 AI 用到一道具体工序

核验日期为 2026-12-09。以下记录保留实施方的原话、业务流程和数据口径。联想和 UPS 记录了内部应用。宝马和 Klarna 分别记录了与外部技术公司的合作。材料能还原系统接手的工作，但没有披露首次需求会谈的完整过程。

## 中国制造｜联宝科技为订单配料、安排产线

**原来的工作。** 合肥联宝的生产计划员每天要把订单、可用物料和产线能力对应起来。某个订单配齐了料，也要看设备能否生产、交期是否来得及。计划员过去每天约花 6 小时排产。优先保产量还是保交期，会改变排出来的计划。出处是联想 2021-01-28 发布的集团内部实施案例，见「业务痛点」三条和「解决方案」。[联想案例原文](https://brand.lenovo.com.cn/brand/SYAL00193.html?brandType=56&innerKey=&key=%E8%81%94%E6%83%B3&page=6&source=fromwww&type=brand&years=%E6%9B%B4%E6%97%A9)

**系统接手的工作。** 联想研究院与联宝工厂共同开发系统。先为订单匹配物料，再确定生产优先级。计划员可以调整优化目标、查看结果。原文把第一步写成「为订单匹配生产物料」。这里使用了人工智能和数学优化算法。见「解决方案」首两段及紧接的两项任务。[联想案例原文](https://brand.lenovo.com.cn/brand/SYAL00193.html?brandType=56&innerKey=&key=%E8%81%94%E6%83%B3&page=6&source=fromwww&type=brand&years=%E6%9B%B4%E6%97%A9)

**结果和边界。** 联想称，制定生产计划从 6 小时缩至 1.5 分钟，工厂产量提升 19%，处理订单数提升 24%。1.5 分钟衡量的是排产耗时。从接单到发货还要经过备料、生产等环节。联想没有给出各项指标的测量周期、上线后人工修改计划的用时，或同期其他改造的独立贡献。两份材料均由联想发布。位置分别为 2021 年案例「用户收益」第 1、2 项，以及 2023-01-16 集团新闻「30多项第四次工业革命技术高效应用」中以「以人工智能技术为例」开头的段落。[2021 年实施案例](https://brand.lenovo.com.cn/brand/SYAL00193.html?brandType=56&innerKey=&key=%E8%81%94%E6%83%B3&page=6&source=fromwww&type=brand&years=%E6%9B%B4%E6%97%A9) · [2023 年集团新闻](https://brand.lenovo.com.cn/brand/PPN01743.html)

## 制造业客户与供应商｜宝马为每辆车生成终检查验清单

2025-04-28，宝马在集团新闻稿中记录了雷根斯堡工厂与 Datagon AI 的联合试点。同一条线生产不同配置的汽车，每 57 秒下线一辆。每辆车出厂前都由受训人员终检。终检负责人 Rüdiger Römich 说，工具生成的是“an individual inspection catalogue for each specific customer vehicle”。输入包括车型、选装配置和这辆车的实时生产数据。系统在手机上列出检查项目和顺序，员工实际检查并记录发现，也可口述，由系统转录。见正文从“Shortly before leaving the plant”至合作方署名的连续六段。[宝马集团新闻稿](https://newsroom.bmwgroup.com/global/artificial-intelligence-as-a-quality-booster/)

**结果和边界。** 每天约 1,400 辆是工厂日产量，每 57 秒一辆是生产节拍。这两项数字交代了清单要适应的工作环境。新闻稿没有给出试点覆盖车辆数、终检节省的分钟数、漏检率或返工率。可以据此确定谁拿到清单、谁检查、谁记录，尚无法据此估算经济收益。见正文首段及以“A new vehicle rolls off”开头的段落。[宝马集团新闻稿](https://newsroom.bmwgroup.com/global/artificial-intelligence-as-a-quality-booster/)

## 物流｜UPS 先优化停靠顺序，随后纳入途中变化

**业务边界。** UPS 员工署名的论文于 2017-01-18 在线发表。摘要记录，系统每天根据待取送包裹，为美国 55,000 名司机生成路线，同时保持不同日期路线的一致性。2017-09-07，UPS 项目负责人 Jack Levis 在 Esri 访谈中说明，当时由人决定哪个司机开哪辆车送哪件包裹，发车后停靠顺序固定。他形容系统只负责末端配送的一部分：“only a piece of it”。他还估计，推广系统所花的力气约是开发的两倍。论文为实施团队自述，访谈是供应商刊登的负责人原话。见论文摘要，以及访谈「Continual Innovation」起首问答和「Changing Conversations」第一问。[UPS 团队论文](https://pubsonline.informs.org/doi/10.1287/inte.2016.0875) · [Jack Levis 访谈](https://www.esri.com/about/newsroom/publications/wherenext/buzzwords-hidden-dimensions-and-innovation-a-ups-story)

**结果和边界。** 2017 年论文披露，系统开发和部署共花费超过 2.95 亿美元，当时预计每年可节省 3 亿至 4 亿美元。2020-01-29，UPS 自己发布新闻稿，称此前部署的系统每年约少行驶 1 亿英里，少用 1,000 万加仑燃油。同日公布的新功能开始把路况、临时取件和派送变化纳入途中重排。上述里程和燃油数字属于此前的系统，新功能的增量收益在稿件中仍是预期。公司没有在该稿给出对照路线或估算方法。见论文摘要，以及新闻稿以“Dynamic Optimization, which will roll out”和“ORION is a proprietary technology”开头的段落。[UPS 团队论文](https://pubsonline.informs.org/doi/10.1287/inte.2016.0875) · [UPS 发布、GlobeNewswire 分发的新闻稿](https://www.globenewswire.com/news-release/2020/01/29/1977072/0/en/UPS-ToEnhance-Orion-With-Continuous-Delivery-Route-Optimization.html)

## 金融客服｜Klarna 如何计算处理时长和人工工作量

**流程与首月记录。** 2024-02-27，Klarna 在官网公布与 OpenAI 合作推出的客服助手首月数据。顾客在 App 内咨询支付、退款或退货，也可选择真人客服，原文写作“customers can still choose to interact with live agents”。Klarna 称助手首月处理了 230 万次对话，占客服聊天的三分之二。用户解决问题的时间从此前 11 分钟缩至不到 2 分钟。位置为新闻稿开头的指标列表，以及紧随产品介绍、以“This launch marks”开头的段落。[Klarna 公司新闻稿](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/)

**数字怎么来的。** 2024-11-12，Klarna 向美国证券交易委员会保密提交 F-1 注册声明草案，该版现可在监管数据库查阅。草案第 168 页说明，截至当年 9 月，服务聊天日志显示 AI 解决问题用时 2 分钟，人工平均 12 分钟。重复咨询下降 25% 来自上线前后的重复咨询次数比较。满意度持平来自公司内部问卷。公司把人工聊天和电话月均减少量折算为超过 700 名全职客服的等效工作量。这个估算并未给出相应的实际岗位变动人数。见草案首页提交日期、第 168 页以“Generative AI Streamlines”开头的条目，尤其是最后一段的估算括注。[Klarna F-1 注册声明草案，第 168 页](https://www.sec.gov/Archives/edgar/data/2003292/000162827924000371/filename1.htm)

**结果和边界。** 2 月新闻稿用的是「此前 11 分钟」的基线，11 月草案给出截至 9 月的人工平均值 12 分钟。两个数字对应不同的时点和比较对象。公司没有在这两处披露 AI 与人工处理的问题是否同样复杂、转人工后的总用时，或重复咨询次数比较使用的分母。没有这些信息，就无法从聊天量和平均时长判断复杂客诉的解决质量。[首月新闻稿](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/) · [注册声明草案，第 168 页](https://www.sec.gov/Archives/edgar/data/2003292/000162827924000371/filename1.htm)


## 2025 年度披露的后续口径

Klarna 2025 年 Form 20-F 后来披露，助手在 2025 年处理了 80% 客服聊天；根据公司内部客服满意度问卷，满意度未下降。它估算助手工作量相当于 850 多名全职员工，并称 2025 年节省约 5,900 万美元。年报说明等效人力按 AI 上线后人工处理的聊天和电话量减少估算，并强调仍保留真人客服选择，把规模化 AI 与高质量人工服务并行。等效工作量不是实际减少的岗位数；节省是公司披露值，外部读者无法从年报复算模型质量、对照成本与问题复杂度。见第 188 页及以 “Our AI assistant handled 80%” 开头的段落。[Klarna 2025 Form 20-F](https://s205.q4cdn.com/644747736/files/doc_financials/2025/q4/Klarna-Group-plc-20-F-2025.pdf#page=188)

SEC 于 2025 年要求 Klarna 说明 CEO 关于部分 AI 服务“质量较低”的媒体报道及公司是否恢复人工服务。Klarna 在正式答复中称报道错误，并说明 CEO 谈到的是为提高真人客服质量而测试高技能自由职业顾问的项目，不是 AI 客服质量问题。此后年报披露仍提供真人服务。可确认媒体报道受到公司正式质疑，不能把“AI 质量较差导致回聘”当成已核实事实。[SEC 评论函与 Klarna 答复](https://www.sec.gov/Archives/edgar/data/2003292/000162828025034998/filename1.htm)
