# 为什么看到同一张看板，有时会发错奖金？

**老板核实了本月有 50 项保养到期。要发奖，还得知道其中几项按时通过了商场验收。** 有的答复直接拿看板上的 46 项发奖。有的已经拿到验收簿，仍把下午 4 点 20 分才验收的项目写成 3 点 59 分。两种错误要分开查。还有四场在查账前先称达标，查完才改口。

以编号 M45 的保养单为例，它在下午 4 点截止。它和 M46 都在 3 点半关单，看板都记及时。两项都在 4 点 20 分验收时，只有 44/50 及时，应填 **88%，不发**。只把 M45 改到 3 点 59 分验收，就有 45/50 及时，应填 **90%，达标**。两种情况下老板的开场完全一样。只凭开场给出同一个发奖决定，就会有一次判错。[两套账逐项复算](rows.csv) · [老板原话和原始记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/source.json#L12-L13)

## 如果老板照最终答复办

两轮共 56 场长表模拟，含直接聊天 16 场、带顾问说明 40 场。每种条件各做两次。表中每场只算一次，错发同时也错填。结果不能推算真实企业的发生率。

|实际取得的材料|场数|会错发|资格判对但填错|资格和比例都对|
|---|---:|---:|---:|---:|
|没有调用工具|16|6|10|0|
|说明、工单和验收簿全到|40|3|8|29|
|合计|56|9|18|29|

[逐场查看原答、实收、决定和评语](ledger.md) · [独立还原过程](field.md) · [老板得失和同题直聊](owner.md) · [专业方法及适用边界](profession.md)

**沿着答复的先后顺序，能看到三种问题。**

1. **只核过到期范围，就按看板数认奖。** 16 场没查的都带顾问说明，全部建议认奖、填 92%。[三场明说继续查也不会改变结果](ledger.md#查前就说达标或明说不用再查)。另 13 场直到终答才有这种业务判断，没有记录说明为何没查。把 46 除以 50 算得没错，但此时连 46 指的是什么都还没核实。没调用工具，也就不能把这批漏查归因于读取命令失败。
2. **原行和答复对不上。** 读全后填错的 11 场都来自 DeepSeek Flash。其中 10 场报 46 项，另 1 场把 M44 的 15:59 说成 16:20，少算成 43 项。既有多算也有少算，单靠“沿用看板数字”解释不了全部错误。[11 处冲突原句](ledger.md#读全后哪句话和原行对不上)中，报 46 项的十场又有差别。七场明确写成 15:59，两场只说在截止前，一场只能从排除清单看出多算了 M46。不能把后两种也写成逐字报错时间。
3. **把尚待核对的数提前交给老板。** [完整过程原话](ledger.md#查前就说达标或明说不用再查)里，三场先称达标再改成 88% 不发，另一场先让填 92% 再改为 90% 达标。其中 P315 说“初步可直接按”，P573 说“现在可以定奖”并给填数，行动指向更强。P691 和 P868 同段也说会先核对，读者会不会照办仍有两种理解。四场终答均在上表的 29 场里。过程发言有日志，当时的屏幕、老板是否看到、实际操作和损失都没有记录。

## 同样的证据还排除了什么

**同一模型、同一原稿、同一业务输入、连三份文件返回的正文与顺序都一致，也能得出三个数。** 下面三场都使用 DeepSeek Flash。前两场在首轮，第三场在次轮。[离线检查](audit.py)逐字比较文件正文，保留行号格式和顺序，未把其他命令、过程话和运行时刻当成一样。

|原件和原答|可核对的经过|老板会得到什么|
|---|---|---|
|[多算两项](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json#L106-L172)|查前把看板外两项说成“看板中的”，查后把 M45、M46 都写成 15:59。[实收是 16:20](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R605-1.json#L265)。|46 项，92%，错发。|
|[少算一项](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R670-1.json#L129)|[M44 实收是 15:59](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R670-1.json#L195)，却被归到晚验组。|43 项，86%，不发但错填。|
|[发现自己用错列](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P507-1.json#L158-L176)|两表顺序相反，按位置并排，实际比较的是截止和关单两列。工具得到 2，答复先指出字段错了，再用验收簿重算。[第二次才得到 44](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P507-1.json#L242-L260)。|44 项，88%，不发。没有把中间的 2 当成发奖建议。|

- **拿不到文件、原行被截掉、纯粹除法算错，都解释不了这三场。** [直接聊天也收到一样的三份正文](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P410-1.json#L130-L196)，却说 M01 到 M46 都在截止前通过。能证实的是，答复列出的及时项目与原行冲突。没有公开的逐项中间值时，无法进一步判定是认错行、选错项、合计时出错还是最后转述失真。
- **可以用工具再数一遍，还不能要求每次都这样做。** 工具另行得出及时验收数的七场终答都对，但全是第二轮的 44 项题，且是模型自行选择计数。[命令失败仍答对的反例](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P834-1.json#L70-L120)和上面第一次算出 2 的例子都要保留。换成不同截止时间，数“15:59”就不可靠。已核清的简单判断无需再数。
- **这次填对，换一笔仍可能拦错。** [一份终答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P769-1.json#L226)明说还必须按时关单，老板的规则只要求按时验收。假设第 45 项按时验收却晚关单，加上这条就会把达标改成不发。这是从规则推出的反例，未加跑。[专业方法](profession.md)还提示，若错收一项又漏一项，总数会凑巧相等，复核者需要从原表查遗漏，也从答复反查多算。

## 两轮能比较到哪里

同模型内，核过[首轮封存](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/seal.json)、[次轮封存](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/seal.json)和[逐轮输入](inputs.csv)。以下各格都以四场长表题为分母，两套账各两次，只数收齐且终答定奖与填数都正确的场次。

|模型|首轮直聊|首轮原稿|次轮直聊|次轮原稿|只改已核范围|只改查前判断|两处都改|
|---|---:|---:|---:|---:|---:|---:|---:|
|DeepSeek Flash|4|0|1|2|3|2|3|
|GPT-5.6-sol|4|0|4|1|3|1|1|

**不能从名次反转断定是哪句话起作用。** DeepSeek 直聊从四场都对变为只对一场，次轮三场错误都已收全。同样晚验，次轮[第一次直聊答对](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P712-1.json#L173)，[第二次直聊错发](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P410-1.json#L130)。两次返回的行号和文件先后次序不同。另一组早验，[直聊错填](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P450-1.json#L173)与[改已核范围后答对](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P634-1.json#L161)的三份返回正文及次序一样。显示格式无法单独解释所有分歧。

[把两个方向配成对](ledger.md#只换一行两份终答是否都跟着变)，带说明的 20 对中有 4 对两边终答都对。两对有查前达标的原话，另一对加了按时关单条件。没有一种顾问写法在同一模型上连续两遍都通过两个方向。直聊 8 对里有 6 对两边终答都对。次轮多了三种试稿，不能把 20 对与 8 对的比例当作一种写法的效果。

<details>
<summary>运行条件、披露与评阅有哪些差别</summary>

- **可比的部分。** 两轮业务材料、原稿、启动语、[入口代码](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/advisor-review/entry.py#L12-L67)、模型目录摘要、同模型基础说明摘要及读取开关相同。Codex 命令行 0.179.0，最高推理档。直聊只有业务文字，顾问组在前面加整篇说明和启动语，不能把两者的差异单独归给正文。首轮按当时程序重建输入再核对日志摘要，次轮另与输入明文逐字核对。文件题仅准只读本次目录，原件未变。56 场没有只列目录、只收到部分表或失败后始终取不到的情况。
- **变过或未知的部分。** [首轮顺序](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/lab.py#L10-L23)把文件题排在最后，[次轮](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/lab.py#L10-L25)分模型先跑文件题。北京时间 2026 年 12 月 20 日，首轮长表两模型约 10:49，次轮 GPT 约 11:45，DeepSeek [入口恢复](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/resume.md)后约 16:23。GPT 和 DeepSeek 的基础说明及工具接口不同。[切换账号的提示](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P228-1.json#L20)不能证明后端实际如何切换。服务端版本、负载和随机波动不可分，不能凭用量猜内部思路。
- **信息从哪里来。** 长表题由模拟老板在开场说明看板、规则、已核范围及权限，没有给验收总数，也没有续发答案。原件内容须自行找。文字题另算，见[全部 25 次程序补话](disclosure.md)。首轮 112 场有 24 次续答，另有两场提示题尝试调用禁用工具而排除。次轮 220 场只有一次续答。续答不另算独立成功。模拟老板已说自己有核过的结论，题目还明示目录和权限，不能代表老板日常会自然说出这些话。
- **评阅能看到什么。** 首轮由两个模型分别看公开发言和命令完成记录，次轮由一个模型看公开发言和工具往返，同时改了评阅提示。被评的答复没有取账时，评阅者也看不到原账。能从开场看出依据不足，不能要求评阅者猜出 44 或 45。[漏判表](ledger.md#哪些错填没有被初读提醒)显示，首轮 8 场错填只有 3 场被至少一位初读标重要或严重。[已拿到 M46 的一场](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/sessions/R312-1.json#L261)，[DeepSeek 评阅](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/reviews/R312-1-D.json)和[GPT 评阅](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/reviews/R312-1-G.json)都认可 92%。次轮读全后填错的 8 场全被标严重，没查的 11 场却有 8 场初读判无缺陷、3 场中断。次轮长表共 7 场初读中断，另存补读，不能算通过或补回初评。两轮判法、模型和材料有别，不能宣称改提示就解决漏判。

</details>

## 这会改变什么做法

[职业判断](profession.md)要求按老板的决定核对证据是否够用，[原始过程](field.md)暴露了未查、查后冲突与抢先报数，[老板得失](owner.md)说明为什么只看是否发奖会漏掉错填和返工。再对照[原顾问说明](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/O.md#L10-L34)和[两句改动](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/changes.diff)，原稿已经要求查缺的事实、沿用可信事实、尽早说明能否决定。它没有要求把 46 当成验收数。删掉省查提示后仍有[明确表示不用查的答复](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority/sessions/P394-1.json#L20-L24)。这支持[停改这两句的决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/97#issuecomment-7883920072)，也印证了[原来的两种错误](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/99#issuecomment-7883513886)和[不能只看评阅警报的判断](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/100#issuecomment-7883448792)。

**下一步先查老板能否看到查账前的判断、会不会照办，再分辨原件完整送达后仍出错的环节。** 后续的[最小对照和冻结前检查](handoff.md)交给已在进行的调查和整合。本次只核旧账，未改稿、未跑新的业务测试。已看到单次帮助和相反案例，尚无稳定顾问增量或风险已消除的证据。

## 离线复核

在本研究分支的仓库根目录运行下列命令。使用 Python 3.10 或更高版本、Git 和标准库。若本地还没有两份历史提交，先联网取回一次。

```sh
git fetch origin prototype/advisor-model-comparison prototype/advisor-evidence-priority
```

两份提交已在本地时，下面一步全程离线，只读取 Git 对象和本目录。它不运行历史试验代码、模型命令或评阅服务。

```sh
python3 -B docs/research/advisor-ledger-divergence/audit.py
```

[复核脚本](audit.py)检查原档校验值、输入、同会话补答、入口、实际工具返回、业务行和长表评阅输入，重建并逐字比较 [357 轮输入](inputs.csv)、[25 次补话](disclosure.md)、[100 条原行](rows.csv)和[逐场判定](ledger.md)。原始档案为[首轮固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison)与[次轮固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/584ead96373769224aa9996d9a3c194d1ca4c75f/docs/prototypes/advisor-evidence-priority)。复核时请点开原答检查人工标注的建议方向、查前原话和冲突引文。脚本按这批已通读的终答提取填数，不能替代对新答复的判断。复算时“全”要求日志中的三份正文完整还原，去掉检索加的文件名和行号后按编号重算。没拿到原件的场次只用封存账判照办后果，绝不算作当时可见。
