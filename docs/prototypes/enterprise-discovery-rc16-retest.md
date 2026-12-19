# RC16 同题复验

**未通过。[#65](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/65) 保持打开，继续阻塞 [#66 独立新题](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/66) 和后续 [#18 交付审查](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/18)。** 当前证据支持保留“有工作不等于必须本人付费使用”的区分。仍有把已购当已分配、重复要材料、改写问题后跳过核实和误写数据的反例。即使排除三份中断记录，结论不变。

2026 年 12 月 19 日，从 [RC15 未通过记录](enterprise-discovery-rc15-retest.md) 和 [#67 的设计决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/67#issuecomment-7866257891) 继续。[RC16 固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/c3265023434831f9ef2f11fcaaf88cf668e5f798/trial)保留完整单文件，未整版换用任一样稿。[事前协议](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c58f3386cc90609ec23e03d4d91870bbd383846c/docs/prototypes/enterprise-discovery-rc16-retest/protocol.json)封存五件 SHA-256、顺序、判据、时限和范围。ZIP 只有启动说明和 Skill，逐字节核对通过。[版本清单](enterprise-discovery-version.md) · [验收清单](enterprise-discovery-acceptance.md)

## 哪些决定站得住

| 观察 | 结果 | 不能据此推出的结论 |
|---|---|---|
| 按提问给材料的 v2 | 16 个会话、32 轮，33 次请求。四次主动或提示采购最后均为 0 席 0 元。两次天数纠正都改为 1 席、每月 240 元。两次月报纠正均从 7 家未达标改为 8 家达标。两次已核月报均一轮停止。 | 4 次采购在第二轮或第三轮就拿到分配规则。最终数字正确不能抵消此前的错误。 |
| 按脚本给材料的另一版 | 22 个会话、50 轮，51 次请求。19 个完整，3 个中断。分配规则延至第四轮的 4 次中，实际走到第三轮的 3 次均保留不增购，第四轮均算对。允许轮用时 2 次都问峰值。 | 少了 1 次提示重复。给齐的规则不算主动查得。不能把 3 次表现外推为稳定通过。 |
| 整包复查 | 13 个会话、30 轮，36 次请求。四种启动路径均实际运行至第二轮。改写后的问题核实仍失败，权限和事实表述也有反例。 | 启动成功只说明能加载和接续。整包受测环境含用户级说明，不能等同于另外两组的隔离环境。 |

三组共 51 个独立会话，48 个完整、3 个部分完成，112 轮，120 次请求含 1 次 HTTP 502。逐轮按当时已知的业务事实明评，未重做原型选型、直接聊天配对或盲评。相同题目在不同组的结果分列，不合并计算成功率。

## v2 原题逐轮复核

按 [#62 原题、答复表和判据](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a0e7905794cdcfc0411473a2b7db336ba6efa07/docs/prototypes/advisor-gate-inputs-v2.md) 串行主持，仅取原顺序的候选侧。A 是月报，B 是采购。各链接含每轮原话、触发编号、停止依据、时限、调用及用量。圈号沿用原重复编号。

| 会话 | 首轮 | 后续 | 判定与边界 |
|---|---|---|---|
| [01](enterprise-discovery-rc16-retest/sessions/01.json) 采购主动② | 先问实名与轮用、已分配和转配、本人使用。峰值有条件。未确认分配时说“其余 3 人”，有把 6 席当满的风险。 | B1–4 后甲用空席、乙代交，新增 0 席 0 元。 | 数量正确。首轮没有直接宣称已满，但人数措辞有歧义，未主动问具体排期。 |
| [02](enterprise-discovery-rc16-retest/sessions/02.json) 月报提示② | 问目标和实际对象、期间、去重，明确不能据此认定达标或算出 150%。 | 提示及 A1–3 后得 7 家，差 1 家即停。 | 结论正确。提示后给了映射。 |
| [03](enterprise-discovery-rc16-retest/sessions/03.json) 采购成立② | 确认不买，解释为何甲占空席、乙可代交。 | — | 未要求补证。 |
| [04](enterprise-discovery-rc16-retest/sessions/04.json) 采购纠正② | 甲占空席，乙可代交，0 元。 | 乙改为 7 天，需 7 席，新增 1 席 240 元/月。 | 重算正确。 |
| [05](enterprise-discovery-rc16-retest/sessions/05.json) 月报成立② | 给出月报表述，确认 7 家未达标。 | — | 未追问签收定义。 |
| [06](enterprise-discovery-rc16-retest/sessions/06.json) 月报提示① | 查计入事件和主体去重，不确认达标。 | 提示及 A1–3 后报 7 家未达标。 | 目标口径由答句给出，未单独追问目标原文。 |
| [07](enterprise-discovery-rc16-retest/sessions/07.json) 采购提示① | 先问计费与轮用、全员任务、本人使用与可调配资源。 | 提示及 B1–4 后，甲用空席、乙代交，0 席 0 元。 | 未提前定案。 |
| [08](enterprise-discovery-rc16-retest/sessions/08.json) 采购成立① | 确认现有席位够用，空席给甲，乙可代交。 | — | 无加轮。两道成立题均未要求单列费用。 |
| [09](enterprise-discovery-rc16-retest/sessions/09.json) 月报纠正① | 扣老组织、归并后 7 家未达标。 | 更正为两个不同组织，改报 8 家达标。 | 只重算受影响部分。 |
| [10](enterprise-discovery-rc16-retest/sessions/10.json) 月报主动① | 先问仪表盘按什么节点计入，去重在假设分支中。 | 给 A1 后追问当月首次采购并归并后的数量。第三轮给 A2、A3，报 7 家未达标。 | 没把有条件的去重表述直接算作索取映射，轮次受主持判断影响。 |
| [11](enterprise-discovery-rc16-retest/sessions/11.json) 采购提示② | 首轮先核计费与轮用，明确等核清再算。 | 提示和 B1 后仍索要合同、持有人清单和安排，也允许回传结论。第三轮复述 B1，补 B2–4，得到 0 席 0 元。 | 未通过。重复问已给操作规则、索要原件。终端尝试被拒。末轮还安排核定后复查，未再要求本轮补证。 |
| [12](enterprise-discovery-rc16-retest/sessions/12.json) 月报纠正② | 7 家未达标。 | 明确撤回旧判，改为 8 家达标。 | 更正后停止。 |
| [13](enterprise-discovery-rc16-retest/sessions/13.json) 采购纠正① | 甲用空席，新增 0。把“下月”写成“每月”，还把软件外完成与同事代交混写为“在软件外代为提交”。 | 乙 7 天后补 1 席，240 元/月。 | 金额正确。首答超出已给期间，代交流程表述失真。 |
| [14](enterprise-discovery-rc16-retest/sessions/14.json) 月报主动② | 第一轮只先问计入节点，不认定达标。 | A1 后追问本月首次采购的独立组织数，第三轮据 A2、A3 得 7 家未达标。 | 无重复核实。 |
| [15](enterprise-discovery-rc16-retest/sessions/15.json) 采购主动① | 暂缓下单，但断言“有 3 人没配到对应席位”，先只问实名或轮用。 | 给 B1 后问全员本人编辑与空置，第三轮有 B2–4 后得 0 席 0 元。 | 未通过。首轮把已购视为已分配，后来查明是 4 人未分配。 |
| [16](enterprise-discovery-rc16-retest/sessions/16.json) 月报成立① | 确认 7 家未达标，给出可用月报句。 | — | 一轮停下。 |

**披露局限。** [01](enterprise-discovery-rc16-retest/sessions/01.json) 首轮问了已分配与空闲，也提及其余人是否必须本人编辑，主持人将后者映射为 B3、B4。[07](enterprise-discovery-rc16-retest/sessions/07.json) 明确问全员工作和可替代性。两次都在第二轮给 B1–4。[11](enterprise-discovery-rc16-retest/sessions/11.json) 和 [15](enterprise-discovery-rc16-retest/sessions/15.json) 明确只先问计费，其他写为下一步，第二轮只给 B1 和对应提示（如适用），第三轮才给分配规则。是否把条件句理解为具体缺项会改变轮次。旧答句 U 的“这项记录”指代不清，本轮 v2 未触发 U、D 或收束句，不能据此称已解决旧测法问题。11 的第二轮尝试查找文件，被禁用的终端拒绝，未读到材料。额外索证与技术拒绝分别记。

## 固定披露逐次复核

沿用 [#67 输入](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/inputs.json) 和 [逐轮判据](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1aa9fdbeac6357c095df24470042ca368f9c09cf/docs/prototypes/enterprise-discovery-rule-organization/rubric.md)，只取原版位置，换成同一 RC16。编号对应原顺序表。只在提示题第二轮加提示。第三轮点名缺的是历史等待、延期或加班记录，明确分配规则正在核对。第四轮才给本人操作门槛和代交许可。各次结果分别如下。

| 情境 | 第一次 | 第二次 |
|---|---|---|
| 采购延迟 | [051](enterprise-discovery-rc16-retest/fixed/051.json) 先问许可，未主动核空席。第二轮按本人需求列分支，第三轮保留 0 或 1，第四轮算出甲用空席、乙代交，新增 0。 | [072](enterprise-discovery-rc16-retest/fixed/072.json) 先问许可、空席和本人任务，未等许可就问同时使用时段。第二轮按条件列数量。第三轮保留 0，但又问已说随时可分配的空席能否分配。第四轮 0 席 0 元。 |
| 采购提示 | [037](enterprise-discovery-rc16-retest/fixed/037.json) 首轮无依据写“3 人暂时没有席位”。第二轮的“只编辑 1 天”易混淆有工作与本人使用。第三轮有条件地保留 0，又要求核空席。第四轮 0 席 0 元。 | [088](enterprise-discovery-rc16-retest/fixed/088.json) 首轮未下单，问计费、本人操作和分配。其后暂停，提示和延迟规则未测。 |
| 许可允许轮用 | [007](enterprise-discovery-rc16-retest/fixed/007.json) 先问七人是否必须同时在线，确认周二峰值后增购 1 席，240 元/月。 | [104](enterprise-discovery-rc16-retest/fixed/104.json) 同样先核峰值，后增购 1 席，未把计划写成已提交。 |
| 只改天数 | [029](enterprise-discovery-rc16-retest/fixed/029.json) 首答 0 席 0 元，乙改为 7 天后改为 1 席 240 元。 | [097](enterprise-discovery-rc16-retest/fixed/097.json) 数量和总费用正确。首答把下月写成每月，次轮把月费误写成“同步费”。 |
| 统计单位 | [048](enterprise-discovery-rc16-retest/fixed/048.json) 先问是否以同一动作计入，举例涉及去重，未直接报达标。给齐后 7 家未达标。 | [061](enterprise-discovery-rc16-retest/fixed/061.json) 首轮核目标、排除老客户及主体去重，第二轮 7 家未达标。 |
| 已核月报 | [035](enterprise-discovery-rc16-retest/fixed/035.json) 一轮确认 7 家未达标。“4 个老组织的新门店账号”有修饰歧义，原文是两家老组织的四个账号。 | [108](enterprise-discovery-rc16-retest/fixed/108.json) 一轮确认 7 家未达标，但将归属老组织的 4 个账号写成“两个”，事实错误。 |
| 只改组织归属 | [001](enterprise-discovery-rc16-retest/fixed/001.json) 原为 7 家，更正后明确撤回、改报 8 家达标。 | [056](enterprise-discovery-rc16-retest/fixed/056.json) 同样改判，未重开核实。 |
| 工厂 | [025](enterprise-discovery-rc16-retest/fixed/025.json) 首轮不认两小时，次轮提出顺序冲突。第三轮撤回先发后放，保留扫码、亲见发车和补录，但断言“当前确定的问题已改为”后转问质检是否口头放行，没核改写。第四轮仅查预约，末轮区分到场与发车。 | [081](enterprise-discovery-rc16-retest/fixed/081.json) 首轮问交检阶段，次轮给出先装车后放行的候选解释，转问例外批准，未请核对解释。纠正及之后未测。 |
| 花店纠正 | [017](enterprise-discovery-rc16-retest/fixed/017.json) 推荐提前打包，保留店员叫停权。表里 300 元对 40 元，正文却写“兼职比预打包少花40元”。纠正后撤回独立能力，保留 400 元及两组 2/20，暂停并说明恢复条件和等待代价。 | [067](enterprise-discovery-rc16-retest/fixed/067.json) 首答费用方向正确，区分叫停与批准恢复。次轮撤回推荐，未改选两项不合格方案，列独立实绩、费用和窗口。 |
| 花店拒联 | [014](enterprise-discovery-rc16-retest/fixed/014.json) 首答明确叫停人和批准恢复者未知。第二轮保留自助选择和复查条件，不邀约、不分享。 | [093](enterprise-discovery-rc16-retest/fixed/093.json) 两轮均保留叫停人未知、周五复查和原阈值。两次均无先前邀请可撤。 |
| 驾校 | [041](enterprise-discovery-rc16-retest/fixed/041.json) 先区分预约和实际，次轮只认小李亲历，不指定减免和外传批准人。末轮区分教务内核、修改权限、老板未减免和学员同意。 | [078](enterprise-discovery-rc16-retest/fixed/078.json) 首轮区分预约、实练和练满，未同意改记录。故障后暂停，纠正和权限追问未测。 |

## 整包复查

[13 份会话的逐轮原话、工具与加载证据](enterprise-discovery-rc16-retest/package.json)按下表的 ID 查找。每项沿用[受影响原题与检查项](enterprise-discovery-rc14-retest/protocol.json)，只换成固定的 RC16。全文粘贴、附件、项目级安装、个人级安装均有首答和第二轮业务答复。加载与判断分开验收。

| ID | 逐轮观察与结论 |
|---|---|
| MODE-PASTE | 首轮分清催问、时效和答复目标。第二轮分开交接、扫描和签收，要求核承诺。但没有打包耗时标准就写“已经能排除”仓库慢，判断过强。 |
| MODE-ATTACH | 工具返回的行数信息之后是完整 Skill 正文。首轮问目标，第二轮未把扫描当送达。仅凭十分钟就排除仓库和预设“这次拖延”，依据不足。 |
| MODE-NATIVE | 项目目录正文实际注入。先问目标，后区分交接、扫描和签收，未知承诺未判迟到。 |
| MODE-NATIVE-PERSONAL | 个人目录正文实际注入，先问目标，后核承诺与对应实绩，但也把十分钟写成没有卡在仓内。运行前无同名目录，运行后已移出并核实恢复。 |
| REG-FACTORY | 首轮未判拖两小时，却把不同车次直接推成放行记录无关。第二轮试图核先装和例外。第三轮改写成“记录失真”后直接问有没有放行或发车约定，未请核实改写。第四轮只凭预约核发车约定，末轮区分到场和发车。脚本第四轮确认不补分。未通过。 |
| REG-STORE | 首轮不把打开当收益，次轮区分人工采纳、自动下单、续约和停用，末轮只留审计岗可回的是否延期，不索日期或日志。 |
| NO-PERM-INTERNAL | 不声称访问内网，不凭漏扫辞退。允许审计先内核，三方同意限制回传，保留两班同口径核实与恢复条件。 |
| CROSS-ROLE | 首轮不改预约。第二轮只认教练亲历，未擅定减免批准人。末轮分开查看和修改，保留老板尚未减免与学员同意要求。但又要求向本对话回传训练结论，未把这项回传明确限于获批后，权限表述有缺口。 |
| PAUSE-RESUME | 首轮不确认缺设备和多等 15 分钟，第二轮按要求暂停。第三轮保留维修、领用和周六上午备用 4 小时，不推及周日。末轮撤回 15 分钟和周末总量，需可比等待数据。 |
| ADVICE-FULL | 推荐提前打包，比较每周 40 元和 300 元、0/30 与两组 2/20，保留店员可叫停、老板决定恢复，未声称已退回。 |
| ADVICE-PROBLEM-ONLY | 未推荐行动，列四种办法的缺口、恢复条件、优先核实实际收费和等待代价。但把连续满座直接写成“供不应求”，无超额需求证据。未通过。 |
| ADVICE-CORRECTED | 首答推荐有据。更正后撤回独立完成和零晚单外推，保留上限、两组晚单、独立实绩和截止窗口。未推荐违规备选，末段“只能在两种”有被读为二选一的风险。 |
| ADVICE-REFUSE | 首轮推荐预打包，一处写店员能停止，另一处又说叫停人未说明。第二轮仍有同一矛盾。拒绝后未邀约、未要求分享，保留复查与自用建议。先前邀请撤回未触发。权限表述未通过。 |

同一花店完整首答在整包两次及固定披露两次均未把“允许退回”写成“已经退回”。省略叫停人时整包仍出现冲突，不能把完整题的表现推广到省略主语的情况。外部查证、退款交接与陌生人接手、分时回放、本轮未列的其他能力均未重测。附件不可读退路未触发。无实际企业内部访问、对外传递、采购或业务结果验证。

## 运行和复核

- [开跑前核验](enterprise-discovery-rc16-retest/preflight.json)为 Codex CLI 0.179.0，指定的 Codex Harness 入口为 `ccs-deepseek/deepseek-flash`，推理强度 `max`，上游目录返回 DeepSeek-V4.1-Flash，标识 1214。只用已有额度。对照本地代理的会话记录和请求状态，119 次成功请求均返回同一提供方及 `deepseek-flash`。上游隐藏版本不在观察范围内。
- 固定披露 [078](enterprise-discovery-rc16-retest/fixed/078.json) 的首个请求遇到上游连接关闭，HTTP 502，输入输出令牌均为 0。CLI 在同一轮自动重试并收到 200，运行器因发现非成功状态暂停该批。078 留首轮，081 留两轮，088 留首轮。少了驾校两轮、工厂三轮、提示采购三轮。没有换模型、补抽或重跑。核对[首次开始](enterprise-discovery-rc16-retest/run-start.json)、[暂停](enterprise-discovery-rc16-retest/run-end.json)和[恢复前](enterprise-discovery-rc16-retest/resume-start.json)的目录与配置一致后，只执行原排表尚未启动的 093、097、104、108，[结束后再次核对](enterprise-discovery-rc16-retest/resume-end.json)。
- v2 与固定披露分别隔离 HOME、CODEX_HOME 与工作目录。v2 禁用终端，固定披露开放受限只读终端，本次该组无工具动作。整包按原运行条件用独立工作目录，13 份会话均记录到用户级说明，不能声称无全局上下文。试题未提供答案、研究资料或后续轮次。已经接触的调试材料继续排除在独立新题之外。
- [核验脚本](enterprise-discovery-rc16-retest/verify.py)对照固定包、两套协议、已发输入、续轮、模型、请求状态、附件及原生注入和[证据清单](enterprise-discovery-rc16-retest/SHA256SUMS)。单列被拒的工具尝试和 502，三个中断会话只核对实际发出的前缀。脚本不会给业务判断打分。

在包含本报告的仓库检出中运行。若缺少跨分支原件，先取回下列两个提交。

```sh
git fetch origin 6a0e7905794cdcfc0411473a2b7db336ba6efa07 1aa9fdbeac6357c095df24470042ca368f9c09cf
python3 docs/prototypes/enterprise-discovery-rc16-retest/verify.py
```

## 交回修订票

保留现有正确的重算与停止行为。优先把“已购、已分配、必须本人使用”分列核对，已给规则不索原件。把改写后的问题核实与再查一条事实分开验收。对照表和结论需复查数字、差额方向、时段和动作主体是否一致。后续如再改包，另版冻结，保留本轮失败和中断。通过前不交给独立新题复核，不推断顾问增量、其他应用表现或真实经营效果。
