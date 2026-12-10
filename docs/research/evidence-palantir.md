# Palantir 怎样与客户发现业务问题

核验日期为 2026-12-09。Palantir 为 AIP Bootcamp（实操工作坊）设定的目标，是让客户与工程师在五天内把一个业务用例做出来。坦帕综合医院（Tampa General Hospital，以下简称医院）提供了另一项可追溯的实践。医院已有明确任务，要在旧服务停止前重建脓毒症工作流程。护士与工程师一起查看实际工作时，又发现了原工具可以改善的地方。两份材料没有将这项六周的医院项目列为 Bootcamp。[工作坊材料，第 7 页](https://investors.palantir.com/files/Palantir%20Q4%202023%20Business%20Update.pdf#page=7) · [医院负责人演讲，官方分段录像](https://www.youtube.com/watch?v=q4bHiM-eePs)

## 工作坊让谁做什么

**服务提供方的设计说明。** Palantir 官网用 “From 0 to use case in 5 days.” 概括活动。2023 年第四季度业务更新第 7 页补充了参与方式，客户可以 “build live alongside Palantir engineers”。该页列出三个目标：理解 AI 能用在哪项关键业务中，在 AIP 中开发初步用例，让将来使用它的人上手。这里的五天是活动目标。材料没有给出同一位客户从提出问题到选定用例的对话记录，也没有说明五天后是否投入日常使用。官网未标发布日期。[官网首屏和五天活动目标](https://www.palantir.com/platforms/aip/bootcamp/) · [2023 年第四季度业务更新，第 7 页](https://investors.palantir.com/files/Palantir%20Q4%202023%20Business%20Update.pdf#page=7)

## 坦帕综合医院怎样发现原工具还缺什么

**谁参与、花了多久。** 在 2024 年 9 月的 AIPCon 5 上，医院首席医疗官 Peggy Duggan 和首席质量官 Laura Haubner 回顾了合作过程。Palantir 官方活动页将这段演讲列为 “A Forward-deployed Approach”。Duggan 回顾工程师怎样了解护士的工作时说，他们会 “work side by side with our rapid response team nurses”。这句短引见完整直播转录 02:19:34。[Palantir 活动页](https://www.palantir.com/aipcon/) · [医院演讲分段录像](https://www.youtube.com/watch?v=q4bHiM-eePs) · [完整直播 02:19:34](https://www.youtube.com/watch?v=n0fHTATIjSc&t=8374s)

下表按完整直播计时。已核对 Palantir 活动页和分段录像入口。引语、分钟和演示细节依据完整直播的第三方转录，本次未逐句复听音轨。[完整直播](https://www.youtube.com/watch?v=n0fHTATIjSc) · [带时间戳的转录](https://readray.ai/zh/notes/palantir-aipcon-20251112/aipcon-5-september-2024-livestream)

| 完整直播位置 | 医院负责人描述的事 | 对需求发现的意义 |
| --- | --- | --- |
| [02:18:54–02:19:24](https://www.youtube.com/watch?v=n0fHTATIjSc&t=8334s) | 旧服务即将停止。医院与 Palantir 一起界定任务，从确定初始范围到将流程投入使用，共六周。 | 客户进场时已有任务和期限。六周涵盖实际部署。 |
| [02:19:31–02:20:03](https://www.youtube.com/watch?v=n0fHTATIjSc&t=8371s) | Duggan 回顾，工程师花时间和护士一起检查已有流程。护士可以直接告诉工程师，怎样改会让自己的工作更方便。 | 管理层能说明服务必须续上。一线护士能指出旧做法的哪部分值得改。 |
| [02:21:43](https://www.youtube.com/watch?v=n0fHTATIjSc&t=8503s)；[02:23:12–02:23:29](https://www.youtube.com/watch?v=n0fHTATIjSc&t=8592s) | Haubner 演示时提到，护士过去要翻查病历。团队希望时间线提前显示下一项要做的事及剩余时间，原先等到超时才提醒就晚了。 | 「需要提醒」有多种实现方式。临床团队说清了提醒要在什么时候出现，工程师才有能检验的设计条件。 |

**客户方后续确认。** 医院在 2026-09-22 的公告中写道，“Tampa General developed the Sepsis Hub”，并说明医院通过与 Palantir 的合作开发了该系统。它属于医院的护理协调中心，用于汇集实时临床数据。这个来源能确认项目名称、合作方和实际用途。此次公告的主体是另一项诊断技术，对早期需求讨论没有补充记录。[医院公告，文末以“The integration of MeMed BV builds on”开头的一段](https://www.tgh.org/news/tgh-press-releases/2026/september/tampa-general-hospital-adopts-host-response-technology-to-advance-sepsis-care)

**证据边界。** 可以据此研究一个具体动作：请一线使用者指出，上一次提醒出现时，自己还来不来得及行动。这样能把「想要提醒」澄清为具体时机。这是从医院案例推导的提问。两位负责人回顾了合作过程，公开材料未提供当时的提问原话，也未追踪参与者能否将做法独立迁移到另一项业务。
