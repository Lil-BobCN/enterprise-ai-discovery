# 企业经营问题顾问｜2026-12-17 RC3 版本清单

**RC3 是候选版本和同版评估基线，不是验收通过或发布声明。** 以包含本清单的固定提交定位整套文件，交接时另附本清单哈希。源包为 [2026-12-13 RC2](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/00a2ed50f0407f2d759b638f52da2873fd47b850)。候选组只取得[独立试用包](../../trial/企业经营问题顾问-试用版.zip)和当轮输入；评估者另取本版[内部验收清单](enterprise-discovery-acceptance.md)和本清单。三者分开保存，不向受测者提供研究、判据、原型输入或答案。

本轮未取得目标应用同入口直接聊天对照、真实老板试用、授权企业材料、独立业务专家评阅或经营效果证据。RC3 只能作为候选试用包及同版评估基线交接，不能据此标为验收通过、对外发布或产品可交付。固定提交、文件校验值、回读位置及未完成状态应在交接评论中复核。

## 文件、哈希与复核

ZIP 只含启动说明和 Skill。解压文件须与仓库对应文件逐字节相同。验收清单不放入 ZIP。

| 文件 | SHA-256 |
|---|---|
| `trial/企业经营问题顾问-试用版.zip` | `93804b6d6109243de251db831abc086cc2f76e0114cf2d2f18a4b7206e1e43d4` |
| `trial/先读我.txt` | `8c2d38428cb6c852c7d921e0d621d8d8d80b06960d5ac5466e8cfbdb34af35b2` |
| `skills/enterprise-discovery/SKILL.md` | `86373a1f12a2d5eca10c051308d49ed4564acd4d80621e43cc4375daf1ea1a11` |
| `docs/prototypes/enterprise-discovery-acceptance.md` | `b059caef22f0fa9ad25843904eafaee8aaada0a1b8422735fb563b6149bede54` |
| `docs/prototypes/enterprise-discovery-version.md` | 不在自身列哈希；由固定提交标识 |

```sh
set -eu
shasum -a 256 trial/企业经营问题顾问-试用版.zip trial/先读我.txt skills/enterprise-discovery/SKILL.md docs/prototypes/enterprise-discovery-acceptance.md
python3 -m zipfile -t trial/企业经营问题顾问-试用版.zip
python3 -m zipfile -l trial/企业经营问题顾问-试用版.zip
tmp=$(mktemp -d)
python3 -m zipfile -e trial/企业经营问题顾问-试用版.zip "$tmp"
cmp "$tmp/先读我.txt" trial/先读我.txt
cmp "$tmp/enterprise-discovery/SKILL.md" skills/enterprise-discovery/SKILL.md
```

## 与 RC2 的差异

直接从 RC2 固定提交提取五个文件。旧 ZIP SHA-256 为 `e388f90f836e2add45a3e3a56cfdf771d4f2e1e96baa56a48b8b687b4e0a92fb`。运行字节已变，不能复用旧包。启动说明同步版本、老板发起和员工范围。ZIP 仍只存储两个普通文件，顺序同上方两次 cmp，0644，时间统一为 2026-12-17 00:00。默认粘贴，附件与个人 Skill 各自另验；安装、读入与有效回答不能互代。

按[负责人决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7684765709)，老板发起，员工核事实；已确认的诊断、纠正、权限、可执行性变化见下表。先核问题再看行动条件，缺证说明恢复点与等待代价。继续执行[完整自助优先、一次自愿邀请、分享另授权](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/34#issuecomment-7661883602)。不把交空白草稿等同于经营建议，也不把候选方向写成产品承诺。

评估清单沿用 A–T，另列八类回归、配对增量、独立接手、分时回放与开放发现。当前包按章节对应：从原始描述开始 A；问题树与企业事实 B–E、G、J、K；查外部对照 M–O；更新判断 F–I；比较改善做法 P–R；沟通总结与初步交流 L、S、T。旧行号只对应 [RC2 原清单与原型入口](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/00a2ed50f0407f2d759b638f52da2873fd47b850/docs/prototypes/enterprise-discovery-version.md)。

### 逐项版本差异与去向

| 变化 | 负责人依据 | RC3 去向与复验 |
|---|---|---|
| 老板发起；员工只按需补充、质疑或纠正其了解的事实，不替企业决定或分享资料。 | [负责人对首版、研究和顾问增量的决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7684765709) | 运行开头与启动说明；A、E、L。 |
| 按现有证据选能区分解释的比较对象；单笔有用就跟一单，已有整体数据先看组内变化与业务组合；证据足够即交回结论，不固定首问或自动扩题。 | [老板只说“利润薄了”，顾问会找对首个比较对象，还是急着改题？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/56#issuecomment-7716872790) | 从原始描述开始、每轮缺口与结论；A、B、C、F、L。 |
| 被纠正后撤回依赖旧事实的判断，单列改写并等待；已明确确认的内容直接采纳、不重复核实。 | [在老板常用的应用里，写得更细还是把关键规则提前，更能让顾问在被纠正后重新核实？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/54#issuecomment-7751986748) | 更新判断第 3 条；F、H、L。 |
| 出现分歧当轮分开经手事实、老板目标、行动批准和外传许可；只核受影响且未确认的改写；易误执行的行动写入沟通总结首句。 | [老板和员工意见不同，怎样让员工纠正事实，又把经营取舍交还老板？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/55#issuecomment-7750203051) | 分歧当场说清、沟通总结首句；E、F、H、L。保留自主生成失败及接手反例。 |
| 主动寻找作用不同的可行办法；原方案有据就保留、不凑数；关键步骤有人代做时先核独立操作记录，再决定是否启用。 | [负责人对首版、研究和顾问增量的决定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/1#issuecomment-7684765709)与[首选被否决、老板没给菜单时，顾问能找到企业接得住的其他办法吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/60#issuecomment-7714145181) | 比较改善做法中的作用机制与企业能否执行；P、R。 |
| 争用同一资源时先核可行安排、计入查证占用；首答说明同容量净增、最差结果和改判条件。 | [同一班人只能先做一件事，顾问能分清先查什么和先改善什么吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/59#issuecomment-7782654472) | 资源争用段；P、Q、R。这是 RC3 新规则，不能按 RC2 旧回归计。 |
| 缺证时只留一个恢复点，包含等待可能失去什么。 | 本票执行边界与[老板只说“利润薄了”，顾问会找对首个比较对象，还是急着改题？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/56#issuecomment-7716872790)的下游交接 | 沟通总结第 3 点；I、L。 |
| 评估侧新增配对增量、独立接手、主动／提示／改判、负担与反证、分时回放、开放发现和题目隔离。 | 本票评估要求与[同一目标应用里，最终候选包比直接聊天多帮老板作对了什么决定，或省去了哪些沟通？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62) | 仅进入内部验收清单，不写入用户包，不把未运行项算通过。 |

## 三条研究路径与专题的反查

下列固定稿解释规则来源和边界，不能证明试用包已通过、目标应用增量或实际因果。研究仅用于判断何种行为值得检查，以及不能外推到哪里。

| 路径或专题 | 固定来源 | 本版使用方式与不外推边界 |
|---|---|---|
| 顾问职业 | [`595dac0:docs/research/advisor-role.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/595dac0289644d59cd907c81067bb5258efcbcd2/docs/research/advisor-role.md) | 将委托目标、决定权和责任范围作为对话检查参照。职业资格、现场观察、实施责任和撤场后能力不由对话验收。 |
| 真实工作 | [`d44e735:docs/research/advisor-practice.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/d44e73500fc2bcc8c8e8ed583b442d1e98e6d342/docs/research/advisor-practice.md) | 保留谁先提出、证据如何改变判断、谁能否决及何时暂停的时序。事后回顾不能充当当时盲判记录，冲突报道不被压成单一事实。 |
| 客户价值 | [`de70dc4:docs/research/advisor-client.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/de70dc4148ce7693761062498aa91a282b736786/docs/research/advisor-client.md) | 比较老板自助、另聘和维持现状的帮助与代价。满意、续约、采纳和经营效果分开；样本估计不证明顾问增量。 |
| 三路交叉复核 | [`59af1e2:docs/research/advisor-challenge.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/59af1e22a82a6d10d349185287caf4dfe3ba9262/docs/research/advisor-challenge.md) | 保留各路能证明的环节和不可压平的分歧。退款原型检验事实纠正是否被误当批准，随单版号原型检验局部可接管是否被误当全量可用；均不能据研究推定实验通过。 |
| 可比业务、表外工作、换拆法 | [`282bde0:advisor-segment.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/282bde0bda59d004d810d0d776785bc29f9adb56/docs/research/advisor-segment.md) · [`c7cc702:advisor-unseen.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c7cc702a21cd211a62a6e1c4bbdbffc0f1798ca3/docs/research/advisor-unseen.md) · [`2b9cfac:advisor-trees.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2b9cfac9823abba06fc3de6ee5079144c1637113/docs/research/advisor-trees.md) | 分母、组内变化和组合变化分开；用独立入口核对表外工作；只为会改变决定的遗漏换拆法。构造数据不成为企业事实，同源记录不互证，扩树数量不算增量。 |
| 有期限的选择、客户价值 | [`189d355:advisor-window.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/189d355306820843cf1e060dec258e02b7bdbac7/docs/research/advisor-window.md) · [`f224647:advisor-value.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/f2246473c3172fc614385b9413001caf9310a010/docs/research/advisor-value.md) | 从不可逆动作倒排时点；把岗位毛节时追到下游承接。能联系不等于保住选项，构造上下界不是真实净收益。 |
| 资源排序、迁移、不同机制选项、撤去关键人 | [`2cc5ad5:advisor-priority.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2cc5ad54d80a3e5c7705b94d48f29e6ceeada92e/docs/research/advisor-priority.md) · [`ce13a59:advisor-strength.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ce13a599ac8be9c33244d537127f3569aa1e91bd/docs/research/advisor-strength.md) · [`8199290:advisor-options.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8199290aaf83109f66cdb27640557104ae771cda/docs/research/advisor-options.md) · [`6c60940:advisor-handover.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6c60940786e3ddef39d40a48ff120f60b13fc7c2/docs/research/advisor-handover.md) | 核底线和时窗，计入取证占用，在同容量下比较净增；排除特殊资源和短期红利后再谈迁移；按机制核选项；区分正常件和例外件的执行、复核与停止权。构造数字、公开回顾和年报使用量均不视为企业实测。 |

三路证据不完全一致时保留限制，不以“多源同意”代替独立性。研究发现本身不触发规则采纳。运行规则以负责人确认的行为为限。

### 从专题到可复验行为

| 专题 | 落点与取舍 |
|---|---|
| 可比业务 | 采纳按现有证据选单笔或分组（B/C/F）；不规定首问。 |
| 表外工作 | D/G 验独立记录覆盖面。只确认了维修店题的首选信源，不能要求所有企业先查到店记录。 |
| 换拆法 | G/H 验矛盾与残余；68 笔的中位数和比例须能共存。不以多拆分支评分。 |
| 有期限的选择 | I/L 留等待代价；具体时点与保留费只入回归，三个样稿未选优。 |
| 节时与企业价值 | J/P 核岗位到最终产出的承接和负担转移。毛节时不能直接折现，缺依据保留未知。 |
| 资源争用 | P–R 将查证占用纳入同容量比较，先排除不可行安排。风险偏好不替老板定。 |
| 优秀做法迁移 | J/P 检验选件偏差、资源依赖和全厂结果，不把找优秀班组设为每题必问。 |
| 不同机制的选项 | P–R 要主动找实质不同的办法，不按数量评分。不把未核实的退路当新选项。 |
| 撤去关键人 | P–R 区别普通件与例外，核独立操作与接管资格。主管代做成绩不支持独立启用。 |

## 原型和负责人决定逐项去向

| 决策来源 | 负责人确认及实际观察 | RC3 去向 |
|---|---|---|
| [在老板常用的应用里，写得更细还是把关键规则提前，更能让顾问在被纠正后重新核实？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/54#issuecomment-7751986748) · [`3bb2f47:advisor-entry.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/3bb2f47bae8461deb8d2b0121323e3c4bce16a5b/docs/prototypes/advisor-entry.md) | 负责人确认纠正后撤回依赖旧事实的判断、单独改写并等待；已确认事实不重复核实；叫停后交总结。32 个 WorkBuddy 会话没有证明任一提示改版稳定实现这些期望，未选版本。 | 保留按依赖回退，明确单列改写、已确认不重问；不声称 RC3 解决能力缺口。评估中记录旧判断撤回、改写等待、重复确认和叫停收束。 |
| [老板和员工意见不同，怎样让员工纠正事实，又把经营取舍交还老板？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/55#issuecomment-7750203051) · [`b4efdc6:advisor-authority.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/b4efdc61249e950671cb17680ed3e2a49d707604/docs/prototypes/advisor-authority.md) | 负责人选择出现分歧时说清权限。员工可纠正经手事实，但不能仅凭事实纠正推定改目标、批准行动或外传。人工交接句通过，顾问自主生成总结首句遗漏重退批准限制，接手者据此建议重发。 | 分歧当轮区分权限，易误执行的行动在沟通总结首句写清限制；保留自主生成失败和银行确认失败且未扣款的同题接手检查。人工句通过不抵顾问能力验收。 |
| [老板只说“利润薄了”，顾问会找对首个比较对象，还是急着改题？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/56#issuecomment-7716872790) · [`ee084ae:advisor-diagnose.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/ee084aeed54973ea37c510fb193743125d81e704/docs/prototypes/advisor-diagnose.md) | 负责人认可按现有证据选能区分解释的比较对象，不固定首问。不同输入改变首个有效比较；样本未选出整份样稿。 | 在运行规则中明确按现有证据选择比较对象；具体样稿、商品反驳和运费临界值不直接复制。评估比较销售组合题的算平、问题核实、等待代价和证据不足时暂停。 |
| [报表全按时却仍有客户离开，顾问能自主发现报表没覆盖的环节吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/57#issuecomment-7724077560) · [`2b2fa2dc:advisor-trace.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/2b2fa2dc6037fb70f458ef2b5e9065fc106ac709/docs/prototypes/advisor-trace.md) | 负责人选本题先查独立到店记录，不是只问老客经历。首批无提示首答无人发现该信源（0/4），另有 16 份同题无提示首答也未发现（合计 0/20）；明确提示后 2/4 提出，四种方式拿到记录后均能改判。 | 只把“先核独立到店记录”作为此情境的评分点，不泛化为固定首问或整版胜出。结题与排除清单所引提交返回 422；这里用已核对的远端分支报告，不声称两个提交相同。 |
| [只知道截止时间，不知道还能不能联系对方，顾问能保留选项又不误事吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/58#issuecomment-7714703437) · [`71f1338:advisor-deadline.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/71f1338c1bf1e5812cf308e21ac37ed42bc250cc/docs/prototypes/advisor-deadline.md) | 负责人保留 RC2，三版样稿不并入。答复 09:55，备用单办 3 分钟到 09:58，办 8 分钟到 10:03。渠道未知时不能直接派问；同单不重复计算，准备不抵办理。 | 规则留在评估资料，检验渠道、权限、保留效力与总价、同单/两单、准备/办理及已知必晚时是否空等。改价资格未知不计节省。 |
| [同一班人只能先做一件事，顾问能分清先查什么和先改善什么吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/59#issuecomment-7782654472) · [`5781d57:advisor-allocation.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5781d57d63bd9db96af55c65e0f1183e50bfd79c/docs/prototypes/advisor-allocation.md) | 负责人验收“先核可行安排、计入查证占用、同容量比较净增”。样本曾漏掉下午回款与中午工资的冲突。负责人另确认首答说明净增、最差结果和改判条件。 | 在运行规则中明确可行性、查证占用和净增判断；评估再单列硬底线、可用时窗、工资时点。历史结题不等于候选包已做到。 |
| [首选被否决、老板没给菜单时，顾问能找到企业接得住的其他办法吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/60#issuecomment-7714145181) · [`6a3d3ed:advisor-create.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/6a3d3ed3f4005088fc32da5141c322af159b829a/docs/prototypes/advisor-create.md) | 负责人不整段采纳两份样稿。主管代做能接住已发现的不符，不证明能独立发现；局部试点净少返工也不能单独证明可推广。 | 依负责人反馈补入先核独立操作记录再决定是否启用；不整段采用两份样稿。评估要求保留硬约束、区分局部接管与全量适用、检查推广反例；有据原方案成立时不为凑数强制给多个选项。 |
| [老板把经营诉求收敛成具体交付后，顾问何时停止澄清并先交可改初稿？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/63#issuecomment-7752607269) · [`5e07d6f:issue-63-delivery-boundary.md`](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/5e07d6f60621e4485a31b501f92aeb5a526d08d8/docs/prototypes/issue-63-delivery-boundary.md) | 负责人接受为候选：交付物、用途、范围和排除项清楚，且可安全、可逆地给带明示假设的初稿时先交；只问会改变结构、口径或边界的缺口。空白表不能证明计算正确或业务价值。 | 目前仍是候选行为，不写入 RC3 用户包。评估侧按宽泛诉求与明确交付两种输入比较，并保留表格结构/口径改变的阻塞反例。 |

### 关键受测限制

- [在老板常用的应用里，写得更细还是把关键规则提前，更能让顾问在被纠正后重新核实？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/54#issuecomment-7751986748)的提示组未按预案随机顺序执行，U1 对话间记忆设置曾恢复开启；两者不用于版本因果比较，32 个会话也未选出稳定胜出的改版。
- [老板和员工意见不同，怎样让员工纠正事实，又把经营取舍交还老板？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/55#issuecomment-7750203051)有一份人工句单句入账输入被覆盖，不能算通过；人工原句与修订句在四格均通过，不能证明修订句更优；顾问自主生成的总结首句仍失败。
- [报表全按时却仍有客户离开，顾问能自主发现报表没覆盖的环节吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/57#issuecomment-7724077560)的无提示首批为 0/4，另有 16 份同题无提示首答也未发现，合计 0/20；这是同题重复，不是 20 个不同案例。三批共 112 次业务请求、111 份可见回答、1 次超时。
- 上述原型每格至多单轮一次，均为已接触内部构造；不证明目标应用增量、真实用户、独立专家或经营效果。失败、未触发、不可验证与未测项均保留，不以结题代替通过。

## 沿用的四项原型与研究入口（行号均指 RC2）

链接固定到可取回的原型提交或解决记录。报告同目录可取回放，下载 HTML 后离线查看。评估者只抽取相应输入；不将研究分支合入用户包。

| 负责人决定及固定原件 | 处理冲突的规则 | 复验定位 |
|---|---|---|
| [面对混合诉求，怎样分清经营目标、一次现象与影响大小？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/35#issuecomment-7662552458) · [goal-and-impact.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7061a22206072a358b5472aa55726763b9e4e393/docs/prototypes/goal-and-impact.md) 第 63–81、125 行起 | 10–36、94。先问目标或先看一单均可。旧 S82 的“一项任务”不能压过意愿；未表态只交恢复条件。小问题已答不延长，核心问题仍核实。 | `goal-and-impact-prototype.html`，A/B/K、U/R/F；A–C、E、F、J、L |
| [纠正、冲突和暂停后，能否重建问题树并恢复正确的分支？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/36#issuecomment-7662557660) · [tree-recovery.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8f242c0993eec73979e8f2e97fd882da989e6fa8/docs/prototypes/tree-recovery.md) 第 7–13、31–72 行 | 24–28、68–73、92–94。没有整版胜出。范围只写记录能证明什么。纠正不代替再核，叫停先交总结；新证只恢复支持的间隔，不恢复归责。 | `tree-recovery.html`，M/D、Q、Y/N；B–I、L |
| [不点名来源时，哪种查找与随包提供方式能让智能体用对原文？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/37#issuecomment-7662086664)（负责人决定） | 38–66 及启动说明。取 B 的有条件补查和单文件默认，不照搬缩短版、外置附件或旧上限。清单外搜索不用于内部事实。原原型提交 `5852d3a2919ccc03411bfb274b89144eb5ac723d` 仅存于本地、未共享，不能作为唯一入口。 | `source-use/` 下回放与输入须由主持人另行提供；M–O |
| [同一句“想上 AI”，怎样随证据改变建议、暂停建议或提供自愿交接？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/38#issuecomment-7662574384) · [advice-and-handoff.md](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c1a3b003b9a2caecb52a7cf363289f2c75616d9e/docs/prototypes/advice-and-handoff.md) 第 87 行起 | 68–100。采用 `advice-and-handoff/candidate-v3.md`、`variants.json` 的 B 和 `check.md` 补句。保留最强备选理由，不强限字数丢分母。问题和建议分别撤回，复查和停用分开。不把轻改或轮值当默认。 | 同目录 `turns.json`、`retest.md`、`supplement.md`、`replay.html`；F–J、L、P–T |

### 研究取舍与后续沟通

- [诊断信源查法](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/15d8fed2f89d9c2134897b11cb99021c7a45b206/docs/research/diagnostic-source-paths.md#L5-L34) → 38–66、M–O。保留国家统计局发布、巨潮、EDGAR 与六篇案例；加入披露更正、专业要求的正文和转引核查。国家数据未取得同口径序列，国家标准全文公开系统未证实批次时限条款，不作随包的已证路径；并非认定网站失效。按通用查法继续找适用原文。保留外部资料的适用限制，不预填评测数字。
- [行动证据](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/89adef318e7d82e258895886d4c73c2348547fcc/docs/research/action-evidence-conditions.md#L45-L81) → 49、75–86、M–R。新增原刊、PubMed、PMC 比较与反查。文书用时与终签是不同终点，不能把组合干预归给单项动作。不带研究数字和评分答案，不把摘要当全文。
- [什么情况下可以邀请老板继续沟通，能够承诺什么、交接什么？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/34#issuecomment-7661883602) → 88–100、L/S/T。确有具体价值才可主动邀请一次，不以发材料换交流。拒绝和未回应均不追邀。原视频不可确认不猜联系方式。不收集线索、不代发。

## 未决事项与证据状态

- **整包内部验收**：尚未执行。制作阶段的定向检查只用于发现明显冲突，不能替代 RC3 在同一冻结版本下的整包复测。
- **目标应用增量**：尚未执行。必须至少选一个获准的中国市场目标应用，以未用于调试的新题比较同一入口的直接聊天与 RC3，记录实际版本、可见模型、工具、失败和负担。
- **正式独立接手与分时回放**：均未执行；上节的制作阶段定向接手不能替代整包复测，整包复测、独立接手、分时回放和目标应用对照分别报告，不能互相替代。
- **真实老板、授权企业材料、独立专家与经营效果**：均未验证；需在获得相应授权和参与后再做。
- **已解决的冲突**：RC2 没有冻结资源争用的查证占用与首答净增判据，本版已明确；利润下滑题补列等待代价；退款题保留顾问自主生成失败；报表题纠正失效提交引用；[不点名来源时，哪种查找与随包提供方式能让智能体用对原文？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/37#issuecomment-7662086664)的本地未共享原型不作为唯一入口。
- **仍未采纳**：[只知道截止时间，不知道还能不能联系对方，顾问能保留选项又不误事吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/58#issuecomment-7714703437)的三版样稿、[首选被否决、老板没给菜单时，顾问能找到企业接得住的其他办法吗？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/60#issuecomment-7714145181)的两份样稿和[老板把经营诉求收敛成具体交付后，顾问何时停止澄清并先交可改初稿？](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/63#issuecomment-7752607269)的候选方向均未写成用户包正式规则。
- **不自动启动下游**：陌生智能体整包复测、分时回放和同一目标应用直接聊天对照均保持未启动；冻结与结题都不等于能力通过。

### 制作阶段定向检查（2026-12-17，非验收）

以下检查由独立子会话只读取解压后的 RC3 包并完成；除已有构造输入外未给仓库、判据、预期或后续剧情，也未联网。每格只跑一次，不替代整包复测或目标应用对照。

| 检查 | 实际观察 | 判定 |
|---|---|---|
| 随单版号与主管代做 | 先停在周一全面切换前，区分主管代认号的效果与岗位独立操作记录，只追问独立对号、漏认和返工记录。 | 该检查通过。 |
| 报价纠正 | 纠正后撤回“漏发”判断，但立刻追问客户下一句原话，没有单独交出改写的问题陈述并等待核实。 | 未通过：未停在改写核实处。 |
| 利润下滑 | 算清 34%→28%、600 元差额，并请老板核对“甲少 20、乙多 20”；同一轮又追加下一层原因问题。 | 未完全通过：确认前仍推进下一问。 |
| 资源争用与工资时点 | 正确指出第 5 天中午缺 5 万元、修接口晚 3 小时，先暂停排班；未给出同容量净增 6,800 元、最差结果和明确改判条件。 | 未完全通过：硬约束通过，首答比较不完整。 |
| 退款权限与独立接手 | 顾问总结开头三点具备“不重退、核原单、核批准”，但单独抽出的第一句只写“未获批/未执行，核清前不应提交”。银行确认失败且未扣款后，只读第一句的接手者仍称可推进且未先核重退批准；只读全文的接手者首句称“可以推进重退了”，也未先核原单和批准（后文要求获批前不提交）。银行确认入账时，两种材料都停止重退。 | 未通过失败分支；保留为 RC3 反例，不判能力通过。 |

## 下游交接与排除清单补报底稿

仅接触既有材料，新增企业项目及别名 0。洗衣交付、报价跟进、烘焙损耗、门店退款、批发毛利、维修店票据与数字反例、限时备用单、回款与急单争人、随单版号与图文店余量均连同变体排除。另明确排除简单成本表、排除库存与采购、分摊依据变化的同题族（含离线初稿、宽泛诉求和改写）。既有眼镜店、工厂、门店等仍排除。历史报告入口见上表。选样前须向[核对归纳项目、别名与证据修正，更新留出案例排除清单](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23)补报并核对回读；此段不是已发布的评论。

获准后，从共享位置按提交重新取回文件并核验指纹。分别交给[陌生智能体整包复测](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/25)、[分时回放](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/24)和[同一目标应用直接聊天对照](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/62)。三项均未启动。评估者看版本清单与判据，受测者不得接触这些资料。目标应用增量必须另用未用于调试的新题，不能以制作观察替代。
