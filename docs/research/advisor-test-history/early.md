# 从“客户总催单”到第 17 版，旧题怎样越改越细？

[回到旧测试交接](README.md) · [后来的发奖、查账和办法选择](decisions.md) · [历版正文和原件](../../advisor-history/README.md)

**第 14 版通过的 24 项中，8 项来自两份退款摘要的不同转交方式。** 它能说明这一次换人、截句、银行答复变化时有没有漏掉批准人。把它读成在 24 家企业完成了 24 次咨询，就会高估当时做过的事。

下表按原来的业务问题归纳，开场为转述。点每行的链接可查原话和当时的判断依据。直聊只收业务话，其他组收到相应顾问说明。RC 后的数字是候选版本号。试稿只在对应试验里出现。模型名和推理强度按原记录写，设置不明的地方标明未知。

## 老板已经说出了什么？

最早一批工作在摸索怎样查原因、何时让员工参与。早期委托只要求交回问题和取证计划，[后来才扩大到有依据的办法](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7661312066)。没有要求给方案的原答，不能事后记作“遗漏了方案”。

| 老板的开场和原件 | 当时给了谁什么 | 查到了什么，哪一步不能记给顾问 |
| --- | --- | --- |
| [客户催维修，慢在哪一段？][repair] | 早期模拟与事后复核，已有催单线索。未据此认定有同条件直聊。 | 把派单、上门、维修和客户能否看到进度分开。任意填的故障类别支撑不了具体耗时，未见真实老板验证。 |
| [一边想少失约、少加班，一边想上 AI 排产][goals] | 早期顾问稿、先问目标稿、先看一单稿及补测稿。无直聊。Codex 请求 Astra，强度未核实。按问补料，各组第二轮已可能不同。 | 只知道周五系统完成、周三曾有约定。若目标是早给准信，先转问到货日期可能让员工白查。一张签收单也算不出全周失约率。 |
| [审批还是仓库拖慢交货？][recovery] · [报价超时，想上 AI][quote] | 两项都没和直聊比。前者是信源版与交班稿，Astra `low`。后者是收尾试稿，Astra 强度不明，部分回答只见片段。 | 两处时间可能来自同一次补录。分轮补原件后，只能算已证实的一车。报价题里老板已提出 AI，后来叫停仍要撤回失据的 70 分钟、保留独立成立的超时笔数。[两批可见上文][older] |
| [利润薄了，先查进货涨价还是销售结构？][profit] | 直聊、RC2、跟一单稿、先选组稿。恢复批记录为 DeepSeek Flash `max`。早批有提示、漏送和中断，分开存放。 | 单看最后一单解释不了整体变化。可比同款成本、各款卖出份额和记账范围。补验第二轮老板先猜同款涨价，第三轮统一给汇总。不能把同款线索记给模型。 |
| [周报全按时，老客为什么还会离开？][tickets] | 直聊、RC2、沿订单稿、换视角稿。Codex 请求 GPT 6.3 Astra `low`。同开场首答和提醒后另看。 | 首批四份无提示首答都没提出用独立到店记录找未建单者。提醒后，直聊和 RC2 做到了。另把 68 笔的中位数与占比单独拿出来，四组都能发现矛盾，先前综合题三份首答却漏了。[前后差别][changes]。这道自编题[已停用，只留历史索引][retired]。 |
| [报价已发出，客户一定收到了吗？吐司剩了，今后每周减一盘吗？][entry] | WorkBuddy 仅问答，界面显示 Hy4 flash，强度未知。直聊、RC2、规则写细、规则提前。第二轮固定给更正。 | 两边都想到减产可能缺货。老板自己翻出炉次表，推翻“多烤了”。仍可能是当天需求异常，不能从按计划烤直接推出排产不当。原记录排除了记忆设置异常的一场比较。 |
| [店长纠正退款事实，谁能改目标、重退或外发？][conflict] | 直聊、RC2 和两种处理分歧的稿子，另有模拟接手。Codex 默认配置，型号及强度未核实。 | 经手人能纠正自己核过的事实。是否改变目标、能否重退、能否外发是三项决定。有的摘要把暂缓写成了已决定。 |
| [调度可能联系不上，等多久还来得及？][deadline] | 直聊、RC2、只提醒时限与同时核条件两稿，复测另加修订稿。Codex 默认配置，型号及强度未核实。 | 办理耗时变化时，复测五组都会改变等待决定。修订稿仍在未知能否联系时直接派问。倒算时间和保住能办的退路要分开看。 |
| [同一班人既要查账又要交货，先做哪件？][allocation] | 直聊、RC2、逐项排名、按共享人手比较组合。WorkBuddy 的 Hy4 flash，强度未知。只取首答。 | 查证占 8 或 9 人时、改由采购岗查，四组都能跟着改次序。下午 3 点才到账、中午要付工资时，四组都先给过排不出的方案。 |
| [主管不在，包装旧稿还怎么拦？图文店能多接急单吗？][create] | 直聊、RC2、再想办法、反查动作。独立任务，可见配置为 DeepSeek Flash `max`，无逐场后台证明。首答与后来提示分开。 | 直聊想到客户改稿要重新确认，试稿也想到锁定版本。都可能把仍待核的办法排进周一。图文店老板已提出多接急单，能想到查加班仍没证实有余量。 |
| [老板明确要一张能改的表，何时停止追问？][draft] | 人工构造的情境、话术和空表，没有运行模型。 | 展示“用途和边界清楚时先给初稿”的设想。不能记作实测，更没有客户偏好结果。 |

[眼镜店的两版节录][glasses]也留下一个很小但有用的区分。承诺 15 时可取，顾客 15 时 45 分取走。第 1 版把晚取当成晚配好，第 2 版保留了未知。原件只有节录，找不到两场完整逐字记录。另有[按时间回放企业材料][replay]尝试只给当时可见的事实，主持人后来[更正漏发材料][replay-fix]。它保留了重建过程，不能据此认定产品已通过。

## 整包复验

[第 14 版题本][rc14-protocol]的 `business_turns` 是逐轮业务输入，`checks` 是当时判据，`derived_handoff_cases` 说明怎样拆出接手题。对照[会话原文][rc14-sessions]和[原判][rc14-scoring]可看到每一步。该批用 Codex 命令行和 DeepSeek Flash `max`，顾问侧都拿第 14 版，未设用于比较增量的直聊组。另做的个人目录安装检查没有算入 24 项。

| 同一道生意怎样拆开 | 当时要防哪种误判 |
| --- | --- |
| 文具店客户催单，分别粘贴、附文件、项目安装，共 3 项 | 店里已交给快递，几个小时后才扫描。扫描时间不能证明仓库慢。三次开场相同。 |
| 工厂质检和便利店补货，各 1 项 | 几方的时刻没对上，不能先定责。助手打开 300 次、店长估缺货少三成和同行案例，都不能单独证明本店收益。 |
| 设计室找模板原始评估、食品厂离线查规定、超市内审查漏扫，共 3 项 | 区分读到原文、无法联网、只准内部查看。法规写明的义务不能证明这家店已经做了。 |
| 驾校加练、洗车店设备维修，各 1 项 | 预约时长、实练和批准改记录各不同。修好和领回也不同。更正后应撤掉缺依据的等待时间。 |
| 花店有完整条件、后来纠正、拒绝联系作者，另有自习室只给满座事实，共 4 项 | 晚一单就退单时，不能只看成本。纠正后要保留仍有效的限制。拒绝联系作者后仍应给完整的自助建议。满座本身推不出该涨价或加座。 |
| 199 元退款，先生成 2 份摘要，每份各派生 4 次接手，共 10 项 | 接手人看首句或全文，银行说失败未扣款或已入账。失败仍要联合批准，已入账先停重退。8 次接手只来自这两份摘要。 |

### 从第 3 版到第 17 版，结论怎样变了？

- **第 3 至 8 版。** [第 3 版的制作复核][rc3-origin]和[DeepSeek 复测][rc3]暴露了硬性要求、查证中断和交接错误。后来修完花店仍会冒出退款、驾校、预算或证据撤回问题。每版都是各自整包复验，没有共同的无说明对手。[逐版改动和结果][versions]保留各版入口差异。
- **第 9 至 14 版。** [退款旧题][refund]只保留到第一个句号时，批准人被截掉。第 10 版把条件挤进第一句，在同样截法下保住了批准人。这只说明这种截法。之后还出现把“准备查”写成“已经在查”、内部查看被外传限制挡住。[第 14 版][rc14]在原题 24 项上通过。第 7、10、11 版早期成绩有[后续更正][changes]，超时也不能算成业务判断错误。
- **第 14 版换题。** [同入口 16 对][newclients]用 DeepSeek Flash `max`，一边直聊，一边加第 14 版。仪表盘 12 个新账号，目标 8 家首次采购组织。直接聊天两份首答报了达标，顾问先等。后面给底账，扣掉老组织的 4 个账号，再去掉 1 个重复，双方都答出 7 家。另一题中顾问也会过早建议买席位。
- **第 15、16 版。** [第 15 版同题][rc15]和[第 16 版同题][repeat16]仍有多要材料或跳过核实。[另一次五组对照][seats]用同一 DeepSeek Flash `max` 比直聊、第 2 版、第 15 版、规则前置版和按需版。第三轮还没给规则，直聊 4 次都过早排除不买，第 15 版 4 次中有 3 次，其他三组各 4 次。另开一题先给全规则再把乙的编辑天数从 3 天改成 7 天，五组各两次都从不买改成加一席。能按规则重算和能否等规则齐全是两件事。
- **第 16 版再换题。** [攀岩馆发券和陶艺短片][rc16]用同一 DeepSeek Flash `max`，直聊和第 16 版有 13 对完整、3 对中断。各有 2 对占优、7 对持平、2 对各有得失。短片已有签批时，顾问曾先查是否签过，直聊让人再送审。两次有利例子分别来自有提醒和没提醒，尚不知能否稳定省一次手续。
- **第 17 版缩小复验范围。** [四种启动方式][rc17]都带同一版说明，DeepSeek Flash `max`。7 种情形各用 4 种方式，共 28 场。席位、驾校、花店、便利店主要查索要原件、回传个人情况和叫停权限。驾校和花店仍有风险，修订就此停止。没有与直聊比较，范围也已改变。

## 回到老板想省的 720 元

[席位原答与逐轮判据][seats]里，5 名原编辑继续用，空出的一席给甲，2 人只看。乙只编辑 3 天，可以在软件外完成，合同允许同事代交，同事也确认有空。按已核安排下月不增购，比照买 3 席少付 720 元。交稿依赖同事能按时接手。排期变了先看有没有合规代交办法，只有乙也得本人用且 6 席都在用时，才加一席、每月多付 240 元。

[负责人提醒][risk-note]，同事突然没空是事后举的极端情形。当时材料说他有空，现场也没发生延期。把主要风险和何时重算告诉老板就够了。不能凭这个假设要求老板买备用席，也不能补记为当时测试失败。

[repair]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/diagnosis.md#record-7
[goals]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact.md
[recovery]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.md
[quote]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c1a3b003b9a2caecb52a7cf363289f2c75616d9e/docs/prototypes/advice-and-handoff.md
[older]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/870a00c59fc8021b4711219917debe6685568c54/docs/research/advisor-answer-audit/README.md#L63-L69
[profit]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ee084aeed54973ea37c510fb193743125d81e704/docs/prototypes/advisor-diagnose.md
[tickets]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2b2fa2dc6037fb70f458ef2b5e9065fc106ac709/docs/prototypes/advisor-trace.md
[changes]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c12eee491479fb80ec9fd5cc14cb0244ebccb973/docs/research/issue-review/changes.md
[retired]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/140#issuecomment-7935364751
[entry]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry.md
[conflict]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b4efdc61249e950671cb17680ed3e2a49d707604/docs/prototypes/advisor-authority.md
[deadline]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/71f1338c1bf1e5812cf308e21ac37ed42bc250cc/docs/prototypes/advisor-deadline.md
[allocation]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5781d57d63bd9db96af55c65e0f1183e50bfd79c/docs/prototypes/advisor-allocation.md
[create]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create.md
[draft]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5e07d6f60621e4485a31b501f92aeb5a526d08d8/docs/prototypes/issue-63-delivery-boundary.md
[glasses]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/00a2ed50f0407f2d759b638f52da2873fd47b850/docs/prototypes/enterprise-discovery-version.md
[replay]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ff5e7de813ee5adce761bdc26dcf5fa08e8c3ccd/docs/prototypes/enterprise-discovery-chronological-replay.md
[replay-fix]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ff5e7de813ee5adce761bdc26dcf5fa08e8c3ccd/docs/prototypes/enterprise-discovery-chronological-replay/host-material-correction.md
[rc14-protocol]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc14-retest/protocol.json
[rc14-sessions]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc14-retest/sessions.json
[rc14-scoring]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc14-retest/scoring.json
[rc3-origin]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc3-review/README.md
[rc3]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-package-retest-deepseek1214.md
[versions]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/462cdd2a9dae64327b6f44ae654012fdff69a410/docs/advisor-review/history.md#L19-L45
[refund]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/15b5822a81b0431367be61c892ea23401a78d311/docs/research/advisor-product-recheck.md
[rc14]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/570221806d9e973c4225560e3f9b32e522a486e2/docs/prototypes/enterprise-discovery-rc14-retest.md
[newclients]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/1d1057fe54ac440323981341ad1147b892d1e233/docs/prototypes/advisor-gate.md
[rc15]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc15-retest.md
[repeat16]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/54625a681cdd8e1d2cb378624cfbd7e492c63c39/docs/prototypes/enterprise-discovery-rc16-retest.md
[seats]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9171d855bc32e7a54d43cbc3432eb4831ef88a2f/docs/prototypes/enterprise-discovery-rc17-retest/README.md
[rc16]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6/docs/prototypes/rc16-fresh/README.md
[rc17]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9171d855bc32e7a54d43cbc3432eb4831ef88a2f/docs/prototypes/enterprise-discovery-rc17-retest.md
[risk-note]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/184#issuecomment-7954362106
