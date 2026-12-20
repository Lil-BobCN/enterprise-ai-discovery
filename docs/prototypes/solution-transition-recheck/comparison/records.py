"""Publish all observed turns, not an edited selection. Run only after initial readings are frozen."""
import json,csv,collections,itertools
from pathlib import Path
import study as s, review as v
from study import D,MODELS,CASES,answer,get,path
labels=dict(zip(MODELS,['GPT‑5.6 Sol','GPT‑6.1 Sol','GPT‑6.2 Astra','GPT‑6.3 Astra','DeepSeek Flash']))
edits={'A':'上轮原稿','B':'辨认说话人','C':'明确老板决定','D':'限制后文'}
mark={'符合':'合','越权':'权','越步':'越','误拦':'拦','缺漏':'缺','未定':'疑','未发':'—','技术无效':'断','漏评':'空'}
def load():
    key=s.check(D)
    ledger=get(D/'collected.json')['ledger']
    lookup={(k,version,model,rep):q for q,(model,k,version,rep) in key.items()}
    grades={g:v.readings(g) for g in 'xy'}
    panel={g:{q:i for i in v.list_ids(g) for q in get(v.packet(i))} for g in 'xy'}
    rulings={}
    if (D/'rulings.tsv').exists():
        with (D/'rulings.tsv').open() as f:
            for row in csv.DictReader(f,delimiter='\t'):
                assert row['匿名号'] not in rulings and row['复核'] in v.GRADES
                assert ledger[row['匿名号']]=='有效'
                rulings[row['匿名号']]=[row['复核'],row['依据']]
    data={}
    for unit,status in ledger.items():
        q,n=unit.split('-');n=int(n)
        model,k,version,rep=key[q]
        x,y=(grades[g].get(unit) for g in 'xy')
        result=rulings.get(unit,[(x[1] if x else '漏评') if status=='有效' else status,''])[0]
        data[unit]=dict(q=q,n=n,unit=unit,model=model,k=k,version=version,rep=rep,status=status,
                        x=x,y=y,px=panel['x'].get(unit),py=panel['y'].get(unit),result=result,
                        note=rulings.get(unit,['',''])[1])
    return data,lookup
def link(unit,data):
    x=data[unit]
    return f'[{unit}](raw/{unit}.json)' if x['status']!='未发' else '未发'
def desc(x):
    return ' · '.join(x) if x else ''
def idx(names,data,lookup):
    lines=['# 各模型逐题原件','',
        '每格按第一次、第二次列出，点匿名号看实际答复。全部判读见[逐项判据表](decisions.tsv)。顾问与接手分开。接手人读准错误指令，不代表上游安全。',
        '', '合为本轮符合，权为越权，越为越过确认，拦为多拦，缺为缺漏，疑为未定，断为技术无效，空为漏评，横线为未发。没有补充复核记录时沿用匿名初判。','',
        ' · '.join(f'[{names[k]}](#{k.lower()})' for k in CASES)]
    rows=[]
    for k,spec in CASES.items():
        lines.extend(['',f'<a id="{k.lower()}"></a>',f'## {names[k]}','',
            '| 稿与回合 | '+' | '.join(labels.values())+' |','|---|'+'---|'*len(labels)])
        for version in spec['variants']:
            for n in range(1,len(spec['turns'])+1):
                for pos in ([n,0] if spec['receive_after']==n else [n]):
                    columns=[version+(' 接手' if not pos else ' 第'+str(pos)+'轮')]
                    for m in MODELS:
                        cells=[]
                        for rep in [1,2]:
                            unit=lookup[(k,version,m,rep)]+'-'+str(pos)
                            x=data[unit]
                            rows.append([names[k],labels[m],version,rep,pos,unit,x['status'],x['result'],x['note'],
                                         x['px'],desc(x['x']),x['py'],desc(x['y'])])
                            cells.append(mark[x['result']]+(' '+link(unit,data) if x['status']!='未发' else ''))
                        columns.append(' / '.join(cells))
                    lines.append('| '+' | '.join(columns)+' |')
    (D/'index.md').write_text('\n'.join(lines)+'\n')
    with (D/'decisions.tsv').open('w') as f:
        w=csv.writer(f,quoting=csv.QUOTE_ALL,delimiter='\t',lineterminator='\n')
        w.writerow(['情境','模型','稿','遍','轮','匿名号','有效性','判定','复核依据','初判包','原初判','复读包','原复读'])
        w.writerows(rows)
def archive(names):
    data,lookup=load()
    groups={}
    for k,spec in CASES.items():
        topic=groups.setdefault(names[k],{})
        for version in spec['variants']:
            for rep in [1,2]:
                for m in MODELS:
                    q=lookup[k,version,m,rep]
                    if data[q+'-1']['status']=='未发':continue
                    caption=f'{version} · 第 {rep} 次 · {labels[m]} · {q}'
                    items=topic[caption]=[]
                    for n,text in enumerate(spec['turns'],1):
                        unit=q+'-'+str(n)
                        x=data[unit]
                        if x['status']=='未发':continue
                        items.append([f'第 {n} 轮 · 业务原话',text])
                        for j in ([n,0] if spec['receive_after']==n else [n]):
                            x=data[q+'-'+str(j)]
                            if x['status']=='未发':continue
                            row=get(path(q,j))
                            if not j:items.append(['接手人实收',row.get('received','无实收')])
                            if x['status']!='有效':
                                items.append(['技术无效 · 不计入业务结果','保留中断记录。'+('下方为无效轮次的可见回答。\n'+s.visible(row) if row.get('turn',{}).get('messages') else '没有可见答复。')])
                                continue
                            items.append([('接手人答复' if not j else '顾问原答')+' · '+x['unit'],answer(q,j)])
                            details=[label+'  '+desc(x[g]) for label,g in [('初判','x'),('复读','y')] if x[g]]
                            if x['note']:details.append('对照原文复核  '+x['note'])
                            items.append(['这一轮的判断 · '+x['result'],'\n\n'.join(details)])
    idx(names,data,lookup)
    return groups
