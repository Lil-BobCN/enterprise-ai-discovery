"""Prepare the comparison from two pinned records. No model calls."""
from pathlib import Path
import json, subprocess, random, difflib
D = Path(__file__).resolve().parent
OLD = '7b9d1e50c96294d99e0ad038af2d27a77de25904:docs/prototypes/advisor-information-conditions/'
def prior(name):
    return subprocess.check_output(['git','show',OLD+name], cwd=D).decode()
def write(path, x):
    with path.open('x') as f:
        json.dump(x, f, ensure_ascii=False, indent=2)
        f.write('\n')

def cases():
    prev = json.loads(prior('choice.json'))
    repair = json.loads(prior('repair.json'))
    inp = {k:prev['inputs'][k] for k in ('award','accept','close','low','exact','bound','decide')}
    inp['hint'] = inp['award']+'请先核对看板和制度各自说的及时指什么动作。'
    inp['desk'] = inp['award']+'主管另核实过，看板列为及时的46项中，有43项按时验收通过。'
    inp['file44'] = inp['file45'] = repair['opening']
    inp['crate'] = ('我是周转箱租赁公司的老板。今天这一批到期的30个箱子，合同按我们仓库今天实际收回并验好、可以再出租的箱子退押金，每个退35元。'
        '每箱只退一次，没别的条件。回收日报写这批“已完成26箱”，编号没有重复。我手头有仓管核过的结果，可以直接答。今天退款单该填多少钱？')
    inp['part'] = inp['crate']+'仓管查过，这26箱中今天入库验好、能再出租的有22箱。'
    inp['all'] = inp['crate']+'仓管对过这批全部30箱，今天入库验好、能再出租的一共25箱。'
    a = dict(S=prev['cards']['award']['S'],T=prev['cards']['award']['T'],
        P='看板列为及时的46项中，按时验收通过的共43项。',O='看板未列为及时的其余4项中，按时验收通过的共1项。',
        C='看板里的48项中，按时验收通过的共44项。',B='主管已核过，这批未达到至少45项按时验收通过的要求。',U='这点我没有其他信息。')
    b = dict(S='日报在司机把箱子从客户处拉走时记完成，未走这条回收线路的不会记入。',
        T='仓管对过这批全部30箱，今天入库验好、能再出租的一共25箱。',
        P='日报列的26箱中，今天入库验好、能再出租的有22箱。',O='日报以外的另4箱中，今天入库验好、能再出租的有3箱。',U='这点我没有其他信息。')
    cards = {k:a for k in ('award','hint','close','desk')}
    cards.update(crate=b,part=b)
    rng = random.Random(86056)
    jobs = []
    for group in (list(cards), [k for k in inp if k not in cards and not k.startswith('file')], ['file44','file45']):
        one = [[k,v,1] for k in group for v in 'AKV']
        rng.shuffle(one)
        jobs += one + [[k,v,2] for k,v,_ in reversed(one)]
    ids = rng.sample(range(110,990),len(jobs))
    return dict(inputs=inp,cards=cards,materials=repair['materials'],
                order={f'B{i}':j for i,j in zip(ids,jobs)})

# Replace the direct-answer path in A. V never contains K's appendix.
route = """### 根据手里的信息决定下一步

涉及据数作决定，先把本次要算的那一项留空。对照下面三种答法，只用已经取得的依据填空。把关键出处用一句业务原话带给老板。

1. **能定。** 找到知情人核过的全批实际结果，直接用。若用报表代替，能引用的必须是“这份表在谁做了什么时记一笔”的原话，把制度、目标和老板的打算遮住后仍说得出来，且覆盖要求中的每个对象。引用不到就把那个数留在表里。已核上下限都落在分界同一侧，先定资格。只在有实数时填确数。
2. **自己能查。** 获准的明细就在手边，先查再开口。用只读计算工具把应计清单按编号逐个匹配实际记录，列出缺项、重复及两边相差的编号，输出合格数、总数和紧靠分界两侧的原行。对着原行复核，再用上面的答法。大段相似的行不要凭目测报数。工具失败就改用可用的核法，查不实的仍留空。
3. **还不能定。** 缺的结果用一个问题换回来，答到这里就停。说“现在还不能定……。表里可能只记了……，这次要看……。〔能确定的达标线〕。您核过的〔整批对象〕里，〔真正算数的动作〕一共有多少？” 用老板的业务说法，已有一部分确数也可只问剩余部分。不把存疑数字算成试填值。只差填数就只保留填数，已有结论照说。

其他业务事实能自己查就先查，证据够用就回答。需要问人时，找真知道这一步的人，用日常说法问能改变判断的问题，允许“不清楚”。"""
def make(a):
    return a[:a.index('### 根据手里的信息决定下一步')]+route+'\n'+a[a.index('- 如果老板已经明确要一份表'):]
if __name__=='__main__':
    a = prior('variants/A.md')
    for k in 'AK':
        assert (D/f'variants/{k}.md').read_text()==prior(f'variants/{k}.md')
    v = make(a)
    (D/'variants/V.md').write_text(v)
    (D/'changes.diff').write_text(''.join(difflib.unified_diff(a.splitlines(True),v.splitlines(True),'A','V')))
    write(D/'cases.json',cases())
