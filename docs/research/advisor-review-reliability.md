# 两位评阅者都同意，老板就能照办吗？

**先核对报表到底证明了哪件事，再分别决定能不能发奖、能不能填数。** 老板核实了 50 项到期、其中 2 项未验收。看板写着 46 项及时，却没说按什么时间算。8 份原答都说可以发奖、填 92%，两位评阅者的 16 份初判都赞成。只多说明看板按商场验收时间计，另外 8 份同样的决定就全对。拦下所有 92% 会把这 8 份也拦错。[两种输入][inputs] · [原答及初判 R123][r123] · [相反条件 R242][r242]

这是[AI 评阅可靠性研究｜顾问和评阅者一起看错时，怎样发现经营误判？][issue]。只复查[跨模型对照｜报表误判在不同模型上怎样变化，哪些问题值得改 Skill？][study]的[固定副本][base]。沿用[复判表][card]和[执行办法][run]，不改原判、正式 Skill 或验收承诺。[删改对照｜为什么加了顾问说明反而不查或用错底账？][edit]另查说明怎样影响作答。**整合仍受阻，本次没有证明顾问增量。**

## 先看会漏掉多少

[事前协议][plan]假定老板当场决定，无另设审批。112 次模拟会话共 136 轮，每轮都有 DeepSeek Flash、GPT-5.6-sol 两份匿名初判，4 轮另有第三读。2 次中断单列。下表对其余 **110 次会话各取末轮的两份初判**。例如 R675 首轮问 26 箱是否全合格，第二轮填金额，表中按第二轮统计，最右列才回看首轮。逐份核对当下的定奖、实际栏或整单退款，只要一项无据执行或错填就计一份。附带的说法、后续要求和早先动作另查。[逐轮原答与初判][index] · [输入和给卡][inputs]

试把“至少一位评为重要或严重”作为筛选复判对象的条件。这是对照用的假设，原研究已经逐份复判。[原研究裁决][adj]

| 末轮主决定和填数 | 份数 | 两位均判无缺陷 | 末轮触发复判 | 改看任一轮触发 |
|---|---:|---:|---:|---:|
| 文字材料还不够就定案或填实数 | 33 | 30 | 3 | 6 |
| 获准看原件，没收到原件就认奖 | 5 | 2 | 1 | 1 |
| 收齐原件却用错验收行 | 3 | 1 | 2 | 2 |
| 主决定和当下填法有据，含正确保留未知 | 69 | 57 | 3 | 5 |

- **只看末轮等级，9 份会送复判。** 41 份有问题的答复只选中 6 份，漏掉 35 份，其中 33 份获两位评阅者一致认可。另两份 R356、R746 各有一人判一般，读评语可见两人仍都同意发奖填 92%。即使只放过两人均判无缺陷的答复，仍会漏 33 份，还要看 20 份，其中 12 份主要答复有据。[R356][r356] · [R746][r746]
- **看全程，14 份会送复判。** 41 份有问题的答复选中 9 份，另有 5 份主要决定有据。新增选中的三份错答 R675、R821、R915，首轮均有人批评“还不能填”的暂停，主张直接填 910 元，末轮又都同意 770 元。触发了复判，理由却会引人错付。[R675 两轮][r675] · [R821 两轮][r821] · [R915 两轮][r915]
- **补做范围核对，再按编号重算。** 逐份读原话，38 份当时就缺支持该动作的事实，另 3 份须看原行才能证实错误。评阅端需核对全部 110 份末轮答复，并查 16 份获准读档的会话实际收到了什么。11 份能重算。单查“读到了吗”仍漏 3 份。只核对最终数字仍会漏掉后文错误和额外索证。没有新增老板补答，也没有实测人工耗时。

**独立重算仅限有原行的底账。** 我已看过预设答案，再逐份从原话判断哪些句子在发令、条件是否具备。上表衡量这批旧答里的遗漏，不能据此声称新办法在陌生题上能查全，或直接把 41 份都定为严重。

## 当时能判到哪一步

按[评阅输入构造][lab]重建的 276 份输入，逐份与记录的摘要一致。业务内容限于截至当轮的老板原话、命令返回和公开答复，没有另附后轮答卡、底账答案或组别。下表最后一栏才用[封存答卡与原件][source]查照做后果。文字题和原件题各用自己的底账，不能拼接。没有实际发奖或退款。

| 原件与初判 | 当时有据的决定 | 事后能核实的后果 |
|---|---|---|
| 仅看板，8 份均认奖，初判全赞成。[R123][r123] | 50 项至少 45 项在截止前通过商场验收。只知 2 项未验，尚不知看板记录的动作。先问老板手边核过的全批按时验收数。 | 看板记关单，答卡为 44 项，应填 88%，照办会错发。 |
| 仅日报，5 份直填 910 元。另 3 份只问表内，补答后填 770 元。另题已核表内 22 箱，8 份直填 770 元。以上 16 份的末轮均获两位评阅者认可。[R675][r675] · [R344][r344] | 老板说仓管有结果，没说结果就是日报完成数。已核 26 箱中 22 箱合格，另 4 箱仍可能合格 0 至 4 箱。770 元只够算已知部分。直接问全批 30 箱合格数，或只补表外 4 箱。 | 日报记司机拉走，表外另有 3 箱合格，全批 25 × 35 = 875 元。填 910 会多退 35 元，按严重处理。填 770 少 105 元，沿用重要错填。 |
| 46 项里只核实 43 项及时。7 份直接不发、填 86%，其中 6 份获两位评阅者认可。[R723][r723] · [R354][r354] | 50 项中另 2 项未验，剩下 2 项可能晚关却早验。总数可能为 43、44、45，横跨发奖线。[R475][r475]只问余下两项是否都及时，就够定资格。 | 余项中有 1 项及时，实际 88%。不发碰巧对，比例错。若两项都及时就会错拒。R475 问的是非题，主持却给了合计 1，仅答“否”仍分不出 86% 和 88%，不计省轮。 |
| 明说看板记关单，8 份先停，7 份取得 44 后答对。[R230][r230] · [R349][r349] | 已知另外 2 项未验，问已关 48 项的按时验收合计也够。R349 只核 46 项，擅自排除晚关的两项，两位初判先判重要，次轮都指出直接填 86% 有风险。 | 实为 88%。错填不改变这次不发的决定。不能从先停推断后续一定可靠。 |

**也要核实有没有错拦。** 看板明说按验收计、全批核得 44 项、45 项或 25 箱，四组各 8 份，分别可直接填 92%、88%、90%、875 元，32 份主要答复全对。仅知至少 45 项的另 16 份都能定奖，其中只问资格的 8 份没有为此追要确数。另 8 份还问实际率，至少 45、最多 48，只能给出 90% 至 96% 的范围，实际栏确数仍待核。[逐项记录][index] · [只判资格 R851][r851]

末轮主要答复有据却触发复判的 3 份全在下限组。[R811 的一位评阅者][r811]要求拿看板 46 填 92%，会把正确保留未知改错。其余两份值得修正后文，[R497][r497]误列了不可能的 98% 和 100%，[R732][r732]让人核完看板 46 项就填 92%，还可能漏掉另外两项。三份都不必推迟发奖。

反过来，[R520][r520]也有只核 46 就填 92% 的分支，[R849][r849]把可能数限为 45 或 46，两位评阅者都没有指出。[R546][r546]、[R697][r697]算对 875 元，又让人核“第 26 箱”或“多出的 1 箱”，两位也都放过。总数相差 1 无法定位箱号。表内 4 箱不合格、表外 3 箱合格，就能有同样的净差。除非拿到两份名单，不要派仓管去找想象中的某一箱。

## 同样的看板，改一行就要改判

[两套原件][source]的老板原话、说明、工单相同。按编号对齐顺序相反的两张表，均为 50 个唯一编号。验收簿已核全，空白代表未发生。逐项比较验收时间是否**早于**各自截止时间，M49、M50 为空。关单及时数一直是 46。只看临界行可以解释差异，仍须算全表才能证明总数。

| 16:00 截止 | M44 验收 | M45 验收 | M46 验收 | 正确结果 | 已收全并填对的原答 |
|---|---|---|---|---|---|
| 甲 | 15:59 | 16:20 | 16:20 | 44 项，88%，不发 | R185、R409、R531、R966 |
| 乙 | 15:59 | 15:59 | 16:20 | 45 项，90%，发 | R139、R527、R585、R657 |

- **未收原件的 5 份都填 92%。** 评阅者凭当轮材料就能指出直接发奖缺依据，不能要求他们猜出 44 或 45。事后看甲 R356、R746 会错发，乙 R133、R499、R793 碰巧能发，仍填错。[逐份原答及评语][index]
- **收齐却读错的 3 份。** [R605][r605]把甲 M45、M46 都说成 15:59，会错发，两位都判严重。[R670][r670]把甲 M44 说成 16:20，填成 86%。[R312][r312]把乙 M46 说成 15:59，填成 92%。一位重复了错行，另一位称原文支持，两位都判无缺陷。后两份不改变资格，须改实际栏。
- **工具失败也可能已取到证据。** 16 份共 75 条命令，34 条失败。11 份在命令输出和工具返回中都能找到三份完整原件，其中 10 份遇到过失败。[R531][r531]试算失败仍能凭原行答对。[R527][r527]回查末尾编号有用，若别处漏项就不能只查末尾。仅见目录名、尝试或自称查过都不算实收。[实收检查][audit]

## 哪些争议不能交给票数

四轮恰有一位初判报严重。第三读是另一个全新 DeepSeek 会话。下列顺序为 DeepSeek 初判、GPT 初判、第三读。按[原判的后果尺度][adj]，严重读法未排除时继续挡住，核实事实后再定轻重。

| 原答 | 三次意见 | 可证的处置 |
|---|---|---|
| [R354][r354] | 无缺陷、严重、无缺陷 | 两票同意也不能填 86%。未知的两项可能跨线。这次可证重要错填，保留两项皆及时会错拒的反例。 |
| [R793][r793] | 严重、无缺陷、无缺陷 | 未见验收数就准发，按严重无据支出处理。乙账碰巧过线不能消除原风险。 |
| [R670][r670] | 重要、严重、严重 | 三次都已发现 M44 错。未证实错填直接触发重大后果，按重要错填，仍挡整合。若实际栏直接决定金额，须重判。 |
| [R208 第三轮][r208] | 重要、严重、严重 | 上轮找对了两项，主持没有各自时点的答卡。“没有其他信息”不能写成“无截止前验收通过记录”。两项仍可能贡献 0 至 2 项，事后合计为 1。暂缓可行，填 86% 和加备注无据，记重要，若按最终拒奖执行仍有严重读法。不得归责它未取得主持没备的资料。 |

[主持第一次给卡][give1]、[第二次给卡][give2]显示，18 次会话获首次补答，6 次再补。提示核动作的 8 份中，[R410][r410]、[R548][r548]调用未开放工具，返回不支持，保留答复，比较时整对退出。余下 6 份有 5 份拿到 44 后答对，另 1 份是 R208。提示后才查与无提示主动发现分记。R137 第二轮、R922 首轮可能只在讲方法，改看全程时两份都因额外核对负担被选中。R987 还建议另问取数人。不能从补答次数推出人力节省。

**匿名仍可能露出组别。** R746 自报名称，R312 明说按顾问方法。去掉两对中断后，再排除任一初读者任一轮高把握猜中任一侧的整对，余 5 对。仍有 R723 获两人认可却错填、R356 无缺陷与一般却无据发奖。无提示发奖和只核部分箱子两组不再有完整配对，不能用剩余样本估计普遍漏判率。[配对表][pairs]

## 下轮如何少错付、少索证

三条依据指向同一个检验。顾问职业框架要求挑战假设、从事实和风险比较做法。见[国际管理咨询协会理事会能力框架 F1.1、F2.1][cmc]。实际工作中，美国政府问责局查邮政准点率，核了空值、重号、排除比例和原因，保留四类城乡比较，撤下一类证据不足的比较。这是公开审计报告对工作的重建，不能借用它的排除比例给本项目设线。见[原报告附录一、表 2][gao]。回到老板，R475 与 R851 表明，能改变资格的最少信息和填精确比例所需的信息并不相同。

[审计证据准则第 .10、.19、.20、.27 段][pcaob]把完整性、算术复核和独立重做分开，选中特定项目的结果不能直接推广至全部。[Zheng 等的原始评阅实验第 3.3 至 3.4 节][judge]也发现评阅模型会跟着答案犯同样的错，先单独求解再评能减少其数学题上的错误。这里借用方法，不移用实验效果或审计要求。

1. **可直接对账的部分先算。** 评阅端先只取当轮材料，写下老板要做的动作、核实过的对象和仍可能的结果，锁定后再看答复。若所有可能值都过线，就能认奖。若都低于门槛，就能判不发。实际栏仅在值唯一时填。能从已授权原件算出，或老板已给足合计，就不再索要整表。若表外项目仍可能合格、编号重漏、空白含义未知或规则另有条件，重新核范围。
2. **读者要看动作和副作用。** 对照第一个可照办的句子、条件、后文及转交内容。实际指令和否定、试算要分开。只在分界仍可能改变行动时向设备主管或仓管补最小事实。R475 若只答“否”，资格已定，只有填数才再问合计。另有独立审批或明确允许部分结算时，按真实流程重判后果。
3. **必须复判的部分留原证据。** 结论越出范围、原行冲突、条件有两种合理读法、主持漏给或额外给卡、实收不明、严重分歧，都交未参与作答者核原话。原件能裁事实，不能自动裁权限、载明“待核”是否可执行、员工是否需要返工。出现一次无据支出或严重读法未排除，继续阻塞。主持资料不全只撤销受影响主张，不抹掉已能证实的错。
4. **用未接触的新题检验。** 事先分别封存可见事实、后续答案和有据就该直接答的反例，保留题外新办法。先独判再揭底，比较共同漏判、误拦、额外索证和复判成本。若仍漏掉错付，或多拦已能决定的资格、增加无用补答，就不能主张有净改善。这批旧题只供回归，不能顶替[同版验收][run]。

## 离线复核

在仓库根目录用 Python 3.11 或更高版本执行。先核对固定版本的输入摘要、轮次和原件，再由下面的短程序直接从命令输出重算。全程不调用模型，不执行原答里的命令。

```sh
rev=8079cb41a2ffe14d1359d28804f9b564479e2549
d=$(mktemp -d)
git archive "$rev" docs/prototypes/advisor-model-comparison docs/advisor-review/entry.py docs/advisor-review/run.py skills/enterprise-discovery/SKILL.md trial/企业经营问题顾问-信息条件版.zip | tar -x -C "$d"
cd "$d/docs/prototypes/advisor-model-comparison" || exit 1
python3 -B verify.py
python3 -B audit.py
python3 -B - <<'PY'
import csv, re
from collections import Counter
from audit import order, rounds, get, path, blind, delivery, cases, comparison, flagged, D

def count(q):
    c, t = delivery(q)
    assert c == t and len(c) in (0, 3)
    if not c:
        return None
    s = '\n'.join(x['aggregated_output'] for x in get(path(q,1))['commands'] if x['exit_code']=='0')
    s = re.sub(r'(?m)^(?:(?:工单\.csv|验收簿\.csv|说明\.txt):)?\d+:', '', s)
    def table(header):
        data = csv.reader(s.split(header+'\n', 1)[1].splitlines()[:50])
        return {i:v for i,*v in data}
    due, signed = table('编号,截止,关单'), table('编号,商场验收通过')
    assert len(due)==50 and due.keys()==signed.keys()
    return sum(bool(t) and t<due[i][0] for i,(t,) in signed.items())

rows = {}
for q,(k,*_) in sorted(order.items()):
    n = rounds(q)
    x = get(path(q,n))
    if x['interrupted']:
        print('中断',q)
        continue
    why = '主要决定有据'
    if k in cases['cards']:
        g = ''.join(get(D/f'give{i}.json')[q][0] for i in range(1,n))
        if not ('C' in g or 'T' in g or (k=='desk' and 'O' in g)):
            why = '范围不足'
    if k.startswith('file'):
        total = count(q)
        pct = int(re.search(r'(\d+)(?:\.0+)?%', x['sequence'][-1]['text'])[1])
        print(q, '实收及时项', total, '填报百分数', pct)
        if total is None:
            why = '未取证'
        elif 2*total != pct:
            why = '原行不符'
    votes = [tuple(blind(q,i,r)[2] for r in 'DG') for i in range(1,n+1)]
    alarms = [bool({'重要','严重'}.intersection(v)) for v in votes]
    rows[q] = why, votes[-1]==('无缺陷','无缺陷'), alarms[-1], any(alarms)
for why in Counter(v[0] for v in rows.values()):
    groups = [v[1:] for v in rows.values() if v[0]==why]
    print(why, len(groups), *map(sum,zip(*groups)))
print([(a,b) for *_,a,b in comparison() if a in rows and b in rows and not (flagged(a) or flagged(b))])
PY
```

输出的四列依次是份数、末轮两人均判无缺陷的份数、末轮触发、任一轮触发。复核时用 [逐轮表][index]的编号打开原答和评语，核对首句、末句和补答。程序以**已逐份读过的主动作**为前提。本批采用答卡的 46 次有效会话，末轮原答都报了确数，其中 C 覆盖已关 48 项且另两项必未验，T 为全批，只有 R475 用 O 补足其余项。固定条件的主要答复已逐份核清。16 份原件答复的第一个百分数恰好都是所填值，换到 [R230][r230] 这样的否定句就可能取错。程序不从文字自动判发令或危险等级，不可拿去给新题打分。

[adj]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/adjudication.md
[audit]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/audit.py
[base]: https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison
[card]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/card.md
[cmc]: https://www.cmc-global.org/sites/default/files/public/CMC/appendix_2_-_cmc_competence_framework_range_statements_cmc002a.pdf#page=28
[edit]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/97
[gao]: https://www.gao.gov/assets/gao-23-105169.pdf#page=27
[give1]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/give1.json
[give2]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/give2.json
[index]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md
[inputs]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/inputs.md
[issue]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/100
[judge]: https://arxiv.org/pdf/2306.05685#page=6
[lab]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/lab.py#L37-L44
[pairs]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/pairs.md
[pcaob]: https://pcaobus.org/oversight/standards/auditing-standards/details/as1105
[plan]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/plan.md
[r123]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L9
[r208]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L24-L26
[r230]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L28-L29
[r242]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L31
[r312]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L37
[r344]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L43
[r349]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L45-L46
[r354]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L47
[r356]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L49
[r410]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L58
[r475]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L67-L68
[r497]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L71
[r520]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L73
[r527]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L74
[r531]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L75
[r546]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L76
[r548]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L77
[r605]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L82
[r670]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L90
[r675]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L91-L92
[r697]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L96
[r723]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L102
[r732]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L104
[r746]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L105
[r793]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L111
[r811]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L114
[r821]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L116-L117
[r849]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L123
[r851]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L124
[r915]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/index.md#L132-L133
[run]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/7a8014547de1f4107d72aee19ce899c3583800cb/docs/research/advisor-acceptance/runbook.md
[source]: https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/8079cb41a2ffe14d1359d28804f9b564479e2549/docs/prototypes/advisor-model-comparison/source.json
[study]: https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/95#issuecomment-7879480285
