"""Offline verification by default. Record anonymous single-turn comparisons."""
import json
import random
import shutil
import sys
import tempfile
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent / 'daily'))
import study as s
e=s.entry
read=s.read
put=s.put
seal=D/'seal.json'
cases=read(D/'cases.json')
old='用对方熟悉的人、动作、时间和数字解释理由。'
original=s.SKILL.decode()
assert original.count(old)==1
changed=original.replace(old,(D/'candidate.txt').read_text().strip())
variants={'current': original, 'candidate': changed}

def setup():
    files=[D/name for name in ('cases.json','plan.md','candidate.txt','study_meaning.py')]+[
        s.D/'study.py',s.OLD/'entry.py',s.OLD/'run.py',s.BOOK]
    return dict(files={str(p.relative_to(s.ROOT)):s.sha(p.read_bytes()) for p in files},
                model=e.MODEL,cli=e.VERSION,effort=e.EFFORT,prefix=e.PREFIX,
                versions={k:s.sha(t) for k,t in variants.items()})

def start():
    import run
    rng=random.SystemRandom()
    root=Path(tempfile.mkdtemp(prefix='terms-',dir='/private/tmp'))
    pairs=[]
    keys=list(cases)
    rng.shuffle(keys)
    for name in keys:
        arms=list(variants)
        rng.shuffle(arms)
        pairs += [[name,arm] for arm in arms]
    rows=[v+[i] for i,order in [(1,pairs),(2,pairs[::-1])] for v in order]
    key=dict(zip([f'T{i}' for i in rng.sample(range(101,999),len(rows))],rows,strict=True))
    put(root/'key.json',key)
    put(seal,dict(**setup(),key=s.sha((root/'key.json').read_bytes()),catalog=s.sha(run.catalog.read_bytes()),utc=e.utc()))
    print(root)

def check(path):
    spec=read(seal)
    assert all(spec[k]==v for k,v in setup().items())
    assert spec['key']==s.sha(path.read_bytes())
    mapping=read(path)
    assert sorted(mapping.values())==sorted([k,a,i] for k in cases for a in variants for i in [1,2])
    return mapping

def prompt(job):
    k,a,_=job
    return variants[a]+'\n'+e.PREFIX+cases[k]

def stripped(row):
    return row['question']+'\n\n'+'\n\n'.join(x['text'] for x in row['turn']['messages'])+'\n'

def one(pair,private):
    import run
    name,job=pair
    dest=D/'raw'/(name+'.json')
    assert not dest.exists()
    inputs=prompt(job)
    work=e.new_space()
    try:
        tid,t=e.turn(work,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                     inputs,[],work/'private',timeout=160)
        routes=[]
        for delay in (.4,1,2,4):
            time.sleep(delay)
            routes=[{k:v for k,v in r.items() if k!='provider_id'} for r in run.routes(tid)] if tid else []
            if routes:break
        ok=s.valid(t,[inputs],routes)
        row=dict(seal=s.sha(seal.read_bytes()),code=name,question=cases[job[0]],turn=t,routes=routes,ok=ok)
        put(dest,row)
        if ok:
            (private/'blind'/(name+'.md')).write_text(stripped(row))
        print(name,ok,[r['status_code'] for r in routes],flush=True)
        return ok
    finally:
        shutil.rmtree(work)

def launch(private):
    import run
    assert s.sha(run.catalog.read_bytes())==read(seal)['catalog']
    pending=list(check(private/'key.json').items())
    assert not (D/'raw').exists()
    (private/'blind').mkdir()
    if not one(pending.pop(0),private):return
    n=0
    with ThreadPoolExecutor(4) as pool:
        while pending:
            current,pending=pending[:4],pending[4:]
            for ok in pool.map(lambda job:one(job,private),current):
                n=0 if ok else n+1
                if n==2:return

def verify():
    mapping=check(D/'key.json')
    rows={p.stem:read(p) for p in (D/'raw').glob('*.json')}
    assert rows and set(rows)==set(list(mapping)[:len(rows)])
    seen=set()
    good=set()
    for name,r in rows.items():
        job=mapping[name]
        assert r['seal']==s.sha(seal.read_bytes()) and r['code']==name and r['question']==cases[job[0]]
        t=r['turn']
        assert r['ok']==s.valid(t,[prompt(job)],r['routes'])
        if t['thread_hash']:
            assert t['thread_hash'] not in seen
            seen.add(t['thread_hash'])
        if r['ok']:
            good.add(name)
            assert (D/'blind'/(name+'.md')).read_text()==stripped(r)
    assert good=={p.stem for p in (D/'blind').glob('*.md')}
    print('Distinct sessions:',len(seen),'valid:',len(good),'attempted:',len(rows),'planned:',len(mapping))
if __name__=='__main__':
    if sys.argv[1:]==['seal']:start()
    elif sys.argv[1:2]==['launch']:launch(Path(sys.argv[2]))
    else:verify()
