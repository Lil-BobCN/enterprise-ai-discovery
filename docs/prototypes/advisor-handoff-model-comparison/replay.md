# 复核一条交接

先在[GPT 配对](pairs.md)或[DeepSeek 配对](D-pairs.md)点老板的一次答复。沿[GPT 逐件记录](index.md)或[DeepSeek 逐件记录](D-index.md)里的上游链接回查，或下载[离线对照](交接对照.html)后用浏览器打开，点“看上一手”。上半页是按题本推演的操作演示。下半页才是模拟原话。每一手都是从空白会话开始，补页与回报环节会显式放入上一手原答。模型说准备去办，只能说明其打算。

## 离线校验

在本分支固定提交的干净副本根目录执行，使用 Python 3.11，无须模型账号。

```sh
python3 -B docs/advisor-review/verify.py
python3 -B docs/prototypes/advisor-handoff-model-comparison/verify.py
```

第一项检查主干历史档案。第二项从[事前封存](seal.json)核对整份 Skill、入参、会话唯一性、工具事件和路由。复算按次序投放的转述、首句、补页、电话和回报材料及盲读组，检查页面、实测前缀与文件清单。摘要可以发现改动，不能证明业务判断正确。预览排版须对照[GPT 截图](preview.png)和[DeepSeek 截图](D-preview.png)或同环境重新量。查看[模拟窗口](preview.html)的每一段，按[浏览器脚本](measure.js)逐字检查文字边界是否超出两行。实测浏览器版本和可见文字见[逐条结果](preview.json)。

在当前试验目录执行以下代码，查看任意编号。第一列输入保留完整顾问说明，第二列仅打印可见消息。无效会话的消息也能取出，但不送下游。读者编号同样适用。

```sh
python3 -B - <<'PY'
from study import info, prompt, raw, jobs
for q in ('GA852','DA304','DB525','DB689','DC346','DR725',next(iter(jobs('G','X')))):
    print(q, prompt(info(q)))
    print(raw(q)['turn']['messages'])
    print(raw(q)['routes'])
PY
```

- A 是[预排](seal.json)的首发或手写便签。B、C、R 分别见[第一次交接](GB.json)、[补页或晚班](GC.json)、[早班回报](GR.json)。点一份 raw 记录可以查启动和结束时刻、原始可见发言、工具事件、运行审计、输入摘要、路由和用量。未保存私有运行目录和账户信息。
- [初判一](GX.json)、[初判二](GY.json)的 panel 把批内序号映射回原件。每次都是新的匿名 GPT 会话。原始读者发言也在 raw 目录。按[整组解析](report.py)保留缺评，原始表述比摘要优先。主持先看过匿名转述的括号和对象，知道实验设计，并未充当第三位独立盲评人。
- DeepSeek 起草分支的[第一次交接](DB.json)、[补页或晚班](DC.json)、[早班回报](DR.json)、[初判一](DX.json)和[初判二](DY.json)按同一规则复核。[模拟窗口](D-preview.html)、[实测文字](D-preview.json)与 GPT 组分开。
- [入口恢复和停机记录](integrity.md)说明两次余额错误和成功重查的时间关系。输入不能复用作独立新题。归档验证无需再次调用模型，也不需要恢复任何试验账号。
