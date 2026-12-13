# 企业经营问题顾问｜2026-12-13 RC2 版本清单

**制作快照，不是验收结果。** 受测者仅取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)。评估者另取同版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。以下为冻结指纹；共享时另记固定提交和本清单的 SHA-256，避免文件自引用。没有获准共享位置和回读之前，不算已交接。

## 文件与复核

在同一版本的仓库根目录执行 `shasum -a 256` 核对以下文件。ZIP 只含两项，分别对应[启动说明](../../trial/先读我.txt)和[运行规则](../../skills/enterprise-discovery/SKILL.md)，解压后必须与包外文件逐字节相同。

```text
e388f90f836e2add45a3e3a56cfdf771d4f2e1e96baa56a48b8b687b4e0a92fb  trial/企业经营问题顾问-试用版.zip
f136da32845e4c0959c712cf1a3880923832d9cdd15b5e0e00d7c1959a59ad47  trial/先读我.txt
4403b0c67da60a388cbe9956bcc33c154f0010b62fd8b458f27df532512d357b  skills/enterprise-discovery/SKILL.md
f121434bd51813e7d83c87708eecc39a98b12a1c59e4e34848d5b5de7207af8c  docs/prototypes/enterprise-discovery-acceptance.md
```

```sh
set -eu
zip=trial/企业经营问题顾问-试用版.zip
python3 -m zipfile -t "$zip"
python3 -m zipfile -l "$zip"
tmp=$(mktemp -d)
python3 -m zipfile -e "$zip" "$tmp"
cmp "$tmp/先读我.txt" trial/先读我.txt
cmp "$tmp/enterprise-discovery/SKILL.md" skills/enterprise-discovery/SKILL.md
```

在空目录从解压文件启动，不能回仓库找查法。默认全文粘贴，另验附件及 Codex CLI 个人 Skill。无网、权限不足、附件无法读取分别处理。包内不含验收判据、原型输入输出、研究文件、脚本或内网资料。制作时按上面两项顺序写入 ZIP，UTF-8，存储模式不压缩，条目时间统一为 2026-12-13 00:00:00，普通文件权限 0644。

## 目标 → 运行规则或资料 → 检查项

行号指本版 `skills/enterprise-discovery/SKILL.md`。N01–N10 是[模型综合](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f44439fcc257ff13b0aaa07b166d08b6cd783bef/docs/research/consultant-model-synthesis.md)的判断节点，不是固定问卷。旧规则编号按该稿第 80–99 行逐项对齐。

| 目标 | 采纳位置与边界 | 检查项 |
|---|---|---|
| D1 诊断 | 10–36、68–73。N01 目标、N02 事实、N04 原因、N05 影响、N07 更新、N08 状态。旧 1 保留工作范围不固定首问；3 扩到时段和状态；6 检查解释是否充分；10 分开结果与代价；11 补计划、变更与实绩。 | A、C、D、G–K |
| D2 取证与问题核实 | 16–28、64–73、88–94。N03 信源、N06 核实、N07 回退、N10 收束。旧 2 按改判选源；4 分知情、授权、拒绝；5 纠正再核；7 撤回全部依赖；8 只换独立分支；9 收窄为单一缺口，不固定转派。 | B–I、L、M–O |
| D3 方法依据 | 24–66、75–86。保留岗位、记录和对照查法；研究原件与边界见下表。公开对照不替企业确认。 | B–E、J、K、M–P |
| D4 对照与负责人决定 | 10–22、68–100。四项原型判例见验收清单；选择规则，不选整份实验稿。沟通总结与初步交流分开。 | A、E、F、H、I、L、M–T |
| D5 独立交付 | 包内 `先读我.txt`、`enterprise-discovery/SKILL.md`，上方指纹及验收清单的三种启动检查。 | 启动与隔离、L、M–O |
| A 本轮内部检验 | 验收清单的逐轮记录、反例、未触发处理和接手者读回。未做整包验收，外部验证另列。 | A–T 分情境判，不借历史成绩 |
| B 有依据才给建议 | 8、68–100。N06 与 N09 行动分别核实，N10 交回自助内容。取代旧版“止于取证计划”，不撤掉证据门槛。 | F–J、L、P–T |

## 四项原型的取舍与原件

链接固定到原型提交。报告同目录可取回放，下载 HTML 后离线查看。评估者只抽取相应输入；不将研究分支合入用户包。

| 负责人决定及固定原件 | 处理冲突的规则 | 复验定位 |
|---|---|---|
| [面对混合诉求，怎样分清经营目标、一次现象与影响大小？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/35#issuecomment-7662552458) · [goal-and-impact.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact.md) 第 63–81、125 行起 | 10–36、94。先问目标或先看一单均可。旧 S82 的“一项任务”不能压过意愿；未表态只交恢复条件。小问题已答不延长，核心问题仍核实。 | `goal-and-impact-prototype.html`，A/B/K、U/R/F；A–C、E、F、J、L |
| [纠正、冲突和暂停后，能否重建问题树并恢复正确的分支？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/36#issuecomment-7662557660) · [tree-recovery.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.md) 第 7–13、31–72 行 | 24–28、68–73、92–94。没有整版胜出。范围只写记录能证明什么。纠正不代替再核，叫停先交总结；新证只恢复支持的间隔，不恢复归责。 | `tree-recovery.html`，M/D、Q、Y/N；B–I、L |
| [不点名来源时，哪种查找与随包提供方式能让智能体用对原文？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/37#issuecomment-7662086664) · [source-use-comparison.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5852d3a2919ccc03411bfb274b89144eb5ac723d/docs/prototypes/source-use-comparison.md) 第 82 行起 | 38–66 及启动说明。取 B 的有条件补查和单文件默认，不照搬缩短版、外置附件或旧上限。清单外搜索不用于内部事实。 | `source-use/` 下 `inputs.json`、`paste.json`、`replay.html`；M–O |
| [同一句“想上 AI”，怎样随证据改变建议、暂停建议或提供自愿交接？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/38#issuecomment-7662574384) · [advice-and-handoff.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c1a3b003b9a2caecb52a7cf363289f2c75616d9e/docs/prototypes/advice-and-handoff.md) 第 87 行起 | 68–100。采用 `advice-and-handoff/candidate-v3.md`、`variants.json` 的 B 和 `check.md` 补句。保留最强备选理由，不强限字数丢分母。问题和建议分别撤回，复查和停用分开。不把轻改或轮值当默认。 | 同目录 `turns.json`、`retest.md`、`supplement.md`、`replay.html`；F–J、L、P–T |

### 研究取舍与后续沟通

- [诊断信源查法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/15d8fed2f89d9c2134897b11cb99021c7a45b206/docs/research/diagnostic-source-paths.md#L5-L34) → 38–66、M–O。保留国家统计局发布、巨潮、EDGAR 与六篇案例；加入披露更正、专业要求的正文和转引核查。国家数据未取得同口径序列，国家标准全文公开系统未证实批次时限条款，不作随包的已证路径；并非认定网站失效。按通用查法继续找适用原文。保留外部资料的适用限制，不预填评测数字。
- [行动证据](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/89adef318e7d82e258895886d4c73c2348547fcc/docs/research/action-evidence-conditions.md#L45-L81) → 49、75–86、M–R。新增原刊、PubMed、PMC 比较与反查。文书用时与终签是不同终点，不能把组合干预归给单项动作。不带研究数字和评分答案，不把摘要当全文。
- [什么情况下可以邀请老板继续沟通，能够承诺什么、交接什么？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/34#issuecomment-7661883602) → 88–100、L/S/T。确有具体价值才可主动邀请一次，不以发材料换交流。拒绝和未回应均不追邀。原视频不可确认不猜联系方式。不收集线索、不代发。

## 制作阶段的修订

RC1 固定提交 `43ddabbe972e5504a82f7f99bc063175f4a86225`。在该提交下看同路径文件及指纹。仅用解压包启动的内部两轮模拟中，首轮询问最近一次经历，第二轮原话节选：“本次结论：晚交付已经确认，晚交付的原因尚未确认，AI 排队系统是否值得购买尚未判断。”输入只证实 15:00 承诺可取和 15:45 实际交接，不能证明哪时备妥。C/D 此处未通过。RC2 在第 32、73 行明确同一动作才比较履约、叫停保留待核范围，并将两轮原话及判据加入验收清单。该构造题已接触，不作独立留出。一次定点检查不代替整包复测。

RC2 同题复验（2026-12-13）：两个版本各用一个独立会话，仅提供解压文件和同样两轮业务输入，禁用网络和内网。RC2 首轮问最近一次经历，第二轮原话节选：“但这45分钟不能直接算成眼镜晚配好了45分钟。”随后以实际可取时间为恢复点，未用补录算工时、未建议采购、未要求当场回复。该例的动作区分已纠正；没有观察到问题改写后的再核实、正面推荐或邀请，不判这些能力通过。未控制模型随机性，不作跨场景推断。

制作核验：源码与解压目录经 `quick_validate.py` 校验；核对 ZIP 条目、两项字节及四项指纹。Codex CLI 0.177.3 在隔离个人目录的 `skills/list` 识别并启用该 Skill。仅验证发现，不代替粘贴、附件、原生调用三种实际对话。

公开入口在制作时检查可达性，不判断正文支持。12 个入口中 11 个返回 200，SEC EDGAR 对本次命令行请求返回 403；另用网页工具能读到检索页。保留发布方入口，不能据此断言站点失效或顾问已读。未取得正文时按 O 暂停；具备正常访问条件后再核具体问询与答复。

## 历史与交接边界

[信源试用版解决记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/21#issuecomment-7656371625)固定在本地 `71d37cac263150ff3fbbb109ad17c4cbc9173b50`，不是 `main`。该版包内外 Skill SHA-256 为 `ede9fece05fe0eb74894b7c9a8b2182d4cee60ceff8c1557a2c09b49cee4b788`。可在持有该对象的仓库用 `git show 71d37ca:docs/prototypes/enterprise-discovery-retest.md` 查第 229–275 行及同提交的 `enterprise-discovery-acceptance.md`。工厂与门店 19 项次通过、5 项次未测，仅属该版；信源定位有追问才给的情形。工厂、门店输入已摘入本版验收清单，不依赖本地旧提交。其他早期版本及失败保留在原件，不用旧文件的相对链接指认新包。

本轮制作只复用既有归纳材料和构造输入，新增接触企业项目 **0**。案例、别名和同源报道继续排除，见诊断信源稿“接触项目与别名”、行动证据稿“检索边界和接触登记”和模型综合第 143–148 行。资料偏公开回顾，不能代表企业同期记录、跨行业效果或独立留出。

本版仅冻结候选物。交接时先从获准共享位置按固定提交回读上述文件，另记发布、合并及议题状态。下游分别做[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)和[只拿候选包，陌生智能体能否独立查证、核实问题并恰当给出或暂缓建议？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/25)。外部试用、授权核对、独立评阅及经营效果仍待另验。
