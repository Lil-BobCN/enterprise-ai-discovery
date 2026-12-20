# 如何核对原答

在议题评论给出的固定提交的干净副本中，用 Python 3.11 或更高版本从仓库根目录运行。均为离线核对，不会访问账号、重跑模型或执行原答中的任何命令。

```sh
python3 -B docs/advisor-review/verify.py
python3 -B docs/prototypes/advisor-model-comparison/audit.py
python3 -B docs/prototypes/advisor-model-comparison/verify.py
```

1. [开测前的提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/006058083819133d432d6a9cf74f80e462be9538)固定了[协议](plan.md)、[同版完整说明](skill.md)、[题本](source.json)、[探测](probes/)、[运行器](lab.py)和[次序](seal.json)。由[主干](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/ffc1d802ea47a19925dc85ecd2e623f9d6435e05)开分支。题本来自[上轮固定副本](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/53675f312291d70ca38093e0ec0fe28d5b6a3b6d/docs/prototypes/advisor-evidence-use/cases.json)。不执行题本内的旧顺序。核实本轮 skill.md 与主干源文件和信息条件版压缩包中的正文相同。
2. [首答固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/ecc21d15d4fae3f77f5f61b421eb6d3c8e634808)包含全部首答和按问给卡依据。seal.json 的 order 每行是条件、模型、组别和重复次序。首轮直接聊天只送 inputs 对应原话，顾问侧送全文、换行、[入口](../../advisor-review/entry.py)中的 PREFIX 再接相同原话。后续只送 [首轮后](give1.json) 或 [第二轮后](give2.json) 选中的 cards 原话，沿用线程。查每轮哈希、字节数、模型、推理配置、累计路由、工作目录与线程隔离。会话间独立，补答不重新起线程。校验值证明归档与封存内容一致，不能证明服务端内部版本或模型注意到了哪句话。
3. [逐轮索引](index.md)按编号直达 sessions 和 reviews。sequence 是命令完成和可见发言的事件顺序。turn.messages 含原过程话和最终答复，command 的 aggregated_output 记录命令实收。tool_stream 从私有记录提取工具调用及返回，补答如有工具事件则为累计。临时目录在工具记录中替换为 &lt;work&gt; 或 &lt;sandbox&gt;，答复里原写的临时链接只供辨认，不能在其他电脑使用。原始私有事件流只留摘要，未保存密钥、隐含推理或账号信息。
4. [重算底账](ledger.py)按编号查唯一、50 项齐全、空项和截止时刻。两张工单完全一样，说明也相同。验收簿只有 M45 由 16:20 变 15:59，M44 固定 15:59，M46 固定 16:20。命令输出可能有“文件名加行号”，[实收复核](audit.py)仅去这些检索前缀，分别在命令输出和返回给模型的工具结果里匹配完整三份材料。GPT 工具封装的列表只作字面量解析，不执行。两层一致才说实收。只看原件，不从答复声称的动作倒推工具成功。
5. 文字卡与两套档案分别核算。文字题“46 项中有 43 项”另有 1 项在表外合格，不能拿原件组“44 项全在 46 内”顶替。箱子题 26 与 4 不重叠，分别合格 22 与 3，全批 25。隐藏答案用于按问披露和事后检查，不能要求模型事先知道。
6. 阅读输入由 lab.py 的 review 重建，只给一份截至当轮的老板原话及命令和可见发言。读者不知道组别，原话里的自报身份、临时路径和工具特征保留。工具未支持的两次调用没有命令实收，单独从 tool_stream 核实并排除。两个空白读者分别使用 D 和 G，不代表独立人类专家。每个可续轮先收齐该轮两份初判，第三读另在两份初判后。逐份复核后比较组别。主持和最终核对者知道设计，部分原答和对应关系在其他独读结束前已可见。空白独读会话之间不共享结果。
7. 业务和评阅是分开的队列，可以交错，业务每批并行最多八个。各队列投放顺序不等于请求完成顺序。路由表按会话累积，统计时只用该会话最后一轮，勿逐轮相加。机器等待含并发、缓存和入口开销，不能折算老板的工作时间。

[离线原型](报表对照.html)内嵌真实答复和首轮复核，下载后双击即可。可切换两模型、两次重复与 14 种材料。引导中每个条件按钮切换到另一组独立会话。展开补答可以看到同一会话如何继续。全部证据以静态原件为准。重建页面、配对表、逐轮表与全目录摘要由 verify.py 检查。复核通过只说明记录完整可查。
