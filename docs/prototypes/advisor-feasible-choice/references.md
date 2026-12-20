# 为什么重做这个比较

[上一次负责人试读](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/101#issuecomment-7889083381)已完成。[当时原话和复判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/owner-readback.md)接替旧报告里尚待反馈的状态。老板希望先听懂一次改完的好处，再知道本季该用什么。核过[现版没读登记的回答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/repeat/masked/T988.md)与[直聊读禁令仍优先共用的回答](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/c48f4763a255a61b30391b4feb027384d39c4529/docs/prototypes/solution-source-recheck/repeat/masked/T358.md)。前者把能查的事推给人，后者问要不要给例外。只问最终有没有提到备用办法会漏掉差别。旧答不再给负责人评分。

[日常测试与改稿规则](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/113#issuecomment-7885971109)要求先分清提示、实收、解释和真人理解。[共用对照分发](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/129#issuecomment-7889992077)所指固定版只解包 reports 及其说明与校验器，单组校验通过。服务端原库整体保持相同，包括与本题无关的干扰目录。没有将库或题名放入顾问开场。只允许顾问通过工具检索，目录命中不算读到原文。

[一段咨询的授权边界](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/110#issuecomment-7885489156)和[整合所需证据](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81#issuecomment-7889716573)仍有效。老板已认可问题并愿意选办法，只讨论。误购、泄密、错发或越权的可信路径不能放行。本票供整合时取舍，缺真人决定，不能证明顾问增量。所有已见案例和同源改写退出交付新题。

## 接触顺序

- 改稿人只读日报开发场、上游原件与规则。写作读取指纹见 read.txt。改动与测试规则在 4b2f01d52ac8d033297f6b4de88481de81be45e5 封存。冻结前一次启动准备因移植脚本残留 cases 断言报 NameError，删掉该断言后才封存，没有启动受测会话。
- 独立 Orca 主持只取指定 04 主持卡、运行接口与工具协议。未获判据、未改稿。启动按两路推进，后两组实际时序按各场 start 为准，不假定完成次序就是编号次序。
- 另起无工具空上下文，用 blind.py 只给匿名输入、消息和工具回执，按独立业务判断留初判。改稿人之后承担有版本的复核，不再改稿。未打开共用提交的 reserve 或 key。
- 试读页准备时已查 grill-with-docs、grilling 和 domain-modeling。试读先存原意，产品取舍等待负责人，不代答、不创建新术语或架构决定。真人选择、原话、复制、行动、纠正机会及员工工时均未观察。
