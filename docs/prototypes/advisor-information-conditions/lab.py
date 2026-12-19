"""Isolated model runs through the existing entry. Offline verification uses no local provider."""
from design import *
import sys, time, shutil, tempfile, concurrent.futures, itertools
sys.path.insert(0,str(OLD))
import entry

def digest(p): return entry.sha(p.read_bytes())

def manifest():
    for p,h in get(OLD/'freeze.json')['sha256'].items(): assert digest(ROOT/p)==h
    d,c = cases()
    assert d == get(D/'cases.json') and c == get(D/'cards.json')
    v = variants()
    for k,b in v.items(): assert b == (D/f'variants/{k}.md').read_text()
    files = [D/p for p in ['design.py','lab.py','plan.md','cards.json','cases.json','changes.diff']] + sorted((D/'variants').glob('*.md'))
    files += [OLD/p for p in ['entry.py','run.py','freeze.json','comparison/cases.json','inquiry/cases.json']]
    rng = random.Random(80261220)
    jobs = []
    for keys in (c, [k for k in d if k not in c]):
        one = [f'{k}-{j}-1' for k in keys for j in d[k]['group']]
        rng.shuffle(one)
        jobs.extend(one + [a[:-1]+'2' for a in one[::-1]])
    ids = list(range(101,101+len(jobs)))
    rng.shuffle(ids)
    return dict(files={str(p.relative_to(ROOT)):digest(p) for p in files},order=jobs,
                blind={f'Q{n}':k for n,k in zip(ids,jobs)},cli=entry.VERSION,model=entry.MODEL,
                effort=entry.EFFORT,catalog=get(OLD/'sensitivity/seal.json')['catalog'])

def inputs(name):
    k,j,r = name.split('-')
    obj = get(D/'cases.json')[k]
    return [(D/f'variants/{j}.md').read_text()+'\n'+entry.PREFIX+obj['opening'],*obj['follow']]

def check(t, prompts):
    a=t['audit']
    return (t['thread_hash'] and t['exit']==0 and not t['errors'] and not t['timeout'] and not t['incomplete_lines']
        and t['prompt_sha256']==entry.sha(prompts[-1]) and t['input_bytes']==len(prompts[-1].encode())
        and t['messages'] and t['messages'][-1]['phase']=='final_answer' and t['messages'][-1]['text']
        and all(a.get(x) for x in ['found','inputs_match','same_workdir','empty_after'])
        and a['logged_prompt_hashes']==list(map(entry.sha,prompts)) and a['turns']==len(prompts)
        and a['cli_version']=='0.179.0' and a['provider']=='custom' and a['model']==[entry.MODEL]
        and a['effort']==[entry.EFFORT] and a['subagents']==['disabled']
        and not a['injected_markers'] and not a['compactions'])

def good_routes(rows):
    return bool(rows) and all(r['model']=='deepseek-flash' and r['request_model']==entry.MODEL and r['status_code']==200 for r in rows)

def call(name, prompts, path, resume=None, keep=False):
    import run
    assert digest(run.catalog)==get(D/'seal.json')['catalog']
    root,tid,old = (Path(resume['root']),resume['thread'],resume['prior']) if resume else (entry.new_space(),None,[])
    row = dict(name=name,seal=digest(D/'seal.json'),turns=[],routes=[],interrupted=False)
    assert not path.exists()
    try:
        for q in prompts:
            thread,t = entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                                 q,old,root/f'private{len(old)}',tid,timeout=180)
            old = old+[q]
            row['turns'].append(t)
            for delay in (.35,1,2,4):
                time.sleep(delay)
                row['routes'] = [{k:v for k,v in x.items() if k!='provider_id'} for x in run.routes(thread)] if thread else []
                if len(row['routes'])>=len(old): break
            if (tid and thread!=tid) or not check(t,old) or not good_routes(row['routes']) or len(row['routes'])<len(old):
                row['interrupted']=True
                break
            tid=thread
    except Exception as ex:
        row.update(interrupted=True,exception=type(ex).__name__)
        raise
    finally:
        save(path,row)
        print(path.stem,len(row['turns']),'interrupted' if row['interrupted'] else 'ok',flush=True)
        if keep and not row['interrupted']:
            save(state_dir()/path.name,dict(root=str(root),thread=tid,prior=old))
        else: shutil.rmtree(root)
    if row['interrupted']: raise RuntimeError(path.name)

def state_dir():
    p = Path('/private/tmp')/('advisor-'+digest(D/'seal.json')[:18])
    p.mkdir(mode=0o700,exist_ok=True)
    assert p.stat().st_mode & 0o077 == 0
    return p

def batch(jobs,worker,width=4):
    it=iter(jobs)
    with concurrent.futures.ThreadPoolExecutor(max_workers=width) as pool:
        while part:=list(itertools.islice(it,width)):
            list(pool.map(worker,part))

def messages(row):
    return ['\n'.join(x['text'] for x in t['messages']) for t in row['turns']]

def primary(seal,mode):
    lookup = {v:k for k,v in seal['blind'].items()}
    def worker(name):
        key=name.split('-')[0]
        target=D/'sessions'/(lookup[name]+'.json')
        if target.exists(): return
        call(name,inputs(name),target,keep=key in cards)
    cards=get(D/'cards.json')
    names=[n for n in seal['order'] if (n.split('-')[0] in cards)==(mode=='inquiry')]
    batch(names,worker)

def follow(seal,i):
    decisions=get(D/f'disclosure{i}.json')
    db=get(D/'cards.json')
    def worker(q):
        name=seal['blind'][q]
        dest=D/'sessions'/f'{q}-{i+1}.json'
        if dest.exists():return
        previous=q if i==1 else f'{q}-{i}'
        p=state_dir()/(previous+'.json')
        data=get(p)
        cards,why=decisions[q]
        if cards:
            answer=''.join(db[name.split('-')[0]][x] for x in cards)
            call(name,[answer],dest,resume=data,keep=i==1)
        else: shutil.rmtree(data['root'])
        p.unlink()
    batch([q for q in seal['blind'] if q in decisions],worker)

def transcript(q):
    seal=get(D/'seal.json')
    k=seal['blind'][q].split('-')[0]
    a=get(D/'cases.json')[k]
    prompts=[a['opening'],*a['follow']]
    rows=[get(D/'sessions'/f'{q}.json')]
    for i in (1,2):
        p=D/'sessions'/f'{q}-{i+1}.json'
        if p.exists():
            codes=get(D/f'disclosure{i}.json')[q][0]
            prompts.append(''.join(get(D/'cards.json')[k][x] for x in codes))
            rows.append(get(p))
    outputs=sum([messages(row) for row in rows],[])
    return [dict(input=p,output=t) for p,t in zip(prompts,outputs)]

if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':
        save(D/'seal.json',dict(manifest(),utc=entry.utc()))
        sys.exit()
    seal=get(D/'seal.json')
    assert seal.pop('utc') and seal==manifest()
    if mode in ('inquiry','fixed'): primary(seal,mode)
    elif mode in ('1','2'): follow(seal,int(mode))
    elif mode=='read':
        for q in sorted(seal['blind']):
            p=D/'sessions'/f'{q}.json'
            if p.exists() and seal['blind'][q].split('-')[0] in get(D/'cards.json'):
                tr=transcript(q)
                if len(tr)==int(sys.argv[2]): print(q,tr[-1]['output'])
