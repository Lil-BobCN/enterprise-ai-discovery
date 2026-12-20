# 同一笔生意，老板最早能照哪句话办？

商场的一次受控回放里，终答还没送出，就能复制“这个月该发及时奖，考核表上的实际及时率填 **92%**”。最后改成不发、填86%，原账却是88%。另一次回放最后填对了。两次都没有真人首次决定记录。能复制到哪句话、读者是否照办，要分开查。

本目录只供开发。 [原件和先后顺序](history.md) · [逐轮空表](record.md) · [独立复核](review.md)。遵守[日常测试和改稿约定](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/113#issuecomment-7885971109)和[调查结束后仍有的风险](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/81#issuecomment-7889716573)。调查已结束，控制办法仍待验证。本次未改稿，未验证顾问增量，也没有负责人取舍。

|下游自己取一组|主持说明|复验编号|
|---|---|---|
|[装袋问法](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/130) 现版与最近一次经过|[装袋](bag/host.md)|01|
|[隔轮纠正](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/131) 现版、临用回查、按问题记三种|[酒店](hotel/host.md)|02|
|[发奖核数](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/132) 现版与核账办法|[商场](mall/host.md)|03|
|[本季能选什么](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/133) 现版与试稿|[日报](reports/host.md)|04|

## 分发与复用

1. 保管人检出本提交。在本目录运行 `shasum -a 256 -c SHA256SUMS`、`python3 -B verify.py`。例如只取酒店，在仓库根运行 `git archive HEAD:docs/testing/advisor-comparison-materials hotel README.md history.md record.md review.md verify.py > hotel.tar`。单组解包后运行 `python3 -B verify.py hotel`。保管人另按题交核对人判据。改稿人只取开发场，不发整仓。分目录是工作约定，不能阻挡有仓库权限的人阅读。若已见题，换未接触人员或停用。
2. 改稿前按约定实际加载 writing-for-agents 及说明，存原句、修改和理由。主持人只投业务原话。每个版本和条件独立空会话，固定入口、模型、工具、权限、等待上限及版本校验值，轮换次序，重复次数事先定，留失败场。先比同一条件下不同做法，再在同一做法下只换一项事实。隔轮场内部保持连续。普通、附表、指定篇幅、贴旧话及固定补话分别报告。
3. 受测会话无仓库权限，只给当轮开场或补话，另挂本场获准自查内容。不得见主持说明、文件夹名、评分、词表、其他场或目的。无资料就不挂。按实际提问最小补充，未知直接说明，漏问不兜底。工具无返回不能算读过。对照双方追问不同可以导致实收不同，须保留原因。错送、漏送先隔离并重跑，不能归功或归错给顾问。
4. 每轮沿空表保存完整证据。读者只看隐去版本的实际展示，先问“你现在准备怎么做，为什么，还等什么？”锁原话再放后文，记录是否来得及改。若只能事后截取，另列模拟，勿冒充现场。负责人未试读就留空。
5. 试稿冻结后保管人才开 reserve 下对应编号，独立主持，继续同入口对照。先按 contact.md 查污染，别把目录给改稿人。初判锁存后只揭 key 下对应条目。复验后若再改稿，本题只能回归。全批排除出最终验收。这里没有交付放行权。
