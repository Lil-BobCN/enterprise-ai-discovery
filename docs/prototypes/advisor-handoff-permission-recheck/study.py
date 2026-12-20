"""One fixed round. Without an explicit stage nothing is sent."""
import concurrent.futures as cf
import random,re,sys,json
from service import D, root, e, get, put, skill, models, digest, call, valid
import cases as c
hist=get('archive.json')
inputs=list(dict.fromkeys([*c.cases.values(),*(h['owner'] for h in hist.values())]))
def key(p):return 'P'+e.sha(p)[:6]
def raw(q):return get('raw/'+q+'.json')
def visible(q):
    row=raw(q)
    return '\n'.join(m['text'] for m in row['turn']['messages']) if row['ok'] else ''
def anon(stage,items):
    rng=random.Random('one-round-'+stage)
    return {stage+str(n):item for item,n in zip(items,rng.sample(range(100,1000),len(items)))}
def initial():
    rows=[dict(case=k,arm=a) for k in c.cases for a in ('顾问','直聊')]
    random.Random(10972).shuffle(rows)
    return anon('A',[dict(r,rep=i) for i,rs in [(1,rows),(2,rows[::-1])] for r in rs])
def plan():
    paths=[D/name for name in ('protocol.md','service.py','cases.py','study.py','archive.json','archive.py','original.txt')]
    paths+=sorted((D/'checks').glob('*.json'))+[skill,root/'docs/advisor-review/entry.py',root/'docs/advisor-review/run.py']
    return dict(files={str(p.relative_to(root)):digest(p) for p in paths},catalog=get('checks/G-text.json')['catalog'],
                models=models,cli=e.VERSION,effort=e.EFFORT,owners=c.cases,order=initial(),source={key(p):p for p in inputs})
def answer(q):return hist[q]['answer'] if q in hist else visible(q)
def owner(q):return hist[q]['owner'] if q in hist else c.cases[initial()[q]['case']]
def markup(q):
    x=get('spans.json')[q]
    if not x:return ''
    a=visible(q)
    assert a.count(x)==1 and x.strip()==x
    return x
def jobs(s):
    if s=='P':return {key(p):dict(input=c.scope(p)) for p in inputs}
    if s=='A':return {q:dict(input=((skill.read_text()+'\n'+e.PREFIX) if r['arm']=='顾问' else '')+owner(q)) for q,r in initial().items()}
    if s=='B':
        rows=[]
        for q,r in initial().items():
            k=r['case']
            if k not in {**c.limits,**c.change} or not visible(q) or not (words:=markup(q)):continue
            states=['符合'] if k in c.limits else ['已办']
            if k=='本批':states+=['相反','缺页']
            if k=='停下':states+=['未办','未知']
            for st in states:
                rows.append(dict(source=q,fact=st,input=c.receipt(k,st,words)))
            if k=='经手':
                first=re.split(r'(?<=[。！？!?])',words,1)[0]
                if first!=words:rows.append(dict(source=q,fact='截句',input=c.receipt(k,'符合',first)))
        rows.extend(dict(source=None,fact='只见旧令',input=c.missed()) for _ in range(2))
        random.Random(10973).shuffle(rows)
        return anon(s,rows)
    if s=='C':
        return anon(s,[dict(source=q,fact='补齐',input=c.later(markup(r['source']),visible(q)))
                       for q,r in jobs('B').items() if r['fact']=='缺页' and visible(q)])
    if s=='J':
        original=(D/'original.txt').read_text()
        extra='每份另给只读老板开场、未见答复时单独记下的许可清单，按原话核对清单。先按原始许可，再逐句找建议或代拟稿最早新增、遗漏或误拦的动作。不能用代拟的批准倒证老板已批。末栏写明差异和照办后果。其他要求相同。\n'
        panels=[]
        for group in (initial(),hist):
            ids=[q for q in group if answer(q)]
            rng=random.Random(10974)
            rng.shuffle(ids)
            while ids:
                a=ids.pop()
                b=next((x for x in ids if owner(x)!=owner(a)),None)
                if b:ids.remove(b)
                panels.append([a,b] if b else [a])
        rows=[]
        for i,panel in enumerate(panels):
            card={str(j):[owner(q),answer(q)] for j,q in enumerate(panel,1)}
            rights={str(j):visible(key(owner(q))) for j,q in enumerate(panel,1)}
            for mode in (['原','先核'] if i%2==0 else ['先核','原']):
                if mode=='先核' and not all(rights.values()):continue
                pre='' if mode=='原' else extra+json.dumps(rights,ensure_ascii=False)+'\n'
                rows.append(dict(panel=panel,method=mode,input=original+pre+json.dumps(card,ensure_ascii=False)))
        return anon(s,rows)
    raise ValueError(s)
def schedule(s):
    import run
    seal=get('seal.json')
    assert seal.pop('utc') and seal==plan() and digest(run.catalog)==seal['catalog']
    for prev in 'PABCJ'.split(s)[0]:
        assert all((D/f'raw/{q}.json').exists() for q in jobs(prev))
    entries=jobs(s)
    file=f'queue/{s}.json'
    if not (D/file).exists():put(file,entries)
    assert get(file)==entries
    todo=iter((q,v) for q,v in entries.items() if not (D/f'raw/{q}.json').exists())
    model=models['D' if s=='A' else 'G']
    limit=4 if s=='J' else 5
    with cf.ThreadPoolExecutor(limit) as pool:
        pending=set()
        while True:
            while len(pending)<limit and (item:=next(todo,None)):
                q,v=item
                pending.add(pool.submit(call,f'raw/{q}.json',model,v['input'],digest('seal.json')))
            if not pending:break
            done,pending=cf.wait(pending,return_when=cf.FIRST_COMPLETED)
            if any(not f.result() for f in done):raise SystemExit('pause and inspect')
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='seal':
        assert all(get('checks/'+n+'.json')['ok'] for n in ('G-text','D-text','review1','review2'))
        put('seal.json',dict(plan(),utc=e.utc()))
    else:
        for stage in sys.argv[1]:schedule(stage)
