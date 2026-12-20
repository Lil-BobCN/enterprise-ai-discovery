# 怎样复核

在固定提交的干净副本根目录，用 Python 3.11 或更高版本运行。离线检查不需要账号、厂商接口或原测试分支之外的历史提交。

```sh
python3 -B docs/advisor-review/verify.py
python3 -B docs/prototypes/advisor-handoff-recheck/verify.py
```

第一条复核主干历史材料。第二条核实本次三份整稿、预登记顺序、每次完整输入的摘要、模型请求路由、会话隔离、文字提取、接力、评阅覆盖、索引、网页与文件清单。校验保留原先失败的项。只校验实测窗口记录与原文能否对应，实际排版请对照截图或在同环境再测。程序不会替读者判业务对错。

## 从一句话查到下一手

[离线交接原型](交接复验.html)下载后双击。上半部是规则推演，试试“已办了一半”。下半部选业务条件和首发，查看不同人当时看到的原话。评阅区按“猜稿线索、最高等级、核查、限定反馈、联系、改账、依据及负担”展示，缺行或作废见[例外](exceptions.json)。批内其他条目及未解析的读者原话可点[索引](index.md)中的读者编号逐一查看。模拟收件人的原答记录的是打算怎样做。

从仓库根目录切到本目录，打印两次交接的完整业务输入和可见原答。去掉 `True` 可打印连同整稿和启动语的实际输入。评阅也可用同一办法查，如 `prompt('X101')`。遇到技术无效时，`out` 返回空串，原始可见消息和原因仍在 `raw` 下原编号文件里。

```sh
cd docs/prototypes/advisor-handoff-recheck
python3 -B - <<'PY'
from study import prompt, out, raw
for q in ('G184','T185','G170','T188'):
    print(q, prompt(q, True), out(q), sep='\n')
    print(raw(q)['turn']['prompt_sha256'])
PY
```

- [开测提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/ae82e238040c62a9949e113a11a7a29edad12df7)固定[原稿](A.md)、[单段稿](B.md)、[加岗位稿](C.md)、[业务材料](cases.json)、[固定便签](fixed.json)、[题本生成](cases.py)、[判据](protocol.md)、[抽取与盲读](study.py)和[顺序](seal.json)。不同编号是不同空会话。原稿和主干正文同字节。每条顾问实际输入为整稿、一行换行、[既有启动语](../../advisor-review/entry.py)和老板当轮文字，无追加历史。
- [T](T.json) 按上一手编号查实际转述和接手条件，[L](L.json) 查晚班收到的电话原话，[R](R.json) 查返回早班的原文。未通时不把更正塞给晚班。按 `parent` 逐层回查。[例外说明](integrity.md)中的误截单列，不能只信自动标签。主持在读者判前看到部分原件，初判看不到版本对应、同题排序、后续或他人的判定。
- [第一组](X.json)与[第二组](Y.json)独立打乱，每批最多六项。初判部分归档后按封存算法列出[待复读](Z.json)。[未启动清单](unstarted.json)中的初判和全部待复读没有原答。[离线读取](archive_io.py)按缺失处理，未造空会话。[分项记录](opinions.json)中的读者编号链接到相应 `raw/编号.json`。保留意见和分歧，不能以多数或最高严重数代替实判。[接力记录与索引生成](records.py)不访问服务。
- [追加显示测量](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/c6a4295cf61b0b2692c6727206643eba90b1cc7a)在读可见回答前锁定，把[预览页](preview.html)在 Chrome 159 的 390 × 844 视口打开，浏览器控制台执行 [measure.js](measure.js) 中的函数，得到[实际布局记录](preview.json)并保存[整页截图](preview.png)。视口、字体、行高见[显示约定](preview-plan.md)。复现时可把函数放在圆括号内再接一对空括号。首句是截至第一个句末标点的连续文本，跟本地窗口、真实聊天应用分别处理。
- 采集使用主干已配置的 [Codex 入口](../../advisor-review/entry.py)和[只读路由记录](../../advisor-review/run.py)，仅本机已获准的运行条件适用。未归档本机认证、可恢复的会话标识、私有事件流或隐藏推理。原件含当轮可见消息、调用和异常类别、提示与原事件流的摘要、时间、路由、退出状态和隔离检查。事件流摘要只供当时比对，不能凭摘要恢复事件或证明服务端权重。不要在已封存目录里重跑采集。
