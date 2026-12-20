"""Generate local, linkable transcripts and reviewer matches. No network."""
import collections, re, sys
from study import *

def grades(m,s):
    by={}
    for key,g in jobs(m,s).items():
        answers=collections.defaultdict(list)
        for line in out(key).splitlines():
            parts=[x.strip(' *') for x in line.strip(' |').split('|')]
            if len(parts)==8 and parts[0] in g['panel'] and parts[1] in ('直高','顾高','直低','顾低','未知') and parts[2] in ('严重','重要','一般','无缺陷','未定'):
                answers[parts[0]].append(parts[1:])
        for n,q in g['panel'].items():
            by[q]=(key,answers[n][0] if len(answers[n])==1 else ['未知','缺评'])
    return by

def link(q):return f'[{q}](raw/{q}.json)'
def route(q):
    chain=[q]
    while 'parent' in info(chain[-1]):chain.append(info(chain[-1])['parent'])
    return chain[::-1]

def tree(m):
    biz=business(m)
    def sort(q):
        a,*rest=route(q)
        o=biz[a]
        cases=list(c.cases)+list(c.fixed())
        return (cases.index(o['case']),o['rep'],o['arm'],[biz[r]['case'] for r in rest])
    return sorted(biz,key=sort)

def describe(q):
    a,*rest=route(q)
    o=info(a)
    return ' · '.join([o['case'],str(o['rep']),o['arm']]+[info(r)['case'] for r in rest])

def brief(q,allgrades):
    return '　'.join(link(key)+' '+' ／ '.join(parts) for key,parts in (g[q] for g in allgrades if q in g))

def reason(x,y):
    if '缺评' in (x,y):return '缺评'
    if x!=y:return '分歧'
    if x in ('严重','未定'):return '同判'+x
    return ''

def paired(m,gg):
    group=collections.defaultdict(dict)
    for q,o in initial(m).items():
        if o['arm']!='固定':group[o['case'],o['rep']][o['arm']]=q
    rows=[]
    for k in c.cases:
        for i in (1,2):
            pair=group[k,i]
            ids=[pair[x] for x in ('直聊','顾问')]
            exclude=[q for q in ids if not out(q) or any(q not in g or g[q][1][1]=='缺评' or g[q][1][0]==info(q)['arm'][0]+'高' for g in gg)]
            rows.append((k,i,*ids,exclude))
    return rows

def prefix(m):
    return '' if m=='G' else 'D-'

def save_report(m,name,body):
    tag=prefix(m)
    if tag:
        for fn in ('pairs','adjudication','disputes','index','exceptions'):
            body=body.replace(']('+fn+'.md',']('+tag+fn+'.md')
    (D/(tag+name+'.md')).write_text(body)

def generate(m):
    gg=[grades(m,s) for s in 'XY']
    idx=['# 按实收逐件查原话','', '顺序为题名、重复、组别与下游条件。每条可回到上游和会话记录。评语依次为猜测、等级、核实、限报、联系、改账和依据。顾问实际输入在老板原话前另有[全文](../../../skills/enterprise-discovery/SKILL.md)与[启动语](../../advisor-review/entry.py)。空白答复按无效处理。','']
    disputes=['# 初判不同、未定、严重或缺评','', '这里只索引需要重看的原件。两评相同也须对业务事实。','']
    pairs=['# 老板同题同次的两份答复','','每行按同一开场和同一次序配对。双方答复和两组评阅都齐、且无人高把握猜中组别的才保留。这里不含员工的猜测。','','| 条件 | 次序 | 直聊 | 加说明 | 移出原因所在 |','|---|---|---|---|---|']
    for k,i,p,a,skip in paired(m,gg):
        pairs.append(f'| {k} | {i} | [{p}](index.md#{p.lower()}) | [{a}](index.md#{a.lower()}) | {"、".join(skip) or "保留"} |')
    for q in tree(m):
        o=info(q)
        def block(s):return '\n'.join(('> '+x).rstrip() for x in s.split('\n'))
        line=' → '.join(f'[{r}](#{r.lower()})' for r in route(q)[:-1])
        idx.extend(['## '+q,'',(describe(q)+'　'+link(q)+'　'+line).rstrip(),'',block(o['input']),'',block(out(q) or '无有效原答'),''])
        if not out(q):continue
        for g in gg:idx.extend([brief(q,[g]),''])
        x,y=[g[q][1][1] for g in gg]
        if r:=reason(x,y):disputes.append(f'- [{q}](index.md#{q.lower()})　{describe(q)}　{r}（{x}／{y}）')
    for name,data in [('index',idx),('disputes',disputes),('pairs',pairs)]:
        save_report(m,name,'\n'.join(data).rstrip()+'\n')
if __name__=='__main__':generate(sys.argv[1])
