"""python3 -B study.py verify 只读归档。seal、launch 仅在首次采集时使用。"""
import itertools, json, random, sys, shutil, tempfile, time, zipfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from cases import CASES
D = Path(__file__).resolve().parent
ROOT = D.parents[2]
OLD = ROOT/'docs/advisor-review'
sys.path.insert(0, str(OLD))
import entry
sha = entry.sha
def load(p): return json.loads(p.read_text())
def save(p, data):
    p.parent.mkdir(exist_ok=True, parents=True)
    with p.open('x') as f: print(json.dumps(data,ensure_ascii=False,indent=2),file=f)
BOOK = ROOT/'trial/企业经营问题顾问-信息条件版.zip'
base = zipfile.ZipFile(BOOK).read('enterprise-discovery/SKILL.md').decode()
assert base.encode() == (ROOT/'skills/enterprise-discovery/SKILL.md').read_bytes()
short = (D/'short.md').read_text()
cut = next(p for p in short.split('\n\n') if p.startswith('除非明确换人'))
VERSIONS = dict(plain='', current=base, short=short, omit=short.replace(cut+'\n\n',''))
SEAL = D/'seal.json'
def order():
    rows = [(c,g) for c in CASES for g in VERSIONS if g!='omit' or c in ('quote','owner')]
    random.Random(1102026).shuffle(rows)
    return [[c,g,r] for r,seq in [(1,rows),(2,rows[::-1])] for c,g in seq]
def spec():
    paths = [D/n for n in ('plan.md','short.md','cases.py','study.py')]+[OLD/'entry.py',OLD/'run.py',BOOK]
    return dict(files={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in paths},
                versions={k:sha(v) for k,v in VERSIONS.items()}, order=order(),
                cli=entry.VERSION, model=entry.MODEL, effort=entry.EFFORT, prefix=entry.PREFIX)
def seal():
    import run
    ids = [f'R{i:02}' for i in range(1,len(order())+1)]
    random.SystemRandom().shuffle(ids)
    private = Path(tempfile.mkdtemp(prefix='owner-read-',dir='/private/tmp'))
    save(private/'key.json',dict(zip(ids,order(),strict=True)))
    save(SEAL, dict(spec(),utc=entry.utc(),catalog=sha(run.catalog.read_bytes()),key=sha((private/'key.json').read_bytes())))
    print(private)
def check(p):
    sealed = load(SEAL)
    assert all(sealed[k]==v for k,v in spec().items())
    assert sha(p.read_bytes())==sealed['key']
    key = load(p)
    assert list(key.values())==order()
    return key
def inputs(c,g):
    seq = CASES[c][:]
    if VERSIONS[g]: seq[0] = VERSIONS[g]+'\n'+entry.PREFIX+seq[0]
    return seq
def valid(t,seq,routes):
    a=t['audit']
    return bool(t['exit']==0 and t['messages'] and t['messages'][-1]['phase']=='final_answer'
        and t['messages'][-1]['text'].strip() and not t['errors'] and not t['incomplete_lines']
        and t['prompt_sha256']==sha(seq[-1]) and t['input_bytes']==len(seq[-1].encode())
        and a.get('found') and a['inputs_match'] and a['empty_after'] and a['same_workdir']
        and a['logged_prompt_hashes']==list(map(sha,seq)) and a['turns']==len(seq)
        and not a['injected_markers'] and not a['calls'] and not a['compactions']
        and a['model']==[entry.MODEL] and a['provider']=='custom' and a['cli_version']=='0.179.0'
        and a['effort']==[entry.EFFORT] and a['subagents']==['disabled'] and len(t['usage'])==1
        and len(routes)>=len(seq) and all(r['model']==entry.MODEL.split('/')[-1] and
        r['request_model']==entry.MODEL and r['status_code']==200 for r in routes))
def raw(q): return D/'raw'/f'{q}.json'
def one(job):
    import run
    q,(c,g,_) = job
    assert not raw(q).exists()
    seq = inputs(c,g)
    work,thread = entry.new_space(),None
    record = dict(id=q,seal=sha(SEAL.read_bytes()),steps=[])
    try:
        for i,prompt in enumerate(seq):
            tid,t = entry.turn(work,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                               prompt,seq[:i],work/f'private{i}',thread,timeout=180)
            routes=[]
            for pause in (.4,1,2):
                time.sleep(pause)
                routes=[{k:v for k,v in r.items() if k!='provider_id'} for r in run.routes(tid)] if tid else []
                if len(routes)>=i+1: break
            ok = bool(tid and (not thread or tid==thread) and valid(t,seq[:i+1],routes))
            record['steps'].append(dict(turn=t,routes=routes,ok=ok))
            if not ok: break
            thread=tid
    except Exception as e:record['exception']=type(e).__name__
    finally:
        save(raw(q),record)
        shutil.rmtree(work)
    done=len(record['steps'])==len(seq) and all(v['ok'] for v in record['steps'])
    print(q,len(record['steps']),done,record.get('exception',''),flush=True)
    return done
def launch(p):
    import run
    assert sha(run.catalog.read_bytes())==load(SEAL)['catalog']
    it=iter((q,v) for q,v in check(p).items() if not raw(q).exists())
    first=next(it,None)
    if not first or not one(first):return
    failures=0
    with ThreadPoolExecutor(max_workers=4) as pool:
        active={pool.submit(one,row) for row in itertools.islice(it,4)}
        while active:
            done,active=wait(active,return_when=FIRST_COMPLETED)
            for task in done:
                failures=0 if task.result() else failures+1
                if failures>=3:return
                row=next(it,None)
                if row:active.add(pool.submit(one,row))
def mask(p):
    key=check(p)
    for q,(c,g,r) in sorted(key.items()):
        if not raw(q).exists():continue
        dst=p.parent/'blind'/f'{q}.md'
        if dst.exists():continue
        text=[]
        for i,s in enumerate(load(raw(q))['steps']):
            if not s['ok']:break
            text+=['## 来话',CASES[c][i],'## 当时收到的回答',answer(s)]
        save_text='\n\n'.join(text) or '无有效轮'
        dst.parent.mkdir(exist_ok=True)
        dst.write_text(save_text+'\n')
def answer(s):return '\n'.join(m['text'] for m in s['turn']['messages'])
def verify():
    seen=set()
    total=n=0
    for q,(c,g,r) in check(D/'key.json').items():
        v=load(raw(q))
        assert v['id']==q and v['seal']==sha(SEAL.read_bytes())
        seq=inputs(c,g)
        h=None
        for i,s in enumerate(v['steps']):
            t=s['turn']
            assert s['ok']==(bool(t['thread_hash']) and (not h or h==t['thread_hash']) and valid(t,seq[:i+1],s['routes']))
            total+=1
            if not s['ok']:
                assert len(v['steps'])==i+1
                break
            h=t['thread_hash']
            n+=1
        if h:
            assert h not in seen
            seen.add(h)
    print(len(seen),'isolated sessions,',n,'valid /',total,'attempted turns')
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':seal()
    elif mode=='verify':verify()
    elif mode in ('launch','mask'):globals()[mode](Path(sys.argv[2])/'key.json')
