# D｜coding agent 的工程化：loop 怎么闭合，oracle 是什么，人站在哪里

检索日期 2026-12-10。表中所有 URL 均在当日直接读取。

证据分级：【已验证】仓库或官方文档能直接核对；【仅宣称】作者自述、演讲转译或二手文章，未见独立验证；【无方案】该工具没有提供对应机制。

方法：用 `gh` 读 GitHub 仓库原文，用 `curl` 读官方文档。Bing 中文结果多为二手转述，只作线索。Lauren Tan 的 Dune 没有公开仓库，相关描述只能按【仅宣称】处理。

本文把 oracle 定义为"能独立判定任务是否完成的检查"。Anthropic 的 eval 文章把这件事拆成 grader 和 outcome，并明确 outcome 是环境终态，不是 agent 自述：https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

## 表 1：实践、oracle、人的位置

| 实践/工具 | 核心机制 | oracle 是什么 | 人的介入点 | 来源 URL | 证据等级 |
|---|---|---|---|---|---|
| **pstack**（Lauren Tan，60 技能 / 24 原则 / 22 playbook） | `/poteto-mode` 把任务路由到 playbook；先复现、失败测试先行、零行为变化、按可验证单元提交；子代理写代码，主代理拥有 diff；提交前 deslop、review 前 no-comments | 真实产物，不是自述：真实命令输出、落库值、截图/录屏、前后 profile、失败→通过测试。`/create-verification-skill` 生成 `verify-<app>` 与 feature map；`/benchmark-checklist` 七问；必要时 TLA+ | 开工时给目标、done check、想要的证据、硬约束；可逆工作不阻塞，不可逆写操作（force-push、部署、删数据、给客户发消息）必须停 | https://github.com/cursor/plugins/blob/main/pstack/README.md<br>https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md<br>https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md | 机制【已验证】；"每月 2,000 PR"【仅宣称】 |
| **Dune**（Grok Bot 内部框架） | 为 agent 设计框架，让最短路径就是正确路径；Feature / Entrypoint / Transcript card / Client / Host 五个名词各占唯一目录与运行时职责；进程边界和 import 依赖图由 CI 机械阻断；禁注释、lint 封危险模式；设"园丁"角色 | 依赖图检查、编译和 lint 失败即不能合并；语义正确性仍靠测试与 review | 架构师/园丁决定 paved path 和 lint 规则；风格问题留给 review | https://x.com/poteto/status/2102050467505430555<br>https://blog.hyperindex.org/poteto-2000-prs-a-month-trust-agents/<br>https://juejin.cn/post/7687032811338891302 | 【仅宣称】。600+ 前置重构 PR 是自述，无公开 Dune 仓库可核 |
| **Matt Pocock skills** | 小、可组合、不接管流程；`grill-with-docs` 按决策树逐轮提问，答案落 GLOSSARY/ADR；`tdd` 在预先约定的 seam 上跑红-绿循环，垂直切片，重构留到 review 阶段；`diagnosing-bugs` 先造可红的紧 loop；`research` 只认一手来源；`writing-for-agents` 用上下文指针、两种负载和完成标准写文档 | 预同意 seam 上的行为测试；诊断要求一条已经跑过、能对这个 bug 变红、确定、秒级、agent 可无人运行的命令。原话："No red-capable command, no Phase 2." | 逐轮回答 grilling（每题带推荐答案）；确认测试 seam；看 3–5 条排序假设；人肉点击只作为最后手段写进 HITL 脚本 | https://github.com/mattpocock/skills<br>https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md<br>https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md | 【已验证】 |
| **Claude Code** | 读代码→改→跑命令→读输出→再改；CLAUDE.md、skills、subagents、hooks、权限与沙箱 | 任何能返回 pass/fail 的检查：测试、build 退出码、linter、fixture diff、截图。Stop hook 退出码 2 阻止结束，stderr 回灌给模型 | 权限规则、沙箱、审批；auto mode 默认放行普通命令；不可逆操作由 permission 规则拦 | https://www.anthropic.com/engineering/claude-code-best-practices | 【已验证】 |
| **OpenAI Codex** | 终端 agent；AGENTS.md 提供仓库级指令；sandbox + approvals 控制命令；skills | 仓库自己的测试/构建；仓库文档没有描述专用验证层 | 选择 approval policy 和 sandbox；命令执行前批准 | https://github.com/openai/codex/blob/main/docs/agents_md.md<br>https://github.com/openai/codex/blob/main/docs/sandbox.md | 机制【已验证】；专用 oracle【无方案】 |
| **Cursor**（agents window） | rules / skills / plugins；cloud agents 并行；Bugbot 自动 review；pstack 是官方插件之一 | CI、Bugbot 评论、人 review；没有行为级 oracle | 逐条判断 Bugbot 评论，审 PR，批准合并 | https://github.com/cursor/plugins<br>https://blog.hyperindex.org/poteto-2000-prs-a-month-trust-agents/ | 机制【已验证】；Bugbot 效果【仅宣称】 |
| **Aider** | 每次编辑后自动 lint；`/test` 或 `--auto-test` 跑测试；非零退出码把错误回灌给模型修；自动 commit | lint/test 命令的退出码和 stdout/stderr | 配置 lint/test 命令，决定是否 auto-test、auto-commit | https://aider.chat/docs/usage/lint-test.html | 【已验证】 |
| **OpenHands** | 自托管 agent 控制中心；agent 跑在本地 / Docker / VM / 云 sandbox；可驱动 Claude Code、Codex 等 ACP agent；Critic 做 LLM 评审 | 沙箱里的测试/CI；Critic 是评审信号，不是 ground truth | 选后端和沙箱、配 LLM、看运行结果和 Critic 意见 | https://github.com/OpenHands/OpenHands | 机制【已验证】；专用 oracle【无方案】 |
| **SWE-agent / mini-SWE-agent** | LM 用 bash 在容器里循环；ACI 把命令、反馈和上下文设计成模型可用的接口；history processor 压上下文 | 外部 benchmark 的隐藏测试；agent 自己不对正确性下结论 | 选任务、看 trajectory、跑 batch eval | https://swe-agent.com/latest/background/architecture/ | 【已验证】 |
| **SWE-bench**（eval harness） | 给 repo + issue，模型生成 patch，打到 base commit，在 Docker 里跑测试；FAIL_TO_PASS 必须转绿，PASS_TO_PASS 不能转红 | 隐藏测试就是 oracle；`resolved` 由测试结果决定，不由模型自述 | benchmark 设计者写测试；运行期无人介入 | https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/evaluation.md<br>https://github.com/SWE-bench/SWE-bench/blob/main/swebench/harness/grading.py | 【已验证】 |
| **GitHub Spec Kit** | constitution → specify → plan → tasks → implement → converge；产物是 spec/plan/tasks；扩展、预设、工作流可插质量门 | 任务里的测试和扩展 gate；工具本身不提供语义 oracle | 每条命令后 review 结果再继续，README 明确要求 | https://github.com/github/spec-kit | 【已验证】 |
| **BMAD Method** | 一个 Chief of Staff 路由；小改动直达 build，大改动走 clarify/plan/design/slice/build+verify；Agent Skills 格式 | Build and Verify 阶段；可选 Test Architect 做风险测试策略和 release gate | 决定 Fast Lane 还是 Full Depth；拍板产品和架构决策 | https://github.com/bmad-code-org/BMAD-METHOD | 机制【已验证】；效果【仅宣称】 |
| **GSD Core** | Discuss → Plan → Execute → Verify → Ship；重活放 fresh-context 子代理，主会话保持精简；每个阶段一个 loop | Verify 阶段走查已构建的东西，诊断并修复后才算完成；测试仍用仓库自己的 | Discuss 阶段给实现决策；Verify 阶段验收 | https://github.com/open-gsd/gsd-core | 【已验证】 |
| **TDD Guard** | Claude Code hook；没有失败测试就阻止写实现，阻止超实现，接 lint | 测试状态，先红后绿，由 hook 机械检查 | 安装和开关；定义规则 | https://github.com/nizos/tdd-guard | 【已验证】 |
| **AGENTS.md** | 给 agent 的 README；放 setup/test/style 指令；Codex、Cursor、Aider 等共同读取 | 无，纯上下文输入 | 人写、人维护 | https://agents.md/ | 【已验证】；oracle【无方案】 |

## 表 2：coding agent 的 loop 映射到数据治理 loop

| 数据治理阶段 | coding agent 的可迁移做法 | 对应到数据治理 | 可迁移 | 不可迁移 / 缺口 |
|---|---|---|---|---|
| **输入获取** | 读 repo、issue、trace；`/how` 查机制、`/why` 查历史；feature map 当物化记忆；并行只读 explorer | 读 catalog、lineage、schema、样本、术语表、工单；建数据资产地图 | 先查环境再问人；只认一手来源；并行只读 reader；feature map 可改成资产地图 | 代码可全量读且版本化；数据有权限、采样、成本和 PII，必须只读副本、脱敏、行数/成本上限。Matt 的 redact 规则只能借用一部分 |
| **语义裁决** | grilling 逐轮提问并给推荐答案；GLOSSARY/ADR；先让 agent 复述再写码；spec 固化决策 | 指标口径、业务规则、owner、跨部门争议 | 决策树提问；术语单一真源；ADR 三条件（难逆、意外、真取舍）；先复述再执行 | agent 不能最终裁决"营收/活跃用户"是什么意思；必须有具名业务 owner 签字。代码有代码作 ground truth，数据治理没有唯一真值 |
| **代码生成** | 最小改动；先定数据形状；类型系统；禁注释；worktree 隔离；操作幂等 | SQL/dbt 模型、质量规则、字段映射、管道配置 | 先定数据形状；一个结构承载规则；可逆、幂等；dry-run；迁移调用方再删旧 API | 仓库沙箱不等于数仓沙箱，默认有真实副作用。需要只读凭证、dry-run、行数上限、成本预算、变更窗口 |
| **验证** | tests/CI/type/lint；真实应用走查；feature map；失败先于修复；benchmark checklist；TLA+ | schema/freshness/volume 测试、对账、指标回归、backfill diff、业务验收 | prove it works 针对真实产物；小单元逐个检查；fail-to-pass；验证技能 + 资产地图；数字七问 | 语义正确没有隐藏测试；检查全绿也可能口径错。需要双 oracle：机器检查 + 业务 owner 验收 |
| **维护** | `maintain-verification-skill`；把重复纠正变成 lint/CI/类型；园丁角色；定期审计 | 术语、lineage、规则漂移；源系统 schema 变更；owner 变更 | 定期跑维护 loop，输出 clean/changed/blocked；漂移用一个 PR 修；重复错误固化到结构 | 源系统和组织职责在仓库外，代码修不了；需要跨团队治理流程 |

## 结论：loop 能闭合的前提条件

一句话：coding agent 的 loop 能闭合，不是因为模型更强，而是因为把"什么算对"降成了机器可判定的信号，并把人的判断前置到语义和不可逆关口。

1. **oracle 先行。** 必须有一条会对真实失败变红的检查。没有它，loop 是开环，增加 agent 只增加待审工作。SWE-bench 用隐藏测试，pstack 用真实产物，Aider 用 lint/test 退出码，TDD Guard 用测试状态。
2. **环境可复现且隔离。** 固定依赖、种子数据、沙箱、可重放的输入。数据场景要再往前一步：只读副本、dry-run、行数上限、成本预算。
3. **语义先裁决。** 术语、口径、owner 先写进 GLOSSARY/ADR/spec。agent 负责执行和取证，不负责最终定义。
4. **小步可验证。** 失败测试先于修复，基线先于改动，每个单元以检查收尾。pstack 的 sequence-verifiable-units 和 Matt 的垂直切片是同一件事。
5. **硬边界进结构。** CI、lint、类型、权限，不靠文档提醒。juejin 的转述把这叫："规范是软约束，架构是硬边界。"
6. **人只守两类关口。** 不可逆操作和语义裁决；可逆执行不阻塞。pstack 的 Never Block on the Human 与 Claude Code 的 permission 规则是同一分工。
7. **oracle 自身要维护。** verify skill、feature map、测试套件都会随系统漂移。不维护，loop 会假闭合：检查还在跑，但已经不对应真实行为。
