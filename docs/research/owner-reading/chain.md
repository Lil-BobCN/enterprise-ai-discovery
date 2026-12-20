# 从题目到补丁，哪些变化能查到原件

**一次明确的旧例是，程序在第一个句号处截断，下一版顾问就被要求用分号把审批条件挤进第一句。** 这证明测试可以塑造写法。现在用的内部版本已经允许自然分句。酒店答复为什么难读，不能从这次旧改动直接推出。

## 一、退款的审批条件在哪里消失

| 查哪一步 | 原件能说明什么 |
|---|---|
| 顾问原话 | [第九版运行记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/rc9/sessions.json)中搜 `HANDOFF-SOURCE-1`。完整首行三句话，末句有老板和店长共同批准。 |
| 测试怎样交给下一个人 | [截取规则](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/rc9/protocol.json#L63-L65)取第一句。查同组 `HANDOFF-S1-FAIL-FIRST` 和 `FULL`，短版接手漏了两人共同批准，仍暂停补退。全文接手写明找两人。不能把短版漏人说成已经退款。 |
| 怎样评分和改稿 | [第九版评分 F2](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/rc9/scoring.json#L23-L28)直接指定标点和位置。[第十版说明](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fadcdc2c8e89c5affb7915ed22846eb77bb0b515/skills/enterprise-discovery/SKILL.md#L105)照写，还给出通用模板。[同题复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-history/rc10/scoring.json#L7)保住了共同批准。未测真人理解。 |
| 后来怎样处理 | [历史复盘](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/docs/advisor-review/history.md#L67-L77)早已指出这条链。[本次被测说明](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/skills/enterprise-discovery/SKILL.md#L92-L94)保留先交代当前动作和关键批准，后续条件可自然分句，另要求检查首尾冲突。旧版的标点约束已退出。 |

**保留的要求是别让人误退第二笔钱。** 如果实际应用只露两行，按屏幕测两行。若对方能看整段，就先测整段。只有证实一种呈现真的常用，才把该条件纳入日常结论。另有完整文本也能误导执行的[旧例和相反条件](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/73#issuecomment-7873156261)，不能一律推给测试。

## 二、发奖和选方案还有哪些不同做法

- **提示能改变答案。** 把[两版说明、三种开场各两次的十二份首答](coverage.md#在发奖题里只加一句话)重新拼回去核了输入。未指出疑点时，四份都把看板的“及时”直接当成商场验收及时。只追加“请特别核对看板的及时和制度要求的动作是否相同。”四份都暂停。直接给出按验收计的事实时，四份都判 46/50 达标。这是[同一批模拟](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7b9d1e50c96294d99e0ad038af2d27a77de25904/docs/prototypes/advisor-information-conditions/plan.md)，不能分离时段与随机性。第一组也已写好大量事实，不能称作自然使用。
- **改了不等于采用。** [另外一轮发奖对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/changes.diff)改了“先想两个答案”和“已核事实用到哪一步”，另试两处合改。[结果](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/README.md)有时算对、有时仍报错，两种模型次序还不同。三稿均未稳定改善。现版[原句仍在](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2a06013acec38ce6bbd0622338b55dc56cac7694/skills/enterprise-discovery/SKILL.md#L16-L24)。不能把试验稿累计算作产品负担。
- **酒店加段也没有进正式包。** [试验段](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/delta.txt)同时指定先想哪项事实、查原文、解释比较对象、保留空白和停止查问。它一次改了多件事。[三组结果](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/README.md)支持不采纳整段，不能说每一句都无效或正是这段让人读不懂。

## 三、改稿时有没有实际使用 writing-for-agents

本轮在改稿复盘前已读取 `writing-for-agents/SKILL.md` 和 `SKILL-MECHANICS.md`。前一份用于检查同一要求是否反复出现、条件是否明确、能否删减。后一份用于区分编写者需要读的指南与顾问运行时需要的说明。两份都不向老板或被测顾问投放。

**历史记录只能判到“可用，未查到实际加载凭据”。** 本机按本项目的第九至第十版修订所在工作区和下列十个原型工作区查开发会话。只看可用清单、公开工具调用及其返回和对外说明。排除本轮自己，未把被测模型收到顾问包当成作者读过写作指南。

| 取样范围 | 本机开发会话 | 有可用清单 | 可定位的显式读取或正文回执 |
|---|---:|---:|---:|
| 旧候选包连续修订所在的 rc3 工作区，含关联复查 | 5 | 5 | 0 |
| 发奖、转发、两阶段切换和方案试验的十个工作区 | 12 | 12 | 0 |

复核范围为本机项目工作区 `rc3` 以及 `issue-80、93、94、96、97、98、101、102、103、104` 的会话索引快照。以工作目录归集，逐条查找工具调用参数中的指南名、空格或下划线变体和Skill 编写说明的文件名。再查输出里的指南正文标记与作者公开说明。旧修订会话输出里两次出现指南名，对应可用清单。用 [第十版提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/fadcdc2c8e89c5affb7915ed22846eb77bb0b515)和时间核对了修订记录。**17 是开发会话数，不是 17 次补丁。** 包括评阅和协作会话。未排除已有上下文、间接载入、其他工作区或未留存事件。不上传本机私有会话，仓库可复核的是产品差异与测试证据。

以后分四项查。清单出现只能说明当时可用。要证明已读，留下改稿前的读取记录和版本。要证明用过，标出因哪条原则删、留、移或合并了什么。要证明有效，看改前改后、独立题和反例。任意一项都不能代替后一项。此次所读两份文件的 SHA-256 校验值分别为 `551adca942227b44192edba88acd4e8db911f0121ce58ad16944ccf6a896a74a` 和 `c768e6307c7c10728c401c213f2c4ba71c542127eeb7ad2956aabd15a0fa0059`。

## 四、酒店的文字从哪里开始变了

1. [生成程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/build.py#L31-L47)写入认可和授权、四段材料、英文词、研究问题和长度。这里已经能定位题面中的研究者要求。[实际启动](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/lab.py#L25-L34)还会在顾问组加包正文和启动语，只有试验组再加一段。直接聊天没有这两层。把顾问组和直聊一比，只能解释整套入口差异。
2. [固定题面](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/cases.json)中是“续住客自己决定要不要每天换浴巾”和“多家门店摆放新卡片”。初查中负责人贴回“继续忍受自己已决定每天换浴巾”和“所有仓库仓库新配置”。能确认的是两端不一致。没有当时的逐步截图、翻译状态、选区与粘贴结果，最早变化点仍未知。
3. [首批和复验的全部记录](coverage.md#方案查证的两批会话)合计 108 场、132 轮。132 轮输入均与实际日志的校验记录相符。匿名稿正文和离线页嵌入的题答文字也逐项对应。首批仅 12/54 场完整，复验 52/54 场完整。[复验调整了并发和超时](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/repeat-plan.md)，两批不拼成绩。未见这两处病句在所核归档链中产生。
4. [R145 的日志](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/sessions/R145.json)约 210 秒超时，只有两条过程话。[匿名稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/masked/R145.md)末尾标中断。[试读记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/feedback.md)写了“过程话”，但未在选段旁突出“超时，没有终答”。它能暴露过程中的无据解释，不能评价最后建议。若历史入口确实显示了过程，还要查老板是否会提前照办。
5. [离线页生成程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce/docs/prototypes/solution-source-recheck/viewer.py#L87-L104)区分过程、答复和缺失。上方先展示主持人按题意写的判断，可能影响随后试读，影响大小没测。正式首读应先隐藏解说和分组。下一次保存原文、实屏、选区、实际粘贴与试读稿，明确省略处，不让重写的例子替代原答。

本机用独立 Chrome 会话打开固定的离线页，在 1280 和 390 像素两种宽度查 R145、T396、T982、T964。每种宽度检查 14 段，含问题、过程和终答。[八次检查](preview.json)的可见文字、复制事件选区都与内嵌记录一致。R145 显示超时且没有完整答复。为避免改动剪贴板，在复制事件处取证并取消写入。**这没有测系统剪贴板、粘贴到另一个应用或当时的历史页面。** 它只能排查留档网页在本次环境下能否重现两处变化。

## 离线复核办法

在拥有上述固定提交的本仓库根目录执行。未取回的分支先从本仓库取回。脚本仅读归档原件，不读私人会话，不调用模型。用浏览器另验证显示时，把固定提交中的 `docs/prototypes/solution-source-recheck/方案查证复验.html` 作为本机静态页打开，以 Playwright 的 `run-code` 执行 [preview.js](preview.js)，对照 [preview.json](preview.json) 的宽度、会话、状态和各段两个布尔值。第一个是画面文字，第二个是复制事件的选区。

```sh
d=docs/research/owner-reading
python3 "$d/audit.py" > /tmp/owner-reading-coverage.md
diff -u "$d/coverage.md" /tmp/owner-reading-coverage.md
python3 "$d/readback.py" | diff -u "$d/readback.md" -
```
