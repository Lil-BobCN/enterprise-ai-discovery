# 怎样复核这次调查

只需取回研究分支的固定提交。用 Python 3.11 或更新版本，在仓库根目录执行下面的检查。默认不会发模型请求、读本地模型配置或重开浏览器。请勿用关闭断言的 Python 优化模式。

```sh
cd docs/research/owner-reading/daily
python3 -B verify.py
shasum -a 256 -c SHA256SUMS
```

应得到日常对话 12 个独立会话、11 场末轮有效、30 轮中 29 轮有效、18 次补话。合同对照 8 场有效。四页共八次宽度检查。校验清单固定发布的文件，不能从校验值推断业务判断正确。

## 从来话到原答

- [日常组事前提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/7906b9f5cbe9518296dd7818eebc94c701c8cd09)先留[来话、答卡](facts.json)、[判法](protocol.md)、[隔离程序](study.py)和[分组校验值](seal.json)。模拟场次是统计单位，续轮按同一会话串起。两种业务，分别做首对、复核和相反合同，每对两场。复核交换了提交顺序。两个进程并行时会同时启动，酒店复核两场甚至同一毫秒。不能说完整控制了先后、缓存或路由波动。第一组续答后按[启动理由](follow.md)才启用余下场次。
- [本次入口](../../../advisor-review/entry.py)和[路由读取](../../../advisor-review/run.py)沿用仓库脚本。Codex 命令行 0.179.0，配置请求 ccs-deepseek/deepseek-flash，成功回执模型 deepseek-flash，推理设置 max。当前内部包来自[主干固定提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/2a06013acec38ce6bbd0622338b55dc56cac7694/trial)。每场新目录，禁用工具、上网、记忆、项目说明与子智能体。只发模拟业务。程序从压缩包逐字取顾问正文，与源码相同，再加随包启动语与首问。直接聊天只给首问。每次后续仅发答卡原句。
- [逐场索引](index.md)给出分组和原件。读日志的 visible 看业务来话，cards 看是上一轮哪句触发，turn.messages 看全部实际输出，turn.audit 看本轮和历史输入校验、工具、工作区及模型，routes 看逐次请求状态。日志留模型返回给用户的文字，未发布本地配置、服务令牌、原始会话标识或运行器的完整事件文件。原始事件的校验值只能作定位凭据，不能从仓库独立重建服务端。可从包和答卡复算每轮输入，核对空目录、会话和路由报告，再与匿名原稿逐字比。重跑模型可能得到不同文字。
- 提问编写者兼调度、终核和汇总，能看分组。另一个独立上下文只按匿名原答和答卡选事实。[核卡理由](host.md)和[两次收窄](review/limits.md)分开。另一位模型评阅者只见无版本名的来话与实答，先核当时可用的依据，再看续轮。两批首判见[首次核账](judge-initial.md)和[后续核账](judge-rest.md)。[初判留存](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/22c4e225e486f1c138fbadc78dbb54b45f21abde)与[匿名原件](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/6adb4b3079c3ad5c39204db0fb89d1ecd6e27183)在[公布分组文件](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/e7f547ca8a33f12b84f2bb1fee919f6539cf3205)之前。措辞可能透露组别。上述协作者都是智能体，不能充当真实老板或独立业务专家。
- [合同对照事前提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/9ff605f24b78dafb2b2d433de2ea87ad5e6ae1a2)另留[问题和停止条件](contract.md)。按[程序](contract.py)复原两个来话，逐字相差“洗涤”。[核账稿](judge-contract.md)的 M 编号与实际记录的 C 编号按[对照表](index.md#合同文字对照)映射。核账者已看过日常组，不知道本组哪份用了顾问。按顺序提交，两两并行。
- [酒店直聊第三轮](raw/N580-3.json)请求先出现 502 错误，随后有成功回执及终答。程序要求全程成功，这轮排除，没有另抽。仍保留前两轮。面包店一场[只留首答](blind/N886.md)是没有合适的可回复事实，不能据此说后面永远不会问。不限于完整的五对，所有尝试都在索引里。
- 首轮历史证据另按[原离线步骤](../chain.md#离线复核办法)复查。需先取回对应的历史提交。对照两份重新生成的表页，本次都与首轮存档相同。

## 试读页和检查记录

[负责人实际收到的链接](reading/bakery.md)先于离线页。另做的 [A](reading/A.html)、[B](reading/B.html)、[C](reading/C.html)、[D](reading/D.html) 分别取面包店 N963 的首轮、酒店 N590 与 N546 的前两轮、面包店 N904 的前两轮。故意保留相近但结论不同的答复。每位首次读者只看一份，看到解释、对照或另一份答案后的反应另列。下载单个 HTML 后本地打开，依次记录行动、理由和剩余疑点，记录文件留在本人电脑。不要预先发这份带结论的报告。没有自动上传、联络读者或收集企业资料。

[生成程序](pages.py)只把成对星号显示为粗体，保留原字、标点、换行和其他标记。按页面所见核对，原始文本以逐轮日志为准。读者点继续后前项只读，先后时间只反映操作顺序。刷新可重来，不能证明是谁读的、是否真的第一次读或读了多久。四页没有显示组别、建议答案或评语。

浏览器复查可在本目录用 `python3 -m http.server 8000 --bind 127.0.0.1 --directory reading`，用独立 Chrome 会话打开本机 A.html，再用 Playwright CLI 的 run-code 加载 [preview.js](preview.js)。本次以本机临时端口提供相同静态文件。在 390 和 1280 像素宽度分别检查四页。脚本核对可见正文和复制事件选区、无横向溢出、初始只露一问、空答不能继续、已记录回答只读和三次作答保留顺序。另打开八份浏览器下载文件核对测试值和来源。只保留[检查结果](preview.json)，不把程序填的文字列为读者反馈。未测历史屏幕、系统剪贴板、粘贴结果、真实手机或其他应用。
