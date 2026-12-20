# 离线复核顺序

在本分支仓库根目录，用有共用提交的完整 Git 仓库和 Python 3.11，不开优化。若共用对象缺失，先按[共用材料交接](https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/129#issuecomment-7889992077)取固定提交，只需访问其中 bag 的四件原件。

```sh
cd docs/prototypes/advisor-shared-meaning
shasum -a 256 -c SHA256SUMS
python3 -B verify.py
python3 -B index.py
python3 -B build.py
git diff --exit-code -- index.md 试读.html
```

[冻结规则](protocol.md)和[开发设计](design.md)在 19df4ef 先提交，freeze.sha 核原始输入、运行入口与说明。复核脚本用原稿加启动语和首轮来话重建模型实收摘要，再按会话哈希和逐轮累计摘要核对连续性，检查每条初判材料与原答逐字相同。完整答复见 raw 和 hold/raw，独立初判及另存映射见 initial。每份 JSON 按列表顺序读，input 为业务原话，messages 为有序原答，audit 为客户端记录核对结果，route 只保留模型和响应状态，duration_ms 单位毫秒。终端采用完整消息，未采集逐字流、剪贴板和真人反应，不能推断何时有人复制或照办。运行期间的原始事件只存摘要，业务原文和失败状态另存。

网页验证给开发者用。在已有 Playwright 和配套 Chromium 的环境中运行 `node browser.cjs`。浏览器断网，从本地文件打开，两个宽度遍历每一组每一步，核对可见全文、未作答不能前进、首屏没有后文及版本、回退后不能改写、下载条数、无横向溢出和联网请求。导出检查仅用占位文字，未保存为真人反馈。业务读者无需安装任何软件。

batch.sh、bakery.py、engine.py、judge.py 和 hold/run.py 是当次在线运行留档，需原获准本地提供方，不能用来覆盖原场。decisions 已保留当时选择，只能复核当时实答，换一场不能照发旧卡。按问再测须用空目录和新会话，重做主持。试读原型与正式包分离，不开合并请求。

独立主持运行时，host.md 在隔离目录，hold/run.py 从其父目录读卡，在本票目录调用 engine。hold/order.json 保留当时临时文件名和摘要，核验按文件名取同份本地副本。hold/host/key.md 是主持人自己写的发卡说明。留用判据只来自调度者按题分出的 reveal.md。未打开共用仓库的留用题或判据目录。独立主持和面包店各串行，复核会话另开，部分初判与后续受测重叠，瞬时总调用可能达到三路。两路受测上限未超过，不能据机器耗时比较版本快慢。
