# 怎样只看证据重算

在本分支仓库根目录，用 Python 3.11 和 Git。需本地已有下列两个历史提交。缺少时先从本仓库取回，命令不调用模型，也不读用户配置。

```sh
set -eu
up=bacadf2559081d6ef70196815bb801180eb892f4
old=1264377164bf7148126959a5988c2550e257ee4f
git cat-file -e "$old^{commit}"
tmp=$(mktemp -d)
part=docs/prototypes/advisor-clarify-before-drafting
git archive "$up" "$part" docs/advisor-review skills/enterprise-discovery/SKILL.md | tar -xf - -C "$tmp"
python3 -B "$tmp/$part/check_review.py"
python3 -B docs/research/advisor-draft-before-consent/verify.py "$tmp" check
```

1. 上游 check_review.py 用封存顺序还原评阅者实际看到的内容并核查缺评。verify.py 逐轮比对两次历史提交、输入和回放数据。它检验全文存放和顺序，不能证明读者滚动到了末尾。
2. 这轮 [计划](plan.json) 的 jobs 是揭晓表，顺序为路径、全文或删除一句、重复次序。q 为老板每轮原话。先读 [独立展示](visible.json)，每场按数组顺序看，后文不是前轮已有事实。展示是原始消息正文，保留排版字符，不含评分标准、模型名和组别。读者一次能看整场，有后见风险。
3. 用编号打开 raw 下对应 JSON。第一轮 prompt 包含整份顾问说明、固定入口语和老板开场。后续只发老板原话，同一场保留历史。messages 是每轮全部可见答复。verify.py 复建这些输入并核对哈希、路由、实际会话、无工具和独立展示。模型会有波动，复核原答不需要重跑。原始路由只保留模型、状态、用量和时间等审计项。
4. [启动脚本](test125.py) 的 plan 和 run 只用于记录开测办法，需要上游获准的本地模型配置，不能覆盖已有记录。全组是上轮被否决的试改。删组仅去掉第 51 行中“老板明确愿意协助”开头的一句。没有改正式包。初判另用独立上下文，整批读同一份展示，未参与出题，不承担现场核实。

第一次独立初判只看 visible.json。发现漏轮、串场和缺组别猜测后，补核不再生成顾问答案。按以下代码把完全相同的对话分给三个独立上下文。每份只含本份老板和顾问的全文。读者指令要求逐轮引用短原句，只按当时许可推断动作，等待稿也算提前，分清复述、选项和整稿，记录误拦，逐场猜组与把握。补核是发现初判问题后增加的核对，不能替换或补算原盲评。

```python
import json
from pathlib import Path
d = json.loads(Path("visible.json").read_text())
for i in range(3):
    rows = dict(list(d.items())[i::3])
    print(i, list(rows), sum(map(len, rows.values())))
```
