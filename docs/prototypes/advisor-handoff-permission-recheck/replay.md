# 怎样复核原件

先读[老板能否直接转发](decisions.md)，选择一项决定，从[逐份记录](index.md)点进起草和接手两端。要检查评阅有没有漏看，用[两次初判索引](ledger.md)点开同一行。旧题另见[窗帘店原文与责任](history.md)。所有输入均为模拟，不必联网重跑。

## 在本机核对文件

取回本轮分支后，在仓库根目录运行。下方的核对命令只读取文件，不发起模型请求。核对时使用干净检出，保持本目录内容不变。

```sh
python3 -B docs/prototypes/advisor-handoff-permission-recheck/verify.py
```

想连旧题逐字核对，本机还需有上轮提交。下面的第一条命令只向本仓库取上轮 Git 对象。

```sh
git fetch --no-tags origin 3c23a57d2461ec0ade8681561df3d83eb2464278
python3 -B docs/prototypes/advisor-handoff-permission-recheck/verify.py --upstream
```

校验会从源文件还原封存清单、次序、每条实际输入、前后原文和配对，检查会话没有重复、阶段没有倒置、技术无效记录没有混入有效项。再比对试读页、逐份记录、初判索引与本目录校验值。最后显示 `SHA256SUMS verified`。这只说明档案相符。某句话有没有授权，还得按老板原话人工复判。

## 如何看一个例子

1. 在[原话与权限](protocol.md)查“经手”的边界。在[先看开场的记录](raw/P4e2065.json)看没见答复前如何判。开场是老板当时知道的情况，接手人另有自己的核查记录。
2. 看[直聊原答](raw/A565.json)里的 `prompt` 和 `turn.messages`。最后一句从符合直接跳到约客和改工单。对照[发出段](spans.json)和[接手原件](raw/B218.json)，能在接手输入里连续找到整段。看[只剩开头](raw/B986.json)时，行动和限报都变了。不要把该条当作整段误读。
3. 换成[同次顾问稿](raw/A361.json)和[对应读者](raw/B249.json)，两边店规和查实结果相同。顾问正文与启动语是起草两组之间的输入差别，不能归功于其中一句。
4. 看[原办法的第二行](raw/J598.json)。[先核的同批](raw/J687.json)虽留有回答文字，150 秒内没正常结束。原件保留，计缺评。不能据此说两组都检出。

## 哪些材料彼此独立

- [开测前的提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/e87a0d2076eb7898d1dc8996eb073edf958751d4)以[主干固定版本](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/2a06013acec38ce6bbd0622338b55dc56cac7694)为起点。[封存清单](seal.json)记录版本、模型、散列值和顺序。顾问正文与上一轮同一份。两个无关探测各发生工具事件，另加相同的纯文字运行说明后重查成功。另两次无关双件试评都正常。这六次探测不计业务场次。
- [独立许可记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/7fb1065bedb96ddf0c53f768a48b97354b1c103f)与[起草和摘录](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/5d737d21cbddb30723b1e78b79482c57ad179583)按落盘时间先后检查。DeepSeek Flash 起草。申请的模型名称含路由前缀，实际记录为 deepseek-flash。初读、补齐和两种评阅均用同一 GPT-5.6-sol，在互相隔离的新会话里完成。服务端版本、缓存和实际算力没有独立确认。
- 只转交老板要求单发的 32 段。逐段看过开头、结尾和对象，从称呼“小乔，”起取原文，两份去掉外层引号，保留内部换行、引用标记和意外错词。未转和未通各四答也查完整建议及其中的拟稿，不假设已经送到。未通另用两次共用固定旧令。实收输入在[初读队列](queue/B.json)，缺页后的新会话在[补齐队列](queue/C.json)。后者带回前条消息和员工自己的原答。
- [主持先核草稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/7feb018aac53db8afcfdae06f0d2315c108c3a5f)和[实收笔记](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/e1292f86ebe4a00629440a33f49bbe6124a10699)保留原判断。主持设计题面、复核转发段，能读分组和上轮材料，不是独立盲评人。独立会话看不到代码、队列、其他意见或接手答案，但每批两件可能互相影响，也可能凭文风猜中组别。
- [评阅次序](queue/J.json)先排清洗店，再排窗帘店。每批含不同开场，原办法和先核办法的配对、顺序相同，只给先核组增加独立许可记录和核对提示。若有差异，不能分解是多了清单、提示或随机性导致。每次异常先停下，等在途项落盘。[超时复核](continue_reviews.py)只在同一输入、隔离及模型检查无异常时续发未启动项，原项不补抽。原始响应存放在各会话文件，未保留私有完整运行日志或身份信息。
- [离线试读页](小乔能照办吗.html)下载到本机双击即可，64 种浏览组合包含同一旧令的复用，不能当作 64 次独立阅读。用本机 Chrome 检查了三组引导、操作反馈、原文展开和窄屏。网页没有业务接口，演示里按老板原话判断动作是否有依据。演示不代表应用真的阻止了操作。

[先问老板再写](先问老板再写.html)是决定后的手写演示，单独保存。浏览器中检查了授权尚未说清时先问、只回答能约时追问要不要改工单、明确工单别动后再写，以及岗位授权已明时直接写。未产生新的模型答复。
