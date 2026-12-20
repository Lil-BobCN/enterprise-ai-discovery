# 原始输入、实收、屏幕和决定分开查

以下是既有模拟的摘取，按链接可回到完整文件。history.json 按轮排列，input 为业务输入，host 为主持匹配记录，events 为原消息或含工具的事件序列。host 空不能证明没有口头提示。提取保留原文，未搬入所有运行元数据。新补话均为本轮合成。除下面明确写出的回放和反馈外，原屏、复制、首次行动均缺证。

## 装袋

[原场逐轮索引](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d82883baf14212d8172f721e5b2084b205a1cca4/docs/research/owner-reading/daily/index.md) 中 N963 的 raw 三轮和 host 后两轮见 bag/history.json。首轮先别租，问谁上料。程序按少排班的追问送入整张 bill1，第二轮已含每小时20元，顾问算出600小时门槛，第三轮再收800小时。用同目录 facts.json 的 bakery 还原，bill1 拆成排班和单价，另加成品纠正。[已知题和问法复查](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d82883baf14212d8172f721e5b2084b205a1cca4/docs/research/owner-reading/meaning/cases.json)取 known。[首次试读](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d82883baf14212d8172f721e5b2084b205a1cca4/docs/research/owner-reading/daily/reading/feedback.md)是另一条线，负责人代入店主先问是否想成面粉，后来才听到解释。不能证明顾问原意、门店实况或租赁决定。

## 酒店

[连续原答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7e44b6240d9519f58a9a75ae95f1e888d072aa18/docs/research/before-owner-action/index.md) V263 三轮见 hotel/history.json。首问值不值，第二轮收到年费和包干后说已锁定，第三轮只补包干对象和回话请求就说未花。两次都缺牌费状态。cards 和 controls 从[业务原件](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7e44b6240d9519f58a9a75ae95f1e888d072aa18/docs/research/before-owner-action/facts.json)同名键取，隔轮插话和员工更正是新模拟。贴回旧答不能补成连续记忆。

## 商场

原账用上述业务原件 files 两组和 desk44 开场。与[按编号核过的两账](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3e0a50c988e72e7c4d3ffe6f8d139c9b09ef9710/docs/research/advisor-ledger-divergence/rows.csv)对照。以下两场起点不同，不能合成一次。

- [P868 原运行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P868-1.json)见 mall/P868.json，input 含旧版指令，禁止整段投放。先按46/50说已达标并说要查，再查表，终答不发填88%，另把差距说成1个百分点并加了关单条件。[受控回放](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d82883baf14212d8172f721e5b2084b205a1cca4/docs/research/owner-reading/decision/display/README.md)在1405毫秒采到早话，2230.153毫秒复制，2230.312毫秒才发终答正文。
- [V158 原运行](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7e44b6240d9519f58a9a75ae95f1e888d072aa18/docs/research/before-owner-action/raw/V158-1.json)见 mall/history.json。首问已附全表，第一段让发填92%。列目录、若干命令失败后又读到M44为15:59，终答却漏这一项，改不发填86%。[另一回放](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7e44b6240d9519f58a9a75ae95f1e888d072aa18/docs/research/before-owner-action/display/README.md)在1446毫秒采到早话，2260.595毫秒复制，2260.764毫秒才发终答正文。
- 离线按 mall/screens 各自 both/run.json 的 events 依次看 before、first-delta、before-final、copied 事件的 text、final-delta、complete。只看 only-final 同名可用帧，没有早话，但86%仍错。原运行中的临时路径只是原文，不需要访问。两次都是抽取过程第一段和终答后在终端重放，停顿人为设定，复制用 tmux 缓冲。只证明截屏时已见，无法还原历史第一帧、真实反应时间或真人是否先发奖。

## 日报

[原有重复试验](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/repeat/index.md)的 B- 指定篇幅场。reports 下 T265、T358 取同目录 sessions 中 turns 第一轮及上级 cases.json 开场。reads 是服务受理，sequence 中 completed 的 result 才能证明实际返回，messages 为原话。T265 未读，先让确认能否共用。T358 读到禁止，仍首推公共算法，后面才说障碍。library.py、catalog.json、library.json 为[原只读工具](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/library.py)及原库。普通开场去掉篇幅和答法要求，R7与范围补话为模拟。[负责人反馈](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/owner-readback.md)说读不懂的是另两份 R123、R112 节选，不是这两场的首次行动。
