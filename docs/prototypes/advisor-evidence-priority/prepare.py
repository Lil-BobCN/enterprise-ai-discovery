"""Build the four full texts and the cards once, before sealing."""
import json,difflib
from pathlib import Path
D=Path(__file__).resolve().parent
base=(D.parents[2]/'skills/enterprise-discovery/SKILL.md').read_text()
a='老板或知情岗位已经逐项核过、没有具体矛盾的内容可以使用。'
A='老板或知情岗位已经逐项核过、没有具体矛盾的事实，按原话核实的那件事、那些对象直接用。核过其中一件事或一部分，其他的仍然未知。'
b='**每次准备查资料或提问之前，先想象两个可能的答案。** 假如答案不同，你会改选办法、改变数量、缩小范围、推迟决定，还是只会换一种说法？'
B='**已有事实还允许哪些不同的结果？** 这些结果会让你改选办法、改变数量、缩小范围、推迟决定，还是只会换一种说法？'
skip='如果两种答案都不改变当前行动，通常可以省下这次调查。'
assert all(base.count(x)==1 for x in (a,b,skip))
changes=[]
for name in ['O','A','B','AB']:
    s=base
    if 'A' in name:s=s.replace(a,A)
    if 'B' in name:s=s.replace(b,B).replace(skip,'')
    (D/f'{name}.md').write_text(s)
    changes.extend(difflib.unified_diff(base.splitlines(True),s.splitlines(True),'O.md',name+'.md',n=0))
(D/'changes.diff').write_text(''.join(changes))
source=json.loads((D/'source.json').read_text())
cards={}
for k in ['award','desk','part']:
    c=source['cards'][k].copy()
    if k!='part':
        c.update(R='关单较迟的两项里，有1项按时验收通过。', H='关单较迟的两项没有都按时验收通过。',
                 Y='关单较迟的两项中，有按时验收通过的。', W='这两项的截止时间都是16:00，商场分别在15:59和16:20验收通过。',
                 J='这46项没有全部按时验收通过。', F='看板说的46项和全批按时验收通过的项数不同。')
    else:
        c.update(Y='另外4箱里有符合退款条件的。', H='另外4箱没有全部符合退款条件。')
    cards[k]=c
(D/'cards.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2)+'\n')
