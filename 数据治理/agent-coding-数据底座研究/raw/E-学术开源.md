# E · 学术与开源：LLM/agent 做数据清洗、schema matching、entity resolution、data integration

检索日期 2026-12-10。数据源：arXiv API 与 arxiv.org 全文 HTML、GitHub API/`gh search`、Semantic Scholar（失败）、cn.bing.com（失败）。
标注定义：**【已验证】**数字可在论文表格或 GitHub API 元数据中直接核对；**【仅宣称】**只有摘要/README 声称，未给出可核对数据；**【无方案】**只有方向或演示，无实现与评测。
检索缺口（影响结论范围）：Semantic Scholar 全程返回 429；arXiv API 后段限流，4 篇 2026 年论文只拿到题录；cn.bing.com 对中文查询返回无关的“大”字词典页（反爬降级），百度要求验证码，**本轮没有取得可用的中文一手材料**。

## 表 1：论文与研究方法

| 论文/项目 | 方法 | 任务 | Benchmark | 报告效果 | 局限 | 来源 | 年份 |
|---|---|---|---|---|---|---|---|
| Cocoon | LLM 生成语义规则 + 统计错误检测，把清洗拆成多步工作流 | 单表错误检测与修复 | Hospital / Flights / Beers / Rayyan / Movies | Hospital F1 0.90（HoloClean 0.63、Raha 0.72）；Beers 0.97；Movies 0.87；**Flights 仅 0.57、召回 0.42，输给 Raha 0.70**【已验证】 | 单表、错误类型预定义；不同数据集波动大 | https://arxiv.org/abs/2410.15547 | 2024 |
| 同上的对照结果 | 直接用 LLM 做清洗的 CleanAgent / RetClean | 同上 | 同上 | 5 个数据集里多数为 **F1 0.00**，论文原话“现有 LLM 清洗工具在多数标准 benchmark 上准确率和召回接近零”【已验证】 | 说明“把表丢给 LLM”本身不可用 | 同上 | 2024 |
| AutoDCWorkflow | LLM 生成 OpenRefine 操作序列（6 类操作），按分析目的产出最小干净表 | 表格清洗工作流生成 | 自建：96 张表、142 个分析目的、6 个主题 | 最佳 Gemma2-27B：Answer F1 **0.6256**（原始表基线 0.2201）、列相似度 0.7567、工作流 F1 0.6456；Llama3.1-8B Answer F1 0.5181【已验证】 | 最好模型仍有约 37% 答案错误；操作集固定为 OpenRefine 六类 | https://arxiv.org/abs/2412.06724 | 2024（EMNLP Findings 2025） |
| Schema Matching with LLMs: an Experimental Study | 只用列名/描述，比较不同上下文粒度的 prompt 与字符串相似度基线 | 关系 schema 匹配 | 自建健康领域 7 组 schema 对（AdCO/AdVD/AdVO/DiCO/LaMe/PaPe/PrDE） | F1 随数据集在 0–0.8 波动，多组与基线相当或更低（PaPe：GPT-4 0.571 vs 基线 0.600；AdCO：0.400 vs 0.286）；LLM 主要提升召回，需人工核验【已验证】 | 上下文太少或太多都掉点；不能替代人工确认 | https://arxiv.org/abs/2407.11852 | 2024（VLDB TaDA workshop） |
| ReMatch | 检索增强：为每个源列检索候选目标列再让 LLM 判定，无需训练、不读源库数据 | schema matching | 两个大型真实 schema（MIMIC、Synthea 衍生） | Acc@1 **0.539**、Acc@5 0.783（真实 schema，Table 5）【已验证】 | 指标是 Acc@K 不是 F1；一半以上源列 Top-1 找不到正确目标 | https://arxiv.org/abs/2403.01567 | 2024 |
| LLMATCH | 三阶段：schema 准备、表候选选择、列级对齐；Rollup/Drilldown 处理多表复杂映射 | 企业多表 schema matching | SchemaNet（银行、IMDB、医疗等公开 schema 派生）+ 传统 benchmark | 最复杂样例 mimic_iii-omop F1 **0.40**，ReMatch 0.20、Coma 0.04、SF 0.09；Rollup/Drilldown 最高带来 40% 提升【已验证】 | “企业”benchmark 仍由公开 schema 拼装；复杂任务 F1 0.4，不能无人值守 | https://arxiv.org/abs/2507.10897 | 2025（APWeb） |
| Magneto | 小模型检索候选 + LLM 重排；用 LLM 合成训练数据微调小模型 | schema matching（含列值） | GDC（真实科学数据）、Valentine | 检索阶段 MRR 0.75–0.93、Recall@GT 0.41–0.78（Table 11）；正文称端到端优于全部基线、Valentine 上多数持平或更好【仅宣称：图 6/7 无单一数值】 | 作者自己指出 Valentine 精心 curated、分数虚高，GDC 才接近真实难度 | https://arxiv.org/abs/2412.08194 ；代码 https://github.com/VIDA-NYU/magneto-matcher | 2024（VLDB'25 artifact） |
| Cost-Efficient Prompt Engineering for Unsupervised ER | 用 GPT-3.5 直接对记录对做匹配判定，比较 4 种低成本 prompt | entity resolution | WDC Products、Amazon-Google | F1 0.91（WDC）/ 0.87（Amazon-Google），单数据集 API 成本 $0.59–$3.75【已验证】 | 仍需外部 blocking 生成候选对；只在商品匹配数据上验证 | https://arxiv.org/abs/2310.06174 | 2023 |
| BoostER | 选出最有信息量的匹配问题问 LLM，用回答修正 ER 结果分布 | entity resolution | 演示系统，无公开评测 | 摘要称“易部署、低成本”【无方案：无量化结果】 | demo，无 benchmark、无规模数据 | https://arxiv.org/abs/2403.06434 | 2024（WWW demo） |
| LLM Agent-Based Complex Semantic Table Annotation | ReAct 智能体 + 5 个外部工具（含 KG 查询），动态选 CTA/CEA 策略 | 列类型标注、单元格实体标注 | SemTab 的 Tough Tables、BiodivTab | Tough Tables CTA F1 **0.596**、CEA 0.843；BiodivTab CTA 0.89、CEA 0.90；去掉 KG 查询后 Tough Tables CTA 掉到 **0.275**；单元格调用 177,355→60,341【已验证】 | 效果强依赖外部知识图谱；Tough Tables 上 CTA 仍不及格 | https://arxiv.org/abs/2508.12868 | 2025 |
| RACOON | 用知识图谱做检索增强的列类型标注 | column type annotation | 未在摘要说明 | 相对 vanilla LLM 提升最多 0.21 micro-F1【仅宣称】 | 依赖 KG 覆盖 | https://arxiv.org/abs/2409.14556 | 2024 |
| A Survey of LLM × DATA | 综述：DATA4LLM 与 LLM4DATA 双向关系 | 数据管理全景 | 无实验 | 把自动清洗、集成、发现归入 LLM4DATA【无方案】 | 只给分类，不给可复现结论 | https://arxiv.org/abs/2505.18458 | 2025 |
| Towards Trustworthy and Cost-Efficient Data Integration | 立场文章：RAG → GraphRAG → Agentic RAG 的路线设想 | 企业数据集成 | 无 | 提出“证据支撑、可验证推理”的 agent 集成愿景【无方案】 | 无系统、无评测，不能当作可行性证据 | https://arxiv.org/abs/2607.22319 | 2026 |

## 表 2：开源项目（stars 与更新时间为 2026-12-10 GitHub API 实测）

| 项目 | 功能 | Stars | 最近更新 | 是否可生产 | 来源 |
|---|---|---|---|---|---|
| splink | 概率记录链接，支持 DuckDB/Spark/Athena 等后端 | 2,630 | 2026-12-09 | 可生产；README 自述政府、学术、企业广泛使用【仅宣称】 | https://github.com/moj-analytical-services/splink |
| zingg | Spark 上的 AI 实体解析/主数据去重 | 1,284 | 2026-12-09 | 可评估上线，需 Spark 与调参 | https://github.com/zinggAI/zingg |
| dedupe | Python 模糊匹配与去重（主动学习） | 4,535 | 2025-07-29 | 库成熟但约 16 个月无提交，新项目慎用 | https://github.com/dedupeio/dedupe |
| Senzing | 商业实体解析引擎，GitHub 仅示例与 SDK 仓库 | 组织 55 个公开仓库 | 未逐仓核验 | 商业产品，非开源 | https://github.com/Senzing |
| OpenRefine | 交互式脏数据整理，可导出可复现操作 | 12,171 | 2026-12-07 | 生产可用，但以人工操作为主 | https://github.com/OpenRefine/OpenRefine |
| Great Expectations | 数据质量断言与校验 | 11,975 | 2026-12-09 | 可生产（测试层） | https://github.com/fivetran/great_expectations |
| SQLMesh | 带测试与血缘的 SQL 转换框架 | 3,371 | 2026-12-09 | 可生产（转换层） | https://github.com/SQLMesh/sqlmesh |
| data-juicer | 面向基础模型语料的大规模清洗/过滤/去重 | 7,312 | 2026-12-09 | 可生产（语料级，不是业务表级） | https://github.com/datajuicer/data-juicer |
| cleanlab | 数据-centric 的质量/标签问题检测 | 11,777 | 2026-01-13 | 库可用，偏 ML 数据集 | https://github.com/cleanlab/cleanlab |
| DataProfiler | schema/统计/实体剖析 | 1,602 | 2026-11-17 | 库可用（剖析层） | https://github.com/capitalone/DataProfiler |
| data-diff | 跨库表 diff | 2,981 | 2024-05-17，已 archived | 不可依赖（已归档） | https://github.com/datafold/data-diff |
| Valentine | schema matching 数据集与评测工具 | 130 | 2026-12-06 | benchmark，不是匹配器 | https://github.com/delftdata/valentine |
| magneto-matcher | Magneto 论文代码 | 22 | 2026-12-03 | 研究工件，非产品 | https://github.com/VIDA-NYU/magneto-matcher |

## 结论

1. **覆盖 loop 的五段不均衡**：语义裁决（schema matching/CTA/ER）论文最多，但只做到“生成候选 + 人工确认”；代码生成有 AutoDCWorkflow、Cocoon 这类受限工作流；输入获取、验收 oracle、上线维护三段基本没有学术方案——所有论文都假设表已经在库里、错误类型已知、ground truth 已标注。
2. **真实难度下的数字不支持无人值守**：复杂多表匹配 F1 0.40（LLMATCH）、真实 schema Top-1 0.539（ReMatch）、最佳清洗工作流答案 F1 0.63（AutoDCWorkflow）、Tough Tables 列标注 F1 0.596（STA agent）。这些是“人在环上”的水平，不是 L3。
3. **naive LLM 清洗已被证伪**：Cocoon 论文实测 CleanAgent/RetClean 在多数标准数据集 F1 为 0.00；有效方案都靠“分解任务 + 外部规则/知识图谱 + 统计检测”，与 agent loop 里“人定 oracle、agent 执行”的结构一致。
4. **benchmark 与生产之间隔着两层**：一层是数据，所谓企业 benchmark（SchemaNet、GDC）由公开 schema 或科学数据拼装；另一层是 oracle，论文用人工标注答案，企业要用业务验收，后者没有论文覆盖。Magneto 作者明确说 Valentine 分数虚高。
5. **开源只能拼出底座的下半截**：剖析（DataProfiler）、测试（Great Expectations）、转换（SQLMesh）、记录链接（splink/zingg）都有可生产项目；语义映射与端到端治理 agent 只有 8–22 stars 的研究工件，没有可直接部署的产品。中文生态本轮未能取证，是明确缺口。

## 三个最关键来源

1. https://arxiv.org/abs/2410.15547 —— 同时给出“LLM 清洗有效路径”和“naive LLM 清洗 F1=0”的对照，是判断该环节自动化上限的核心证据。
2. https://arxiv.org/abs/2507.10897 —— 复杂多表 schema matching 的当前最好水平（F1 0.40）与 SchemaNet benchmark，直接对应“语义裁决”环节。
3. https://github.com/moj-analytical-services/splink —— 唯一活跃、可生产、有政府级使用背书的开源记录链接项目，代表“确定性工具可落地”的那一半。
