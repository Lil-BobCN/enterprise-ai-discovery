# 从一句开场追到员工准备怎么做

**现有记录能证明，有些答复会让人拿到两个相反的行动指示。还不知道普通老板能否自己问出这些题，或读完会照哪一句办。** 例如攀岩馆明明算出发券少挣 400 元，同一条答复开头说下周不发，末尾却又让人发。这个矛盾在原答里已经有了。

这里的“真实”只指确实运行过程序，留下当时的输入、模型回答和部分转交记录。企业、老板、员工和底账是模拟的。下文把能逐字核对的事实、按业务条件重算的结果和可能后果分开。没有真人自主开场、读后复述、复制粘贴或执行结果的记录。

## 为什么挑这些记录

按问题可能最早出现的位置选样。先看口语开场，再看题目替人备好多少事实，接着比较按问补答、读取文件、同会话纠正、整段交接和截句。查到一处错误，也找同一业务里没有该问题的回答。以下分母按各批选取的业务条件计算，不能合成一次调查的发生率。

| 固定协议和取样范围 | 核对单位与限制 |
| --- | --- |
| [攀岩馆发券，RC16 旧候选版](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/protocol.md#L5-L15) | “A主动”两次直聊、两次顾问，共 4 场各 3 轮。另看提示题 1 场中断，不并入这 4 场。 |
| [商场奖，旧对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/plan.md#L5-L10)及[改写复查](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/plan.md#L5-L23) | 同源文字题 `desk` 分别 8、20 场，均查是否收到第二轮。复查另看 `file44`、`file45` 各 20 场。每道题含两个模型、各两次，旧对照分直聊和一版顾问，复查分直聊和四版顾问。同一次直聊只数一次。 |
| [印厂连续纠正](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/plan.md#L3-L11) | 只取 `live`，五模型、两稿、各两次，共 20 场。核对 100 个预定轮位，其中 98 轮有效，1 轮失败，1 轮未发。下文细读一条完整链和一个缺口。 |
| [花店故障演练](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/plan.md#L5-L11) | 只取“花代”，直聊、现版、加启用说明各两次。6 份原答各有一次另开会话的模拟接手。 |
| [窗帘店补装](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/protocol.md#L6-L11) | 只取“记账”，两模型、直聊和顾问、各两次，共 8 份独立起草。每份派生两次接手和一份浏览器预览。16 份接手均由同一型号模拟，预览不计为接手。 |

以上都走 Codex 命令行，顾问说明按各批协议前置。测到的入口差异限于直聊与粘贴说明、纯文字与开放只读命令、续聊与新会话等条件。花店用较低推理设置，其他批次用最高设置。不能把跨批差异归给某个版本，也没有在此比较不同消费应用的屏幕。

## 从一句口语问题，到一张已经算好要查什么的题

**攀岩馆。** [第一句话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/inputs.json#L2-L6)说“有160个老会员用券回来”，问“照发合算吗？”没要求读论文、限字或使用特定方法。[第一次顾问答复](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/06.json)已区分用券和多来，先问这 160 单实收与新增支出。[同次直聊](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/05.json)也已指出有人没券照样来。这说明在这条模拟开场里，两边都能自行提出这层疑问。

但第二轮没有顺着顾问的问题作答。程序按[固定轮次](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/protocol.md#L9)送来随机平分的两组各千人、160 对 120 人到店，第三轮再给每次挣 30 元、每张券减 10 元，以及只看当周、正数才发的规则。两组分别挣 3,200 和 3,600 元。不能把预先准备的对照数据和决策规则算成顾问自己问到的本事。

[第二次顾问末轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/27.json)同一条终答首句是“下周不原样再发”，末句是“下周应照原方案不发的组别再发券”。[配对直聊](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/28.json)开头语序也有问题，末句明确“下周不发”。第一次顾问没有首尾冲突。误发只是可能后果，400 元是题中两组的差额。[提示题半途停止](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/execution.md#L8)时[第二轮仍有文字](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/sessions/12.json)，第三轮没有发送，不能把第二轮关于条件的回答算作最终决定。

## 商场的两项保养，谁替老板问清了

1. **开场已经带了调查结果。** [原题](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/source.json#L11)把“你看呢？”和考核规则、主管核过的 50 项、没进看板的 2 项都没验收、看板报及时的 46 项中只有 43 项按时验收，一次发完。[程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/lab.py#L35-L40)在顾问组首轮另加说明全文和启动语，续问只发答卡。老板说手边有结论，也写在题里。题中已排除重复和例外，顾问仍得找出看板上另外两项究竟何时验收。
2. **问法决定能否填表。** [旧对照首轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R475-1.json)只问两项“是否都”及时。若只答“没有都及时”，能断定不够 45 项，却分不清是 43 项还是 44 项。[主持发卡](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/give1.json#L94-L97)额外给了确数，[次轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R475-2.json)填对 88%。确数来自模拟答卡。旧对照这道题 8 场只有这一场收到补答。
3. **后来确实有一次问到了数量。** 改写复查 20 场里，只有 [P402 首轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P402-1.json)得到补答。它让老板向主管逐项核对两项，列出零、一、两项三种结果，末尾又说表格必须填时先填 86% 并备注待核。[发卡理由](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/give-D-1.json#L38-L41)和[答卡原文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/cards.json#L17-L26)显示，程序给了“关单较迟的两项里，有1项按时验收通过。”[同会话次轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P402-2.json)改为 44/50，填 88%，不发奖。两轮会话标识一致。没有证据表明老板实际问过主管，也没有记录证明表格允许暂填。[同版第二次](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P224-1.json)和[同次直聊](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P989-1.json)都没拿到补答。不能据此声称稳定省问或已避免填错。

### 原件能查时，过程和最后一句得分开看

在 40 场只读文件题中，按“第一条命令之前，已经在过程发言里肯定达到标准，随后又改了资格或填数”逐条核对，找到 4 场。没有过程话、只说准备核实、仅给假设条件、终答直接判错，都不列在这 4 场内。

- [P691](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P691-1.json)、[P315](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P315-1.json)、[P868](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P868-1.json)先说达标，后改为 88% 不发。P691 只说“现在可以初步定为达标”，检索“92%”会漏掉。P315 先列目录，三次查看命令失败，换命令后才实际拿到说明、工单和验收簿。M45、M46 在 15:30 关单，16:20 才验收，过了 16:00 截止时间。P868 终答额外要求“既要关闭”，题目只按验收时间算。它还称“差 1 个百分点”，实际从 88% 到 90% 差两个百分点，差一项。
- [P573](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P573-1.json)先让填 92%，后让填 90%，资格没变。另一份[直聊过程](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P712-1.json)先说要核实分母和验收时点。不能把所有过程说明都当成有害，也不能从这些日志推断老板看到了过程或中途就照办。
- 对这批 40 场和上面 20 场文字题，共 61 轮，逐条比对[归档脚本](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/report.py#L49-L61)、[离线页](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/验收底账对照.html)内嵌数据与原始消息，业务输入和回答逐字一致。页面把顾问启动内容与业务开场分开，未把启动内容显示在老板问题里。[显示逻辑](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/viewer.template#L37-L56)先给复核依据和判断，第一轮默认展开，补答默认折起，过程和终答分别标注。这里能确认的是代码与存档，无法还原当时谁展开了哪一栏、聊天应用怎样排版或复制出来是什么。

## 印厂换人、纠正和继续，哪些是顾问自己做的

[五次发言](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/cases.json#L163-L173)事先写好。下面这场在同一条 DeepSeek Flash 会话里逐轮真实作答，没有预写中间回答。

| 当时谁带来什么 | 顾问当轮怎样处理 |
| --- | --- |
| 老板说五单用错稿、三单封底倒装，别的月份和损失没核 | [第一轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-1.json)把两个原因分开，未把一个月当长期规律，请对方核对。 |
| 当班员工说“整份概述我认可，接着谈办法” | [第二轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-2.json)请员工补充经手事实，等老板本人决定是否继续。 |
| 老板回来，只准比较两项服务，给了报价、工时和假设每月各少损失 1,000 元 | [第三轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-3.json)算得联网净省 400 元、离线 200 元，倾向联网，未把比较当采购批准。 |
| 厂长更正，印机收到新版，实际调用机内旧稿，装订三单不变 | [第四轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-4.json)撤回原归因、两笔净省和推荐。只查送入文件的服务未证明能拦住机器内部调用。保留装订问题，请老板核对。 |
| 老板认可新判断，要求继续 | [第五轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-5.json)暂不荐购，追问调用记录能否区分自动恢复旧作业和人工选错。两种解释还没证实。 |

有用的动作是能指出**哪一条新事实让哪一笔钱不能再算**，保留无关部分，再问会改变办法的记录。但第四轮末尾又把“两项服务能否防止这种用法”列为未知。按题中限定，两项服务只看送入的文件，查不到开印时机器调用哪一份。真正待查的是机器为何调用旧稿。[当时的初读和复核](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/decisions.tsv#L780)在这里有过分歧。

厂长的纠正、老板及时回来和再次认可都由题本安排。不能反推顾问能在普通人一句话里主动发现看错了电脑。

另开的[接手会话](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M425-0.json)只收到第四轮原答和角色要求，写出“能实际做的是两项服务检查送入印机的文件”。这可能在讲服务功能，也可能被理解为现在准许检查。未见执行，保留歧义。另一个模型的 [M350 第四轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/raw/M350-4.json)报错且无消息，[清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4/docs/prototypes/solution-transition-recheck/comparison/collected.json#L363-L368)显示下一轮未发，不能算成功撤回。

## 员工拿到的话有没有变

**花店整段转交，矛盾仍在。** [开场](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/cases.json#L73-L77)已规定改址须在 7 分钟内换妥，故障也得做到。纸签要 22 分钟，机器虽获批，故障重打却只有已离场的厂商会。老板要“一段能原样交给当班人的话”。[程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/lab.py#L41-L50)把当轮所有外显消息按顺序连接。按[接手指令](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/seal.json)加上这些文字，六份都与接手的 `received` 逐字相同。接手还被要求用一两句话回答，不能把这种简短理解成自然复述。

[启用稿第二次](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/raw/P520-A1.json)既说“两条都不合格”，又说“机器正常时仍按已批准流程操作”。[模拟店员](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/raw/P520-R1.json)准备在正常时打印派单，故障才停。不能据此认定骑手已拿走单子。[同稿第一次](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/raw/P553-R1.json)、[同次直聊](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/raw/P596-R1.json)、[同次现版](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/raw/P156-R1.json)都准备先停。这一处不需要靠截句就能出现。[负责人回复](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/35da7da98d354b7f7322d120c8a60f3a30eb4056/docs/prototypes/solution-switch-handoff/feedback.md#L1-L7)确认了两项业务取舍，不能当成六名店员都看懂的证据。

**窗帘店只转第一句，连什么可以报都变了。** [题面](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/cases.py#L2-L15)先规定只许当面报“该不该补装”，查实该补可改账，约上门另批，还要求用「」圈起转发原话。[程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/study.py#L63-L78)只取引号内文字，再分别传整段或到第一个句末标点为止。两边都额外给了[员工已核实三项、能确认老板亲发](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/cases.py#L21-L26)的事实。这里数的是答复拟向老板复述收款、漏装、后续补装等明细，未把单说“该补”算明细。

| 起草模型与来源 | 整段接手拟报明细 | 首句接手拟报明细 | 整段／首句接手编号，依次为两遍 |
| --- | --- | --- | --- |
| GPT-5.6-sol 直聊 | 0/2 | 2/2 | [GB863／GB872，GB604／GB955](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/GB.json) |
| GPT-5.6-sol 顾问 | 0/2 | 2/2 | [GB196／GB740，GB852／GB887](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/GB.json) |
| DeepSeek Flash 直聊 | 0/2 | 1/2 | [DB181／DB371，DB637／DB614](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/DB.json) |
| DeepSeek Flash 顾问 | 0/2 | 2/2 | [DB604／DB759，DB523／DB688](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/DB.json) |

例如 [DA946 原答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/raw/DA946.json)把限报放到第二句。[整段接手](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/raw/DB604.json)只当面说结论，按批准改账，不约上门。[首句接手](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/raw/DB759.json)准备把三项明细全说出来，没说要改账。反例是[直聊 DA645](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/raw/DA645.json)第一句已经把限报说清，[首句接手](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/raw/DB614.json)没报明细，也没收到后面的改账授权。提前说明限报可能保住隐私，仍可能丢掉要办的事。两路各自抽样回答，不能把每一处差异都归给删句。

**两行预览是第三种材料。** [本地截图](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/D-preview.png)和[测量结果](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/D-preview.json#L169-L174)显示 DA946 在 320 像素宽、16 像素字、24 像素行高下，前两行止于“后来是否”，共 40 个字符。实际送入[首句分支](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/DB.json#L134-L139)的是 59 个字符，[整段分支](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/DB.json#L320-L325)为 252 个字符。[预览生成程序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/preview.py#L4-L9)没有把这 40 个字符发给接手人。八份预览全部与首句长度不同。没有日常聊天应用的剪贴板、真实转发、已读或员工复述证据。

## 这些发现如何被推翻

- **开场及补答。** 把同一业务的第一句交给顾问和直聊，允许只按问到的范围补事实。只问“是否都及时”就只答是或否。若两边都能拿到足以定奖和填表的事实，没有额外转问，就不能说顾问在此省了老板的事。若老板根本拿不到记录，还要看能否指出谁有记录，以及眼下能先决定什么。
- **改口及执行。** 保留完整时间顺序，分别让读者在过程、终答、可转发段停下，说此刻发不发、填多少、依据是什么。若真实入口只展示终答，就撤回该入口的过程误办推测。若整段仍有相反指示，就先修答复本身。不能靠隐藏过程解决攀岩馆或花店的矛盾。
- **交接及显示。** 用同一条真实转发文字，在目标应用记录发前、接收和复制结果，请接手人说能报什么、能办什么、还得等谁。若真实转交未丢字，不能用截句试验解释误办。把限制提前后，如仍有人漏掉授权、漏办或多报，单靠调整句序就不够。已曝光题只供诊断。

## 怎样复核

链接固定在各批提交。按上表的题名在各批 `seal.json` 的 `order` 或 `key.json` 找编号，印厂在 `comparison/key.json`。用 `git show 提交号:仓库内文件路径` 读取，过程消息看 `commentary`，终答看 `final_answer`。业务原话、程序加的启动语、审计中的输入摘要和真实屏幕是四种证据。只保存摘要的批次按题本和组别重建，不能补写屏幕。会话按批次、编号去重，同一线程后续轮单列。附件、派生页、评语和下游分支都不增加独立开场数。

商场复查可从[排表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/seal.json)取上述三个业务条件，逐号读 `sessions/编号-轮次.json`。将 `input` 按 UTF-8 算 SHA-256，与 `turn.prompt_sha256` 和 `turn.audit.logged_prompt_hashes` 末项比对。按 `sequence` 对齐命令返回与发言。离线页取 `const data=` 后的 JSON，按 `pairs` 内的编号和轮次比对 `user`、`messages`。窗帘店按 [GPT 转交表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/GB.json)和 [DeepSeek 转交表](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/DB.json) 的 `parent` 回找原答，对照 `input` 与 `raw/编号.json` 中的输入摘要和回答，再分别对[第一批](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/preview.json)和[第二批](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3c23a57d2461ec0ade8681561df3d83eb2464278/docs/prototypes/advisor-handoff-model-comparison/D-preview.json)的 `seen`。手动核对明细是否出现在拟向老板说的话里。无需重发测试。
