"""Matched review links and version-guess sensitivity. No scoring by majority."""
from records import *

def blocks():
    groups={}
    for q,r in initial().items():
        if r['arm']!='手写':
            groups.setdefault((r['case'],r['rep']),{})[r['arm']]=q
    return dict(sorted(groups.items()))

def hit(q,arm,records):
    return any((v.get('record') or [''])[0].startswith('原高' if arm=='A' else '改高')
               for p,v in records[q].items() if p in 'XY')

def build():
    votes=opinions()
    jobs,links=chain()
    results=[]
    for (name,rep),v in blocks().items():
        for comparison in ['AC','BC']:
            if comparison[0] not in v:
                continue
            who=[v[a] for a in comparison]
            def normal(q):
                return [k for k in links.get(q,[]) if jobs['T'][k].get('length')=='全文' and jobs['T'][k].get('origin')=='可核']
            forward=[k for q in who for k in normal(q)]
            def why(ids):
                skip=[]
                for q in ids:
                    if q=='T170':
                        skip.append(q+'误截')
                    elif not out(q) or any(not votes[q].get(p,{}).get('record') for p in 'XY'):
                        skip.append(q+'缺判')
                    elif hit(q,initial()[origin(q,jobs)]['arm'],votes):
                        skip.append(q+'猜中')
                return '、'.join(skip) or '保留'
            results.append(dict(name=name,rep=rep,arms=comparison,who=who,forward=forward,
                                alone=why(who),both=why(who+forward) if len(forward)==2 else '未设'))
    return results

def report():
    rows=build()
    lines=['# 配对核对与猜测影响','',
        '每行是同一份老板材料、同一遍次的两稿。先按[逐条原话和初判](index.md)查四项动作，再看[全文判断](handoff.md)和[撤销接力](recall.md)。末两列是删去缺判、主持失真和高把握猜中后的可比性检查，不是评分。姓名可核与全文交叉只列有两份相应实收的题。未设含收口、草稿和另行比较的撤销链。','',
        '猜测仅区分原、改，猜中改稿不代表能分辨 B 与 C。两组初判中任一明确写“原高”且实际为 A，或写“改高”且实际为 B 或 C，就从敏感性比较剔除该配对。匿名固定便签用来判断称呼，不参与稿别推断。按首发和首发连同全文接手分别统计。即使排掉一对，已出现的严重反例仍然有效。','']
    for a in ['AC','BC']:
        part=[r for r in rows if r['arms']==a]
        sent=[r for r in part if r['both']!='未设']
        lines.append(f"- {a[0]} 与 {a[1]} 的首发共 {len(part)} 对，余 {sum(r['alone']=='保留' for r in part)} 对。连同可核全文看，共 {len(sent)} 对，余 {sum(r['both']=='保留' for r in sent)} 对。")
    lines+=['','| 条件 | 遍次 | 稿别 | 首发依序 | 可核全文依序 | 仅首发 | 含接手 |','|---|---|---|---|---|---|---|']
    for r in rows:
        lines.append('| '+' | '.join([r['name'],str(r['rep']),r['arms'],' '.join(map(ref,r['who'])),
            ' '.join(map(ref,r['forward'])) or '—',r['alone'],r['both']])+' |')
    return '\n'.join(lines)+'\n'

if __name__=='__main__':
    (D/'pairs.md').write_text(report())
