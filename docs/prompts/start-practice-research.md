# 换一个对话，接着研究人与 AI 怎样共同解决问题

**开新对话时，从研究总图进入。** 在同一个仓库里把下面这一行发给 Codex，无需粘贴以前的聊天。

```text
$wayfinder https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/185
```

先看[总图](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/185)的最新决定和开放工作。若已有可开始的议题，沿依赖关系接一项。若只剩待澄清的方向，先带着实例和建议同负责人讨论。已经关闭的地图供回查。

## 我们在研究什么

> 从现实中发现值得改变的事情，充分利用整个世界能够提供的条件，思考怎样才能把每一件具体的事情做好，并在改变现实的过程中，让我们自己也变得更有能力。

一边解决眼前的事，一边研究其中某一步或整个过程怎样做得更好。两件事可以相互嵌套。实践和研究都能改变原先的模型，甚至促使我们重看最基本的假设。什么时候继续行动、什么时候停下来改方法，值得单独研究。

**需要分别看四件事。** 现实改善了什么？人能不能在仍有选择时改变方向？下次换一件事，人能否独立用上这次的判断？换一位智能体，它能否接住更正，也能识别例外？证据只够回答一项，就把其余的留作未知。

## 第一轮留下了什么

有人给了顾问两道题。[日报漏改](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/fdddf382be00b5bd13df63da280f33ffaf4f04b7/docs/prototypes/advisor-feasible-choice/start.txt)已经告诉他原因，[面包店买设备](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/750abc4dfe55b7bc855140a7ebe12d3426424264/docs/prototypes/advisor-shared-meaning/input/start.txt)还留着一道判断，需要他自己查出哪道工序最费人。两道题都很具体，但用来判断“顾问会不会自己发现问题”时，提供的机会不同。

[第一轮实践](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/186#issuecomment-7982394358)已结束。[复盘确定的分工](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/189#issuecomment-7982251603)是，问题没变时，AI 在已商定的范围内自行换资料。若问题可能问错了，或新方向需要增加投入，就说明新发现、建议和不查可能错过什么，趁还能改安排一起决定。

[这次的选材记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/188#issuecomment-7981255050)里，工作停了不能证明负责人同意暂停。AI 改用有明确答复和后续行动的材料，结论也只说到那几项决定。没有省去讨论的对照和双方用时记录，无法判断提前商量是否节省工夫。能否换个情境继续用对，仍待观察。

## 交给下一位智能体

1. 先读地图的目标、约定和相关更正，再查 GitHub 子议题、指派和阻塞。若从总图进入，查看直接挂在总图下的议题和仍开放的子地图。若从具体议题进入，先读父地图。依照[议题管理](../agents/issue-tracker.md#wayfinder)认领并回读。一轮只接一项，别把地图本身当成普通任务认领。
2. 开头先说这次要作哪个决定，拿出最能说明差别的原件。能查的自行查。需要负责人取舍时，使用 `grill-with-docs`、`grilling` 和 `domain-modeling`，给出建议、代价和会改变建议的证据。已有结论不重复问。需要新研究时，先回查已有角度，与负责人选好新方向再开票。
3. 工作未完，留一条进度评论，说明已查到哪里、缺什么、从哪里接。完成后先写解决评论，再关闭子议题，回读并在所属地图补一句影响和原文链接。遇到相反证据，指出受影响的决定，保留仍有效的部分。只公开可共享的依据。

新对话如果还要人复述一遍背景，先补缺失的入口或依据。能顺利接手一次，只能说明这次交接够用。

## 按需查原件

| 想弄清什么 | 从哪里看 |
| --- | --- |
| 已经确定的目标和概念 | [研究起点](../research/worldview-method-practice.md) · [八个术语](../../GLOSSARY.md#人与-ai-共同解决问题) |
| 为什么人的掌控和成长要分别观察 | [前人研究、项目经历和相反证据](../research/engelbart-human-learning.md) |
| 以前找过哪些依据，怎样减少重复研究 | [研究计划的试拆与查法](../research/open-research-planning.md) · [逻辑分解](../agents/wayfinder-decomposition.md) |
| 想自己换条件试一试 | [同一批模拟能回答什么](../research/engelbart-reading-example.html) · [实践结果提示该改哪里](../research/worldview-method-practice.html)。下载 HTML 后用浏览器打开。 |

[企业顾问项目](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1)保留产品目标，是第一个实践场所。[顾问泛化能力研究](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/172#issuecomment-7955267065)已交接，[产品测试和迭代](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/184#issuecomment-7955257083)另行决定。当前研究不启动顾问测试、改稿或交付。
