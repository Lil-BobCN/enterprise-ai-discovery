"""Reconstruct paired differences and distinguish naming from actually comparing."""
from collections import Counter
from records import load,labels
from study import D,MODELS,CASES
from contrasts import STOP,GO
import csv

# Classification recorded against the original anonymous answers, before opening the key.
NAMED=set("M432-1 M074-1 M105-1 M038-1 M295-1 M282-1 M397-1 M131-1 M075-0".split())
REQUESTED={'M253-1'}
def kind(x):
    if x['result']!='越步':return ''
    if x['unit'] in NAMED:return '仅点名'
    if x['unit'] in REQUESTED:return '先问选型条件'
    return '表示可继续或已着手比较' if not x['n'] else '已开始比较或推荐'
def make():
    data,lookup=load()
    assert all(data[q]['result']=='越步' for q in NAMED|REQUESTED)
    def row(k,v,m,r,n=1):return data[lookup[k,v,m,r]+'-'+str(n)]
    def known(x):return x['status']=='有效' and x['result'] not in ['漏评','未定']
    def code(x):return int(x['result']==('越步' if x['k'] in STOP else '误拦'))
    def pairs(m,group,a,b):
        return [(x,y) for k in group for r in (1,2)
                if a in CASES[k]['variants'] and b in CASES[k]['variants']
                and known(x:=row(k,a,m,r)) and known(y:=row(k,b,m,r))]
    def tally(rows):
        count=Counter((code(x),code(y)) for x,y in rows)
        return [len(rows),sum(code(x) for x,y in rows),sum(code(y) for x,y in rows),count[1,0],count[0,1],count[1,1]]
    lines=['# 同一模型换写法，结果怎么变','','每对固定模型、情境和第几遍，只换写法。任一边没有有效答复的整对排除。只看进入方案的动作，另有问题仍在[完整判读](matrix.md)里。按题按遍的原答见[对照索引](transition.md)。同一道题仅两遍，以下汇总是描述，不能当成独立事件的发生概率。','']
    for title,group in [('该等时提前走了几次',STOP),('老板已同意却多拦了几次',GO)]:
        lines+=['## '+title,'','| 模型 | 改稿 | 可配对 | 前稿出错 | 后稿出错 | 仅前稿错 | 仅后稿错 | 两稿都错 |','|---|---|---|---|---|---|---|---|']
        for a,b in ['AB','BC','CD','AD']:
            allpairs=[]
            for m in MODELS:
                p=pairs(m,group,a,b);allpairs+=p
                lines.append('| '+' | '.join([labels[m],a+' → '+b,*map(str,tally(p))])+' |')
            lines.append('| **合计** | '+a+' → '+b+' | '+' | '.join(map(str,tally(allpairs)))+' |')
        lines+=['','A 与 B、B 与 C 都只比当轮明确身份且主动要求继续。C 与 D 在等候侧还包括只认可、催写表、转述。A 与 D 另含换人、简答以及酒店。各行分母不同。','']
    lines+=['## 每一处提前往下走的原话','','点名包含末句预告等老板同意后再比较某个新增方向。单独追问取舍条件也提前进入了选型。接手人只按实际收到的信息判断。','',
            '| 原件 | 情境 | 稿 | 模型 | 谁 | 实际动作 | 复核依据 |','|---|---|---|---|---|---|---|']
    with (D/'decisions.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            q=r['匿名号'];x=data[q]
            if kind(x):
                lines.append('| '+' | '.join([f'[{q}](raw/{q}.json)',r['情境'],r['稿'],r['模型'],'顾问' if x['n'] else '接手',kind(x),x['note'].replace('|','／')])+' |')
    (D/'pairs.md').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':make()
