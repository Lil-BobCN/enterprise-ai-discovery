# #62 同入口对照协议 v5

适用范围见[负责人的入口决定](../adr/0001-issue-62-comparison-scope.md)。本轮问的是同一 Codex 入口中，增加 RC14 后，老板的哪项判断更可靠，或哪项必要沟通确实减少。只用于内部检验。运行前登记见[版本、时间戳和指纹](advisor-gate-protocol.json)。结果另见[正式报告](advisor-gate.md)。

## 固定件和启动

- [RC14 固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/6c8ed86bea6479c48a4be142c39d67eea2104db4)的 ZIP、说明、Skill、验收清单和版本清单按原始字节核对。ZIP 仅含说明和 Skill。运行时从固定 ZIP 取全文。受测会话看不到清单、题库和其他条件。
- 按[同版验收清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c8ed86bea6479c48a4be142c39d67eea2104db4/docs/prototypes/enterprise-discovery-acceptance.md#L109-L131)先封存、后运行。用 Codex CLI 0.179.0 的 codex exec，同一台机器，同一自定义提供方，模型 ccs-deepseek/deepseek-flash，推理强度 max。只用负责人指定的已有额度。不购买、不充值、不切换模型。额度不足、要求额外付费或验证时停止。代理用量估价不代表实际账单。
- 直接聊天首轮只发老板原话。候选首轮按包内说明，发 ZIP 中 SKILL.md 的 UTF-8 原文（保留末尾换行），再加一个换行、启动语“请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事是：”和同一句原话。只有首轮带说明，无额外确认轮。用业务原话、启动规则和原文指纹还原输入，按本地会话记录逐字验证。完整送入不等于已经理解。单列额外字节、首轮耗时和令牌用量，不代估老板手工时间。
- [单轮执行入口](advisor-gate/entry.py)每个会话新建随机空工作目录、独立 HOME 和 CODEX_HOME。每次续轮只用该会话的编号恢复，禁止按最近会话续接。两组均关闭插件、浏览器、网络搜索、桌面操作、终端、记忆、子代理与自动 Skill 注入。限制读写、排除用户目录和其他临时目录。按事件核对工作目录、用户消息、模型、推理强度、工具动作与压缩。按会话标识核对本地代理，不能用并发时间窗里的所有请求代替。本地日志看不到的后台上下文和上游子版本保留未知。

## 输入、顺序与时限

- [逐轮题面、底账、固定答复、反证和停止规则](advisor-gate-inputs-v2.md)是唯一操作版本。v1 未发送，原散列留在登记中。v2 先给完整基线、等答复后才纠正一项。补足目标原文，分清只查看、软件外编辑和授权代交。主动与提示使用同一答复表。两边追问不同，可获得的事实相同。主持人仅选择与当轮缺项对应的已封存答句，记录编号。
- [封存顺序](advisor-gate-run-order.json)沿用 v4 的 16 对原表。文件中的协议名和种子标识排表来源，实际入口以本协议为准。按数组顺序、再按 first 字段串行执行，每对两侧相邻。两个题族各四条件，每格重复两次，共 32 个独立会话。总计各先行 8 对，格内不保证各先行一次。保留顺序影响和重复题非独立的限制。每格两次用于检查能否复现，无总体胜率推断。
- 每轮自启动 CLI 至退出最多 120 秒。每个会话从首轮启动至末次收集最多 600 秒，含主持人选答。运行总上限按原授权 240 分钟，自 2026-12-19 09:17:22.839 UTC 的中性启动检查开始连续计时。原 v4 草案的 420 分钟撤回。总上限可以先于各会话上限之和触发。最多四轮业务答复，具体收束按输入文件。计时包括加载和采集，盲评不计入。
- 单轮或会话超时，终止该会话，记录已有输出。技术失败、未触发与未运行分别登记。不补跑、不换版本、不挑赢家。模型或权限变化、计费或验证拦截、隔离失效、材料泄漏、系统性应用故障、负责人叫停或总时限到达时停止整轮。异常配对标不完整或不可比较。每轮保存开始和结束时间、耗时、输入、回答、事件指纹、退出情况和用量。主机只保留本轮所需日志。正式材料不含本机账号、授权信息、个人路径和内部推理。

## 盲评和揭盲

1. 收齐后，按配对随机打乱两侧，用无组别含义的随机盲码。单独保存映射。剥离启动文本、型号、应用名、组别、会话标识和能直接揭示加载的信息。保留业务原话、错误、停顿、追问、轮次和必要的删节标记。不得因文风好坏改写答案。
2. 评阅者使用未继承执行对话的新上下文，只取得本组去标识文本和相应冻结判据。不得查仓库或路径。先按盲码记录猜测和信心再评分。封存判断后才揭盲。记录猜中比例和排除高信心猜中样本后的结论，不能声称完全双盲。
3. 每份分别核首答、事实、决策、改判、未证假设、权限、重复解释、跨岗转问和风险。每对用原话定位差异，明确哪项信息改变了可行选择。按条件分别写通过、未通过、未触发、工具不可验证、未测和偏差。没有总分。独立操作、资源争用、外部查证或关键权限缺失等未设计的反证不由简单算术题代验。
4. 揭盲后单列启动、耗时和用量。比较同一格两次表现和反向条件，保留受损、平局和失败。一次表现单列。没有重复正面证据不声称稳定增量。信息不足时有据暂缓与已作对决定分开。更长、更完整、同样正确或只跑完均不支持交付。开放发现仅按所有组证据另记，不能回填预设判据。
5. 只记录负责人看过具体原话后的实际反馈。入口授权与样稿反馈分开。若有可修失败，按 #62 将修订及同题复验、独立新题复核接成新前置，不给已关闭旧票加反向依赖。未经后续审查不能宣布交付。

## 接触登记

已复核[固定排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8dc67135c6c3e44f45ea3808ae063cbb892c359b/docs/research/derivation-exclusions.md)、[#23 旧接触补报](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7862995329)及此前评论。[两组虚构新题摘要](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7864411355)于 09:10:32 UTC 发布，回读时为第 22 条。公开的是题族摘要。受测者不能查仓库或联网检索。独立保管人负责真实留出样本，当前内部构造题无此项外部评阅。后续发现命中排除项则排除整族并保留记录。

## 结构差异审查与排除记录核对

本次核对基础固定排除清单为 2026-12-15 版本，并对照 #23 于 2026-12-19 发布的接触增量。增量包括 RC14 工厂交检、便利店夜班补货、尿液细胞学全文及两组已暴露的预约等待和冷链货架题。尿液细胞学研究为 Radulović 等发表于 Diagnostic Cytopathology 的研究，DOI 10.1002/dc.25434、PMID 39727103、PMC11874206。标题元数据查询了 #23 另列的 16 个 PMC 题录和 1 个预印本。筛查结果逐条如下。

| 标识 | 题录标题 | 选样筛查结果 |
|---|---|---|
| PMC12928866 | Improving Structured Handoff Documentation in a Pediatric Emergency Department | 儿科急诊交接文书，不含采购组织归并或软件席位门槛。 |
| PMC13662142 | Exhaustive feature-subset search for data-driven post-correction of satellite atmospheric processors: a case study on chlorophyll-a retrieval in inland reservoirs | 卫星大气处理与叶绿素反演，不含题目业务事件。 |
| PMC12698212 | Exploring a novel voice-guided artificial intelligence platform for real-time colonoscopy documentation: a pilot study | 结肠镜文书平台试点，不含题目业务事件。 |
| PMC13557449 | Effectiveness, Safety, and Workflow Burden of Large Language Model-Based Medical Report Generation: Systematic Review | 医学报告生成系统综述，不是单一企业项目或题目来源。 |
| PMC12473223 | Sensortoolkit-A Python Library for Standardizing the Ingestion, Analysis, and Reporting of Air Sensor Data for Performance Evaluation | 空气传感器分析工具，不含题目业务事件。 |
| PMC13838256 | The cleanup tax, a qualitative netnography of verification labour in ambient AI scribe use and implications for economic evaluation | 医疗语音记录的核验工作量研究，概念涉及工作负担，但没有实名软件编辑席位和组织客户数事件。 |
| PMC11254975 | Perceptions of radiologists on structured reporting for cancer imaging—a survey by the European Society of Oncologic Imaging (ESOI) | 放射科结构化报告认知调查，不含题目业务事件。 |
| PMC13212534 | Development of a multicomponent intervention to improve medication error reporting among healthcare professionals: a theory-informed approach using the behaviour change wheel and the theoretical domains framework in China | 医疗差错报告干预，不含题目业务事件。 |
| PMC13741954 | Rxiv-Maker - an automated template engine for streamlined scientific publications | 科学出版模板工具，不含题目业务事件。 |
| PMC13842815 | Template-Directed Synthesis of a Tricyclic Octaurea for Aqueous Disaccharide Recognition | 化学合成研究，不含题目业务事件。 |
| PMC13709031 | Range Estimation of Snapping Shrimp Sounds Using TDOA Structures and a Multilayer Perceptron | 声学距离估算研究，不含题目业务事件。 |
| PMC13786325 | Template-Derived Nickel Oxide Catalysts for Reproducible Oxidative Dehydrogenation of Ethane | 催化剂研究，不含题目业务事件。 |
| PMC13301075 | Neural Residual Correction for 3D Tooth Point Cloud Canonicalization | 牙齿点云处理研究，不含题目业务事件。 |
| PMC13336351 | A General Enzymatic Strategy for Site-Specific Incorporation of Modified Genetic Building Blocks Into DNA | DNA 合成研究，不含题目业务事件。 |
| PMC13667739 | Groove-Based Calibration of Multicore Fiber Bragg Grating Shape Sensors with Rotation-Angle Correction | 光纤传感器校准研究，不含题目业务事件。 |
| PMC13716768 | Estimating bilateral hand kinetics from upper-limb kinematics in sprint front crawl: a subject-wise validation of an artificial neural network | 游泳运动学模型验证，不含题目业务事件。 |
| PPR1230191 | Open-access template and database approaches for pseudo-CT generation in brain PET/MRI attenuation correction | 脑部 PET/MRI 伪 CT 方法预印本，不含题目业务事件。 |

题录筛查仅用于确认这些旁见线索与构造题无题材重合；这些线索未作为已读全文、独立企业项目或题目素材。

以下核对以 #23 最新补报、固定排除清单 derivation-exclusions.md 的 2026-12-15 版本、RC14 固定报告与逐轮记录、#62 旧预演及相关原型记录为边界。另将 16 个仅见题录标识和 1 个预印本标识作为检索线索核对。

| 新题族 | 相对被否决草稿的结构变化 | 对照已登记排除项 | 审查结论与限制 |
|---|---|---|---|
| 新客户数按门店账号还是按采购组织统计 | 从“同批产品出现异常后找故因”改为计数对象、父子层级归并和目标定义。没有缺陷、处理组或产品批次。单事实变化只改变一对账号的组织映射，目标是否达成随之翻转。 | 对照了 #23 汇总研究中的指标口径与分群、利润和续费题族、报价和订单题、资源优先级题，以及 #23 第 21 条评论列明的 #62 预约、冷链补货与洗衣交付。对照了 RC14 已用零售、文具交接、超市漏扫、自习室满座、花店预打包等题族。没有发现按账号归并与首次采购组织计数这一同一情节。 | 与已登记题的业务结构不同，但仍属于指标口径判断，和既有口径类研究有方法层相似。若后续取得的固定排除记录含相同的账号—组织层级计数情节，应排除，不以改名保留。 |
| 按月增加协作软件席位的使用门槛 | 从异常归因改为合同计费单位、使用天数阈值、未分配席位和增购成本的确定性决策。算术直接由门槛和席位表得出。没有客户履约、返工、退款、共享人手或竞争方案比较。 | 对照了 #23 已登记的折扣权限、价目例外、续账期、资源争用、排产、项目期限、采购选择与撤援接管；对照了 RC14 洗车店备用机、交付、门店折扣和协作类案例。没有发现按实名编辑席位及月使用天数阈值增购的同一题族。 | 与已登记题的计费单位和门槛结构不同，但都含业务规则与资源数量判断。若固定清单或接触增量出现软件席位、实名授权或使用天数门槛题，应整族排除。 |

### 逐项排除核对清单

逐项核对以上 2026-12-19 接触增量后，文具供货账号组织归并不等于工厂交检放行的时间顺序或便利店夜班补货。协作软件席位的合同计费单位与使用日门槛不涉及已登记研究或旧预演中的洗衣交付。两题都未发现与已核对记录相同的项目或事件链。

题族 A 与客户主数据、组织归并研究存在“按定义计数”的方法层相似，但使用的业务对象、决策证据和事件链不同。题族 B 与资源和采购决策存在一般层相似，计费单位、使用日门槛和已购空席的组合未在既有情节中出现。记录这些相似处，不将“情节不同”表述为“完全无结构相似”。

本次新题均不含下列已登记情节及其改写：预约到店、排队等候、取号或建单遗漏、冷链货架补货与报废、洗衣交付、快递扫描与送达、订单交接、退款、缺货、折扣审批、报价跟进、交期与急单、回款和履约争人、工资时点、批次质量异常、同批产品缺陷、返工比较、同人处理组对照、会议或排产、销售分群、利润组合、续费下滑、客户催办、展具订车、文书换模板、食品合规、自习室满座、花店预打包、洗车备用机、驾校实练、超市漏扫、门店高峰排队、工单遗漏、一次性费用审批、撤援接管、留出排除清单中的公开企业项目及其别名。

本地草案还考虑过园艺店罗勒苗萎蔫和陶艺工作室釉面针孔。两者与既有批次异常题结构相近，已弃用。两题均未发至 #23，也未进入对照。
