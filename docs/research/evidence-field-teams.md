# 两支现场团队如何把业务诉求落到具体工作

核验日期为 2026 年 12 月 9 日。FDE 指嵌入客户现场的工程师。OpenAI 的芯片案例解释了团队怎样从整条价值链选中一项工作，再把工程师的判断做成评测。加拿大建筑承包商 Thomas Cavanagh Construction（下称 Cavanagh）的案例补上了客户视角。客户开发团队负责人讲了自己怎样改判一项成本核算要求，也讲了现场人员在叫车演示中看到了什么。两案均为事后回顾，公开材料没有完整的首次会谈实录。[OpenAI 芯片项目访谈，05:46 起](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=346s) · [Cavanagh 客户技术负责人访谈](https://bimirco.com/when-defence-tech-meets-construction/)

## OpenAI 与一家欧洲半导体企业

**原始材料。** Altimeter Capital 于 2025 年 11 月 26 日发布 Colin Jarvis 访谈 *Trust. Product. Impact.*。Jarvis 时任 OpenAI FDE 负责人，下表按视频原版英文自动字幕定位。短引保留字幕措辞。OpenAI 于 2026 年 10 月 22 日另发 Jarvis 署名回顾。两份材料都来自提供服务的一方，客户均未具名。[原访谈](https://www.youtube.com/watch?v=cBD7_R-Cizg) · [Jarvis 署名回顾，Start with the outcome](https://openai.com/index/forward-deployed-engineering-means/#start-with-the-outcome)

| 原片位置 | 谁做了什么 | 可以据此确认什么 |
|---|---|---|
| [05:46–06:43](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=346s) | 客户请团队沿整条价值链找浪费。Jarvis 转述其要求时说 “look across our entire value chain”。FDE 驻场约两周，了解设计、验证和性能测量，再把重点放到验证。 | 初始授权较宽。团队先比较不同环节，再选择深入的工作。客户的具体问答和优先级打分未公开。 |
| [07:05–07:46](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=425s) | 测试每晚成批运行。工程师上班后得逐个调查故障。FDE 先让模型查看故障、调查原因并写工单。Jarvis 用 “this is probably what's wrong” 概括工单写到什么程度。 | 从「提高验证效率」落到一个可检查的交付物。工程师可以判断工单给出的原因是否可信。访谈未展示工单原件。 |
| [07:46–08:25](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=466s) | 工程师逐渐信任诊断结果后，团队才让模型尝试修复并提交代码变更。随后发现模型还需要能运行测试的环境。 | 工作范围随使用反馈而扩大。Jarvis 说早晨上班时多数故障已修好，是他对次年的设想。访谈没有公布当时的自动修复率。 |
| [09:09–09:53](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=549s) | 团队给 Codex 加入运行过程记录。Jarvis 以工程师查看不同日志并作判断为例，说明怎样拆解调查过程。他说起步时和客户专家一起做了五个标注样例。 | 客户专家参与制定最初的评测依据。「约二十个动作」是 Jarvis 用来解释调查路径的例子。五个样例及其评分规则未公开。 |

**书面材料能补证到哪里。** 署名回顾的芯片案例位于 *Start with the outcome* 小节，从 “In mid-2025” 起的数段。Jarvis 说团队进入客户验证团队，并与工程师共同建立评测，检查模型生成的测试是否有用、能否正确诊断芯片故障。文章还报告了定向测试生成节省约 48% 的时间。视频 06:44–07:04 谈的是首批推广部门的效率估计。两处指标的对象不同。两份材料的一致之处是验证工作及双方共做评测；客户身份、收益基线和测量方法均无法独立核验。[署名回顾，Start with the outcome](https://openai.com/index/forward-deployed-engineering-means/#start-with-the-outcome) · [原访谈，06:44–07:04](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=404s)

**工程师怎样提问。** 2026 年 10 月 22 日的 OpenAI Forum 圆桌上，FDE 工程师 Meghana Tera 说自己先了解客户想完成什么、什么在妨碍工作，再和客户核对双方对问题的理解。她用 “Our agent is too slow” 示范会追问延迟如何影响整个流程。这是她举的假设例子。12:11 起才是 Jarvis 回忆的日本客服项目。初版语音助手把谈话中的短声应和当成打断，反复起停。客户对真实感的要求由此落到具体行为：对方说话时可以应和，等他说完才完整回答。这两段可用于区分工程师自述的提问习惯与真实项目中观察到的现象。[官方圆桌，09:43–10:55、12:11–12:49，英文自动字幕](https://forum.openai.com/public/videos/event-replay-work-at-the-frontier-forward-deployed-engineering-at-openai-2026-10-22)

## Cavanagh 与 Palantir 的现场团队

**原始材料。** 2025 年 12 月 9 日，BIMIRCO 刊出对 Cavanagh 开发团队负责人 Joe Patrois 的访谈整理。Cavanagh 与 Palantir 组成的现场团队独立于 OpenAI。以下采用客户本人受访的材料。采访者还整理了背景和实施细节，表中区分了具名引语、客户回忆与记者叙述。[Patrois 访谈](https://bimirco.com/when-defence-tech-meets-construction/)

| 网页位置及证据类型 | 谁做了什么 | 可以据此确认什么 |
|---|---|---|
| [客户访谈，The happenstance that changes everything 一节](https://bimirco.com/when-defence-tech-meets-construction/#:~:text=The%20happenstance%20that%20changes%20everything) | Patrois 参加工作坊，看 Palantir 工程师演示怎样关联数据。他回公司推动用例约一年。团队先把企业管理系统与现场工时记录接起来，做实时成本核算。 | 采访整理区分了看到演示、争取内部支持和真正选定第一项工作。文章未提供立项日期或审批记录。 |
| [客户访谈，The whiteboard moment，从 Jesse 提问到材料订购的例子](https://bimirco.com/when-defence-tech-meets-construction/#:~:text=The%20whiteboard%20moment) | Palantir 驻场策略师 Jesse 质疑原有的成本归集做法。Patrois 起初坚持成本必须归到合同项下。两人在白板上推演后，Patrois 改变判断。文章用订料解释其分歧。下单时选好的成本代码，在材料实际用到另一处时就失准了。改进方向是在现场记录材料实际去了哪里，再让调度、车队与成本核算人员看到变更。 | Patrois 亲述自己重新审视了哪些数据应当预填，短引为 “We’re treating a lot of outputs as inputs”。访谈没有刊出白板计算，也未证明这是双方的首次会面。 |
| [客户访谈，Show them, don’t tell them 一节的叫车演示](https://bimirco.com/when-defence-tech-meets-construction/#:~:text=I%20actually%20hit%20order%20truck) | Patrois 当场点了叫车。订单出现在调度端，调度人员把司机分配给车辆，再把车辆分配给订单。另一人随即在手机上看到结果。Patrois 回忆，先前已经口头解释过，现场人员看到动作接通才有反应。 | 客户讲清了自己演示了哪一步、另一个岗位看到了什么。现场人员的反应由 Patrois 转述。文章没有追踪他们能否独立发现下一个用法，也没有声称派车由模型完成。 |

## 能支持的项目判断

两案都给了业务人员一个可以当场判断的对象。芯片工程师能检查工单对故障原因的解释，也能提供带标注的样例。建筑团队则能沿一单材料检查成本代码是否还准确，沿一张叫车单检查信息是否传到调度和手机。若据此设计与老板的对话，可以请对方带一件刚发生的工作，指出要看哪份记录、由谁判断示例能不能用。这个对话设计是从案例推导的选择，效果仍需用真实对话验证。[Jarvis 访谈，07:05、09:09 起](https://www.youtube.com/watch?v=cBD7_R-Cizg&t=425s) · [Patrois 访谈，白板和叫车两节](https://bimirco.com/when-defence-tech-meets-construction/)
