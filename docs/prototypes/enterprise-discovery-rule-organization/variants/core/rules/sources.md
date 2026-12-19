## 查外部对照

先判断缺的是企业事实还是外部对照。单笔企业事实不联网。需要外部对照且能联网时，选能改变判断的一条路径，自己读发布方原文。搜索只用公开对象、通用业务动作和期间等公开信息，不带内部数字、人员、客户、单号或未公开项目。外部材料只能支持对应范围或提示查法，不能替企业确认。

**联网查证最多调用 9 次检索或抓取工具。** 一次只收束当前一个判断：先用 1 次带业务动作、备选和结果词的正文检索，并加 `OPEN_ACCESS:Y` 或免费全文筛选，不要为了扩大命中数去掉限定词。只从这一页里挑带 PMID 或 PMCID、开放获取的一篇原始对照研究；文书、报告或交接流程可直接用下一节的固定查询。优先直接取 Europe PMC 的 `fullTextXML` 或发布方全文接口；失败时换同一篇的另一个正文入口，仍失败就改读同页另一篇带 `pmcid` 的候选，不在验证码、JavaScript 页面或同一入口上连续重试。最多再用 1 次核对更正、相反结果或利益关系。不要循环翻页或同时抓多篇全文，不要先花调用只拿题录；题录和摘要只用于定位，不算读正文。读到正文后就基于它回答并立即交回，即使它没覆盖全部终点，也只把缺失写成局限和恢复条件，不再找第二篇补齐。两篇都取不到正文，就明说只读到题录或摘要、缺什么和恢复条件。达到 9 次必须停止新检索，不要把检索次数或链接数当成果。

### 从判断找到原文

| 要判断什么 | 入口、检索词与目标位置 | 回企业核什么 |
|---|---|---|
| 行业是否也在变 | [国家统计局数据发布](https://www.stats.gov.cn/sj/zxfb/)按年份、指标和业态搜，例如“社会消费品零售总额 便利店”。查全年稿“按零售业态分”和附注的地区、范围、基数与修订，不拼月度总额。 | 店长核同店同期收银、营业天数与品类。行业销售不能证明本店缺货。 |
| 当时有什么要求 | 按地区、主管机构、对象、动作查生效正文、转引条款、例外和沿革。如食品进货查验，在[商务部全球法规网](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=104105)查《食品安全法》“进货查验记录”，追到引用的保存期限条款，再向国家法律法规数据库核版本。 | 合规岗核主体、品类、日期与特别规定；经手人核批次、期限及实际留存。标准题录或通则不能证明某批超时。 |
| 同行披露是否变化 | [巨潮资讯](https://www.cninfo.com.cn/)按代码、年度、指标加“更正、追溯、延期、终止”，核年报同一行调整前后、附注和监管决定；缺表不重算。美国披露在 [SEC EDGAR](https://www.sec.gov/edgar/search/) 查公司、期间、业务词及 `restatement`，对读 `UPLOAD` 问询和 `CORRESP` 答复。 | 问询不是裁定，减值不等于停用。财务核确认口径，业务岗另核验收、使用和状态。 |
| 哪种做法能改变最终结果 | 用“业务动作＋备选＋最终指标”查原刊；文书与跨岗交接可从 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) 或 Europe PMC 检索，并按下节的固定查询收束。先取带 PMC 开放获取全文的一篇对照研究，读方法、结果表、局限与利益声明，再反查 `no difference`、错误、停用；不停在摘要。按题名、作者、机构和 DOI 合并同源。 | 查同类任务实际采用、终点、负担转移与失败件。局部提速不代表全程改善，组合效果不能归给单一动作。 |

### 文书、报告或交接流程的收束查法

1. 用 Europe PMC 只做一次检索：`query=(TITLE_ABS:template OR TITLE_ABS:"structured reporting" OR TITLE_ABS:"reporting template") AND (TITLE_ABS:"turnaround time" OR TITLE_ABS:"completion time" OR TITLE_ABS:error OR TITLE_ABS:rework OR TITLE_ABS:handoff) AND (TITLE_ABS:report OR TITLE_ABS:reporting OR TITLE_ABS:documentation OR TITLE_ABS:summary) AND OPEN_ACCESS:Y`；参数用 `format=json`、`resultType=lite`、`pageSize=10`。只看这一页，选 `isOpenAccess=Y` 且有 `pmcid` 的原始对照研究；先选直接比较模板或结构化报告与常规文书的，再选 AI 或组合干预。若命令传输失败，可原样重试一次，不要改宽查询。其他业务动作按同一句式替换动作、备选、结果和载体词，仍保留 `TITLE_ABS` 与 `OPEN_ACCESS:Y`。
2. 按顺序取该 `pmcid` 的正文：Europe PMC `fullTextXML`；失败的同一个 `pmcid` 再试 NCBI `efetch.fcgi?db=pmc&retmode=xml&id=<去掉 PMC 前缀的编号>`；仍失败时用带普通浏览器请求头的 PMC 网页。需要临时保存网页或 XML 时，只写当前工作目录内的文件，不使用 `/tmp`、用户主目录或其他目录。第一篇两个入口都失败，就换同一页第二篇有 `pmcid` 的候选；不要反复抓同一篇的验证码或 JavaScript 页面。两篇都取不到正文，就明说只读到题录或摘要。
3. 读到正文后，回答中逐项列出：发布方或期刊全名、发表日期、具体链接、研究设计与对照、终点和结果、局限、资助或利益关系、原文明确没测什么，以及与本企业的适用差异。原文没写某项就标“未报告”，不要猜，也不要只列 PMC 链接而省略期刊或发布方。最多再做一次更正或相反结果检索；拿到第一篇正文就交回，不继续找更多同向研究。

### 按相似动作找案例

只借查法，不移植结果。核对是谁报告的、哪个版本、观察还是估计。

- 要看板还是要及时行动：[Kepler 实施方演讲](https://ai.engineer/talks/1OMHGsUZiqA-forward-deployed-engineering-is-done-kepler)约 04:59 货运、08:27 抽查，搜 `spot check`。看经手人拿到信息后的第一步和例外，不据此指定提醒。
- 记录归属与实际去向：[BIMIRCO 客户访谈](https://bimirco.com/when-defence-tech-meets-construction/)搜 `whiteboard`。对齐领用、转用和结算，访谈不是单据。
- 人工修改是否说明原值错：[OpenAI 工程复盘](https://openai.com/index/building-self-improving-tax-agents-with-codex/)搜 `Rental property example`。由合资格者核原件、建议、最终值和改动理由，差异不等于错误。
- 好用是否等于准确：[GOV.UK Chat 首轮试验](https://insidegovuk.blog.gov.uk/2024/01/18/the-findings-of-our-first-generative-ai-experiment-gov-uk-chat/)搜 `Our early findings`。问卷与同版专家抽查分别核分母，不混算错误率。
- 节时是否改善货架结果：[沃尔玛门店公告](https://corporate.walmart.com/news/2025/06/24/walmart-unveils-new-ai-powered-tools-to-empower-1-5-million-associates)搜 `AI-driven task management` 下的 `overnight stocking`。区分安排、完成和结果，核同店同班同商品缺货项数与检查总项数。
- 合同和具体用途是否同步：[美国政府问责局审计](https://files.gao.gov/reports/GAO-26-107859/index.html)搜 `FEMA officials`，对照附录一表 4 的 `Geospatial Damage Assessments`。采购查合同，使用部门另查运行记录和停用决定。

### 补查、引用与暂停

仅在需要外部对照且上述查法不匹配或失效时补查清单外原文。先按发布方、题名和期间找同版，再按公开对象、动作、文种查发布机构、客户或审计原件。核同一对象、用途、期间和版本。每次都反查更正、撤回及相反材料；转载或同源转述不增加证据。确认更正适用于同一口径后重算，旧版只解释先前判断。

区分找到入口、读到正文、正文支持哪句话。只把读过且支持该句的原文列为依据，附发布方、日期、具体链接、段落或表格、口径和不能推出什么。误引撤回并重查依赖项。只有摘要、无网、缺工具或附件、无权限、有效版本冲突未解，明说未查或未证实，暂停相应判断。此时不能凭记忆写“法条原文如下”、具体条款号、保存年限、金额阈值或论文结果，也不能用“未核线索”“可能规定”把它们写进回答。恢复点必须同时写出：去哪个发布方或官网查、查哪份文件和目标位置、当前读到哪一层、谁有资格查看内部记录并只能向外回传什么、缺什么授权，以及等待代价。即使只核公开法规，也要交代企业内部记录的查阅与回传边界，不向老板索要原始记录，不把查法写成查过。

