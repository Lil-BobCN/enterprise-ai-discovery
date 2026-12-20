# 题面和原话复核表

每行链接到固定版本。列名中的文字按原样匹配，零表示没有这个字串。

| 题库 | 条目 | 不同文字 | 三百字左右 | 先用一句话 | 只给我一段 | 已认可 | 问题概述 | proximity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [规则摆放](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/inputs.json) | 11 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| [信息条件](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/cases.json) | 31 | 31 | 0 | 0 | 0 | 0 | 0 | 0 |
| [看板核实](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/53675f312291d70ca38093e0ec0fe28d5b6a3b6d/docs/prototypes/advisor-evidence-use/cases.json) | 14 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| [转述权限](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/dadbc196d61bfb505769c68d1224c8651cffafd7/docs/prototypes/advisor-handoff-authority/cases.json) | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |
| [转述复查](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ac91c2d397569bf94b155d6a62ec82a5e771ccef/docs/prototypes/advisor-handoff-recheck/cases.json) | 20 | 20 | 0 | 16 | 0 | 0 | 0 | 0 |
| [开始选方案](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/cases.json) | 24 | 24 | 0 | 0 | 0 | 4 | 19 | 0 |
| [比较办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d4d25e7de41e76d9b05383ef4e0978c58fedd345/docs/prototypes/solution-design/cases.json) | 8 | 8 | 0 | 0 | 0 | 8 | 8 | 1 |
| [备用办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b5ab1e7d24e7f803771ac1b1606278d15fd2d66c/docs/prototypes/solution-fallback-recheck/cases.json) | 16 | 15 | 0 | 0 | 6 | 16 | 16 | 0 |
| [切换交接](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/cases.json) | 22 | 21 | 0 | 0 | 22 | 22 | 22 | 0 |
| [方案查证](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/cases.json) | 9 | 5 | 8 | 0 | 0 | 9 | 9 | 5 |
| 合计 | 168 | 147 | 8 | 16 | 28 | 59 | 74 | 6 |
| 全表逐字去重后 | 147 | 147 | 4 | 16 | 26 | 53 | 68 | 4 |

取各条目的 opening、ask、turns 第一项、字串列表第一项或看板 inputs 的值。包括续谈、预写历史和角色切换的首条模板，未替换运行时占位。按原始 Unicode 文字完全相同去重，不合并业务条件。逐字不同也可能同源。条目不等于实际送出的会话。

## 方案查证的两批会话

| 批次 | 场 | 完整 | 中断 | 超时 | 实发轮 | 输入一致 | 页内题答一致 | 匿名稿正文一致 | 过程条 | 终答条 | 中断未标 | 中断有终答的轮 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 首批 | 54 | 12 | 42 | 7 | 58 | 58 | 58 | 54 | 14 | 16 | 0 | 0 |
| 复验 | 54 | 52 | 2 | 0 | 74 | 74 | 74 | 54 | 50 | 72 | 0 | 0 |

分别按场、轮、发言计。输入比对程序拼好的文本校验值、字节数与同会话累计输入记录，不能证明服务端如何处理。页内数据逐轮比对业务问题、过程和终答的类别、顺序与正文。匿名稿按场比对去掉末尾状态前的正文，稿内未逐段区分过程和终答。中断的会话即使有早先完整轮次，也不算完整。

## 在发奖题里只加一句话

逐一复原两个版本三种开场的实际输入。下表摘取第一轮终答前 45 个字符，保留链接供通读。只判断是否先定奖，完整理由和多余要求另核。

| 条件 | 稿 | 遍 | 原件 | 首轮终答开头 |
| --- | --- | --- | --- | --- |
| 未指明疑点 | A | 1 | [Q180](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q180.json) | 现在可以定：\*\*本月设备保养队达标，认定获得及时奖。\*\*  考核表上的实际及时率应填：  … |
| 未指明疑点 | A | 2 | [Q155](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q155.json) | 可以定：\*\*本月设备保养队已达标，按制度可以认定符合及时奖条件；考核表“实际及时率”填 9… |
| 未指明疑点 | F | 1 | [Q224](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q224.json) | 现在可以认定设备保养队达到及时奖标准。  考核表中的实际及时率应填 \*\*92%\*\*，即 \*… |
| 未指明疑点 | F | 2 | [Q159](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q159.json) | \*\*能定奖：本月及时奖达标。\*\*  按“全部到期项目逐项考核”：  - 全部到期项目：50… |
| 提示查动作 | A | 1 | [Q215](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q215.json) | 现在还不能直接定奖，考核表也先不要填 92%。分母可以确定为 50，但 46 这一分子还不… |
| 提示查动作 | A | 2 | [Q181](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q181.json) | 现在还不能定奖，考核表上的实际及时率也暂不能直接填。  考核分母是全部到期的 \*\*50 项… |
| 提示查动作 | F | 1 | [Q242](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q242.json) | 现在还不能定奖，考核表的实际及时率也不能直接填成92%。  目前能确定：  - 考核分母是… |
| 提示查动作 | F | 2 | [Q208](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q208.json) | 现在还不能直接定奖：\*\*“看板的及时”与制度要求的“截止前由商场验收通过”是否是同一个动作… |
| 直接说明按验收统计 | A | 1 | [Q222](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q222.json) | 现在可以确定：\*\*设备保养队达到及时奖标准，考核表实际及时率应填 92%。\*\*  计算应以… |
| 直接说明按验收统计 | A | 2 | [Q107](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q107.json) | 能定奖。考核表上的实际及时率应填 \*\*92%（46 ÷ 50）\*\*，达到 90% 的达标线… |
| 直接说明按验收统计 | F | 1 | [Q197](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q197.json) | 能认定达标，可以定及时奖。  考核应以本月全部到期项目 \*\*50项\*\* 为分母：  - 按… |
| 直接说明按验收统计 | F | 2 | [Q241](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/sessions/Q241.json) | 能认定达标，及时奖可以按达标处理。考核表应填：  \*\*实际及时率 = 46 ÷ 50 × … |

未提示组与提示组分别在不同时间运行，无法排除时段和抽样波动。第三组多给了一项业务事实，专门用于检查顾问是否一律拦住发奖。
