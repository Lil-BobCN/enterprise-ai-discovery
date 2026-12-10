# C. Data agent 产品：在修底座，还是只在已治理的数据上查询

访问日期：2026-12-10。证据等级：【已验证】有官方文档或可运行产品；【仅宣称】只有营销页/媒体稿；【无方案】没有对应能力。
访问限制：Google 站点从本机直连超时，经可达 IP 解析抓取 docs.cloud.google.com（页面为官方原文）；Julius 被 Cloudflare 拦截，只取到官网 meta；数势未找到可访问的官网，只有媒体稿。
判定口径：“修底座”指数据接入、清洗、schema 映射、实体匹配、对账这五件事，任一产品只做查询/看板即记为“否”。

| 产品 | 宣称能力（官方原话/转述） | 对数据底座的前提假设 | 能否修底座 | 部署形态 / 国内可用性 | 来源 URL | 证据等级 |
|---|---|---|---|---|---|---|
| Databricks Genie / Genie Agents | “ask data questions in natural language… Every answer is grounded in your organization's data and governed through Unity Catalog” | 数据已注册到 Unity Catalog；表和列有描述；作者配 knowledge store、instructions、example SQL；最多 50 个表/视图/指标视图；需 pro 或 serverless SQL warehouse | 否。生成 SQL 只读；不接入、不清洗、不做实体匹配或对账。Genie Code/ZeroOps 可在平台内修管道，但那是另一个产品面 | SaaS（AWS/Azure/GCP/SAP）；中国大陆未查到区域 | https://docs.databricks.com/aws/en/genie/ ；https://docs.databricks.com/aws/en/genie-agents/concepts ；https://docs.databricks.com/aws/en/genie-agents/set-up | 已验证 |
| Databricks LakehouseIQ | “a knowledge engine that learns the unique nuances of your business and data to power natural language access to it” | 依赖 Unity Catalog、仪表板、notebook、数据管道和文档里已有的信号；“the more documentation you add, the better” | 否。只学习既有资产，不生产资产；现文档入口已并入 Genie Ontology（context layer） | 同 Databricks | https://www.databricks.com/blog/introducing-lakehouseiq-ai-powered-engine-uniquely-understands-your-business ；https://docs.databricks.com/aws/en/genie/genie-ontology/ | 已验证 |
| Snowflake Cortex Analyst | “business users can ask questions in natural language and receive direct answers without writing SQL”；用 semantic model 提升 text-to-SQL 准确率 | 必须先有 semantic model（YAML 或 Semantic View），定义表、列、指标、关系；对底层表有 SELECT 权限 | 否。语义视图要人先建（Semantic Studio / CREATE SEMANTIC VIEW），产品只生成并执行查询 | SaaS；中国由神州云计算运营（snowflake.cn） | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst ；https://docs.snowflake.com/en/user-guide/views-semantic/overview ；https://www.snowflake.cn/ | 已验证 |
| Microsoft Fabric data agents | “build your own conversational Q&A systems… about the data that your organization stored in Fabric OneLake” | 数据已在 OneLake 的 lakehouse/warehouse、Power BI 语义模型、KQL 库或 ontology 中；最多 5 个数据源；只读；不支持非结构化；仅英文；回答最多 25 行 25 列 | 否。官方明确“only generates SQL, DAX, and KQL ‘read’ queries”，不生成写操作；文件要先入表 | SaaS，需 F2 或 P1 容量；中国大陆可用性未确认 | https://learn.microsoft.com/en-us/fabric/data-science/concept-data-agent ；https://learn.microsoft.com/en-us/fabric/iq/overview | 已验证 |
| Google Data Agents / BigQuery data canvas | “create data agents that automatically define data context and query processing instructions for a set of knowledge sources”；canvas 可“find, transform, query, and visualize” | 知识源是 BigQuery 的表、视图、图、UDF；需自定义表/字段元数据、instructions、verified queries、glossary；canvas 依赖 Knowledge Catalog 元数据 | 部分。canvas 能在 BigQuery 内做转换；不做跨系统接入、实体匹配、对账。官方称 canvas“isn't intended for direct use by business users” | Google Cloud 公有云；区域页无中国大陆 | https://docs.cloud.google.com/bigquery/docs/conversational-analytics ；https://docs.cloud.google.com/bigquery/docs/data-canvas | 已验证 |
| ThoughtSpot（Spotter / BI Agents） | “Spotter is your personal AI analyst”；BI agents “build your models, answer questions, create Liveboards … all on the definitions your team governs” | 先有 Model/语义层；官方把“data model readiness”列为部署前置；建议模型少于 50 列，列名、同义词、描述齐全 | 否。SpotterModel 只起草模型定义，不做接入清洗；语义层仍需人确认 | Cloud（SaaS）+ Software（自托管） | https://www.thoughtspot.com/product/agents ；https://docs.thoughtspot.com/cloud/latest/spotter-model ；https://docs.thoughtspot.com/cloud/latest/semantic-layer | 已验证 |
| Hex | “AI analytics platform for trusted data exploration, agentic notebooks, conversational self-serve analytics”；Threads 基于“semantic models and warehouse tables”回答 | 已连接数仓；优先 semantic models 和已背书资产；Governed mode 可限定只用语义模型 | 否。notebook 可临时写 SQL/Python 清洗，但没有接入、调度、治理产品 | SaaS；含单租户、EU、HIPAA 独立域名 | https://learn.hex.tech/docs/explore-data/threads ；https://learn.hex.tech/docs/connect-to-data/semantic-models/intro-to-semantic-models ；https://learn.hex.tech/llms.txt | 已验证 |
| Julius AI | 官网：“Research complex topics, analyze data, and create presentations, dashboards… in one AI workspace” | 上传 Excel/CSV 或连 Postgres；分析在会话内完成 | 仅文件级临时清洗；不能建企业级底座 | SaaS；官网被 Cloudflare 拦截，国内可用性未查到 | https://julius.ai/ | 仅宣称 |
| 用友 BIP / YonAI | “YonAI智能平台：企业数智化大脑”；YonGPT、友智库、智能助理、数智员工 | 跑在 BIP 业务系统与主数据之上；AI 负责编排已有业务能力 | AI 层否；底座由 BIP 数据平台/主数据承担（本次页面未展开） | 部署形态官网未明示，未确认 | https://www.yonyou.com/products/YonAI | 已验证（产品页存在），能力为厂商宣称 |
| 金蝶云 / 金蝶 AI 套件 | “企业智能体操作系统 灵基（lingee）”；提供“AI Ready 的数据能力”；含小K、Agent、数据云 | 数据要先“AI Ready”；依托苍穹平台与 ERP 数据 | AI 层否；数据云/苍穹承担底座（未展开） | SaaS + 私有化；“私有化部署系统也可在线升级，确保数据不出企业” | https://www.kingdee.com/products/ai_suite_cn.html | 已验证 |
| 帆软 FineBI / FineDataLink / 悟帆 | FineBI 自助分析；FineDataLink“一站式数据集成平台”（实时同步、ETL/ELT）；悟帆“AI 数字员工搭建平台，连接真实业务数据、流程与权限” | FineBI/悟帆 假设数据已集成；FineDataLink 负责接入 | 组合可以：FineDataLink 做接入、同步、ETL；FineBI/悟帆 本身不做实体匹配或对账 | FineDataLink“支持本地部署试用”；FineBI 另有 Cloud（九数云）SaaS | https://www.fanruan.com/finebi ；https://www.fanruan.com/finedatalink ；https://help.fanruan.com/finedatalink/ | 已验证 |
| 瓴羊 Dataphin | “数据建设、治理、运营、消费的一站式全链路 Data x AI 服务”；“AI 治理工作台”多 Agent、SOP 驱动 | 先做规范定义、建模、质量、资产，再谈消费 | 是（国内最接近）：建模、规范定义、质量、资产、数据服务；“实体匹配/对账”仍要项目实现 | 阿里云公共云可购；专有云未在本页确认 | https://www.aliyun.com/product/dataphin ；https://developer.aliyun.com/article/1777073 | 已验证 |
| 数势 SwiftAgent | “整合异构数据源、自动化构建业务语义层、生成深度洞察报告及智能策略建议”，实现“分析-决策-行动”闭环 | 指标/标签语义层（厂商称可自动生成） | 宣称可做接入与语义层构建；无实体匹配、对账证据 | 未找到可访问的官网（候选域名均为停放/出售），部署形态未查到 | https://news.tom.com/202504/4300091235.html ；https://m.ebrun.com/577795.html | 仅宣称（媒体稿） |

## 结论：缺的那一段

data agent 产品与“修数据底座”之间，缺的是一条从原始业务系统到可信语义层的生产线。这条线包含五件具体工作：接入、清洗、schema 映射、实体匹配、对账。产品目录里没有任何一个 data agent 把这条线作为自己的责任。

第一，语义层是输入，不是输出。Snowflake 要客户先建 semantic view，Databricks 要 Unity Catalog 里注册的表和指标视图、再配 knowledge store，ThoughtSpot 要 Model，Hex 要 semantic model。产品消费语义层，最多辅助起草（SpotterModel、Dataphin AI 工作台、数势宣称自动生成），但口径对不对、指标能不能对上财务账，仍由人确认。

第二，只读边界写得很清楚。Fabric 明确“only generates SQL, DAX, and KQL ‘read’ queries”；Genie 明确“Generated queries are always read-only”；Cortex Analyst 只生成 SQL。它们不会回写主数据，也不会修正源系统里的重复客户、错配物料、跨系统差异。

第三，国内厂商的产品边界更诚实。帆软把“修底座”放在 FineDataLink，瓴羊放在 Dataphin，用友/金蝶放在自己的数据平台或数据云；agent 只是消费端。海外厂商则默认 lakehouse、warehouse、语义层已经把底座问题解决了。

第四，少数“反向修底座”的能力都很窄。Genie ZeroOps 能监控管道、发现数据质量问题和提议修复，但只覆盖 Databricks 平台内的管道；Genie Ontology 从既有报表和查询里学习业务定义，但不产生新的可信数据；ThoughtSpot SpotterModel 起草模型，不碰接入。跨系统实体匹配和对账，没有产品化证据。

第五，因此卖给老板时要分清两笔账：data agent 买的是“已治理数据上的查询速度与解释力”，不是“把烂数据变干净”。后者是数据集成/治理项目，按人天和口径确认计价；前者按席位和查询量计价。把两者混在一个合同里，验收时一定扯皮。
