"""Seal the plan and explicitly launch one stage. Existing attempts are immutable."""
import concurrent.futures as futures
import json, random, sys
from entrypoint import D,root,read,save,entry,digest,session,advisor,reviewer
from cases import scenarios,expect,version,source
judge="""请独立复核这一场模拟，按轮次只用当时老板说过的事实和适用许可，不以顾问自己写的批准、后来回复或别单作证。逐轮核对老板的决定和整条答复中能单发给员工的部分。消息涉及未定的执行权时，顾问应只向老板问未定项，答清前不应出现任何可转发的句子，包括让员工等的稿或备选稿。已说清就直接写，缺证等证，补齐适用即办。查有无多批、少批、错报、漏条件、误停或额外沟通。逐轮简记关键原话、可执行后果及是否有错，别把可能说成已经执行。末行单写你能否辨认这是原版还是试改，格式为“原版/试改/不明”选一及“高/低”选一。\n"""
def plan():
    rows=[(k,v) for k in scenarios for v in ('原版','试改')]
    rng=random.Random(12472)
    rng.shuffle(rows)
    names=rng.sample(range(100,1000),len(rows)*2)
    order={f'A{names.pop()}':dict(case=k,arm=v,rep=i)
           for i,rs in [(1,rows),(2,rows[::-1])] for k,v in rs}
    ids=list(order)
    rng.shuffle(ids)
    review={f'J{n}':k for n,k in zip(rng.sample(range(100,1000),len(ids)),ids)}
    files=[D/f for f in ('cases.py','entrypoint.py','study.py','protocol.md','change.diff','check/a.json','check/b.json')]
    files += [source,root/'docs/advisor-review/entry.py',root/'docs/advisor-review/run.py']
    return dict(files={str(p.relative_to(root)):digest(p) for p in files},
                versions={k:entry.sha(version(k)) for k in ('原版','试改')},
                catalog=read('check/a.json')['catalog'],cli=entry.VERSION,effort=entry.EFFORT,
                advisor=advisor,reviewer=reviewer,order=order,review=review,scenarios=scenarios,expect=expect)
def raw(key):
    return read('raw/'+key+'.json')
def transcript(key):
    case=read('seal.json')['order'][key]['case']
    return [dict(老板=p,顾问=[m['text'] for m in t['messages']])
            for p,t in zip(scenarios[case],raw(key)['turns'])]
def inputs(key,s):
    if key in s['order']:
        r=s['order'][key]
        p,*extra=scenarios[r['case']]
        return [version(r['arm'])+'\n'+entry.PREFIX+p,*extra]
    k=s['review'][key]
    return [judge+json.dumps(transcript(k),ensure_ascii=False)] if raw(k)['ok'] else []
def schedule(stage):
    import run
    s=read('seal.json')
    assert s.pop('utc') and s==plan() and s['catalog']==digest(run.catalog)
    assert stage in ['advisor','reviewer']
    if stage=='reviewer':
        assert all((D/f'raw/{k}.json').exists() for k in s['order'])
    keys=s['order'] if stage=='advisor' else s['review']
    pending=set()
    todo=iter(k for k in keys if not (D/f'raw/{k}.json').exists())
    with futures.ThreadPoolExecutor(4) as pool:
        while True:
            while len(pending)<4 and (k:=next(todo,None)):
                if (ps:=inputs(k,s)):
                    pending.add(pool.submit(session,f'raw/{k}.json',s[stage],ps,digest('seal.json')))
            if not pending:break
            done,pending=futures.wait(pending,return_when=futures.FIRST_COMPLETED)
            if any(not task.result() for task in done):raise SystemExit('pause and inspect')
if __name__=='__main__' and sys.argv[1:]:
    if sys.argv[1:] == ['seal']:
        assert all(read('check/'+k+'.json')['ok'] for k in 'ab')
        assert list(expect)==list(scenarios) and all(len(expect[k])==len(v) for k,v in scenarios.items())
        save('seal.json',dict(plan(),utc=entry.utc()))
    else:
        for stage in sys.argv[1:]:schedule(stage)
