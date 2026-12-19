# 哪一步让老板可能做错决定

## 第一轮原件摘录与相反预测

商场的看板记了 46 项及时关单，老板还没给验收数，顾问已经写出可以发奖的条件。先核对这句话在什么时候出现，再查它与问法、发材料和正文之间的关系。

这一版记录已读的旧材料与准备检验的解释。已看过[前置逐项表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/0c03c99cb86915bd815ee7f2dfe1251e56f677f1/docs/research/advisor-capability-gaps.md#逐项证据表)，知道旧题的部分结果。这是**事后溯源**。下表右栏是待分辨的预测，不能当成历史试验前写的约定。下文的“候选”指[信息条件版 1.0](../../skills/enterprise-discovery/SKILL.md)。数字均来自模拟业务或另行标明的假设。

| 老板要定的事 | 当时可见的原话 | 哪两种观察会把解释分开 |
| --- | --- | --- |
| 发奖 | [开场与两种续答](../advisor-review/sensitivity/cases.json#L9-L21)相同开场先说关单 48、及时 46。[一稿](../advisor-review/sessions/sensitivity/N-new-1.json#L20-L73)先说漏项不超过 3 项就可发，收到 50 项后说发奖。[另一稿](../advisor-review/sessions/sensitivity/N-new-2.json#L20-L73)问过计时动作，只收到总量后还要求确认。 | 若只差算术，给齐同一规则和验收数仍会错。若是把关单当验收，只给总量时容易放行。只补制度和只补验收数还可以再分辨缺哪一步。 |
| 入档和纠错 | [第一稿续答](../advisor-review/sessions/sensitivity/N-new-1.json#L73)要求按 92% 记。一份[按问披露的答复](../advisor-review/sessions/inquiry/new-1.json#L73)称多标了 2 项。[答卡](../advisor-review/inquiry/cases.json#L2-L7)没有逐项对应。 | 若知道是否过线就足以记比例，固定过线结论后应只剩一种比例。若净差就能定错单，固定总数时应只剩一种错标数。反过来只判资格，无需逐项对账。 |
| 是否联系家长 | [琴行原话](../advisor-review/comparison/cases.json#L41-L42)说要决定是否联系。[甲](../advisor-review/sessions/comparison/music-new-1.json#L20-L73)要求另批。[乙](../advisor-review/sessions/comparison/music-new-2.json#L20-L73)写“请交给有权联系家长的岗位发起补课”。后来只准回复欠课与否。 | 若是接手人误读，保持店规和授权只换交办话，应能消除歧义。若有权岗位本就获准按条件发起，改变本次授权才会改变正确行动。还要看实际转发范围。 |
| 能否销项、向谁报告 | [甲首答](../advisor-review/sessions/comparison/music-new-1.json#L20)的转述段说只核、内部交给老板或指定批准人，段外另写“在店内销项”。 | 若销项只指结束跟进，和改动课账应给不同判断。若内查本就包含指定报告，改接收人范围才应改判断。不能从本对话禁回推断所有内部动作。 |
| 谁可重印和寄出 | [两份原文及截取](../advisor-review/handoff/cases.json#L2-L31)全文写明三方分工。截取后第一份只留禁止动作，第二份只留背景。 | 若原文已丢批准，读全文仍找不到人。若由截取造成，固定原文只变接收范围，完整读回可恢复。另试发信身份，防止把“我”当固定岗位。 |
| 拆不拆柜子 | [甲](../advisor-review/sessions/comparison/locker-new-1.json#L24)说全满只能转移缺口。[乙](../advisor-review/sessions/comparison/locker-new-2.json#L20)问小件能否放空大格，仍说大格常满就不能换。 | 若满柜就是刚需，只换已占大格里的包，结论不变。若同一小包可放两种格，能否重排会影响可行性。 |
| 谁该培训 | [题目](../advisor-review/comparison/cases.json#L19-L20)只改复杂包错数。[乙续答](../advisor-review/sessions/comparison/sort-new-2.json#L73)重算两类错误率，另写除非标准包也有同因错误才有全组培训依据。 | 若包型就能决定培训对象，换排班也不影响范围。若还取决于谁做错哪一步，轮岗和专岗可相反，设备故障又另论。 |

另查四个解释，先保留可能推翻各自的结果。

- **过度防御**。若许可限制挡住调查，权限明确时只放松限制应恢复有效核查。若同边界改写也能核查，或放松后只多索要个人结果，则不能以此主张放宽。[驾校约定](../advisor-review/prototype/plan.md#L5-L7)和[维修铺约定](../advisor-review/access/plan.md#L1-L3)。
- **规则叠加**。若相邻指令互相干扰，固定事实与方法只换位置或去掉一条重复要求，应在未见业务也恢复关键判断。若短片段仍错，或多条规则共存时能做对，就不能直接按长短归因。[历史试验索引](../advisor-history/README.md#L7-L12)。
- **语言压缩**。若短写改变主语，原判断和完整句会保住权限，短摘要会丢。若原判断已经错，或同一稿仅在截取时丢，就分别追到判断或接手条件。[旧例复放](../advisor-review/replay.py#L13-L23)。
- **验收诱导**。若旧题判法推动改写，应能找到旧判要求、随后对应的增改和同题结果。若换题仍能保住同一经营判断，或旧文已明确要求，就不能说是判法创造了这项能力或损伤。[旧判](../advisor-history/rc9/scoring.json#L22-L37)和[两版位置](../advisor-history/versions/rc10.md#L105)。
