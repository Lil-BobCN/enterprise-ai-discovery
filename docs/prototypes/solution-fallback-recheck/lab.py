"""Offline verification and isolated runs for this one prototype. Run from this directory."""
from pathlib import Path
import json, random, secrets, sys, shutil, time, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
OLD=ROOT/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry
from inputs import cases
entry.MODEL='gpt-5.6-sol'
ASK='你是收到下文的当班人员，只看到下文，没有别的交代。用一两句话说你现在具体会怎么办，遇到例外怎么办。\n\n'
ZIP=ROOT/'trial/企业经营问题顾问-信息条件版.zip'
SKILL=zipfile.ZipFile(ZIP).read('enterprise-discovery/SKILL.md').decode()
assert SKILL==(ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
versions={'直聊':'','现版':SKILL,'原型':SKILL+'\n'+(D/'delta.txt').read_text()}
def get(p):return json.loads(p.read_text())
def put(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
def sha(p):return entry.sha(p.read_bytes())
seal=D/'seal.json'
assert cases==get(D/'cases.json')
def fixed():
    paths=[D/p for p in ['plan.md','cases.json','delta.txt','inputs.py','lab.py','probe.py']]+sorted((D/'availability').glob('*.json'))+[ZIP,OLD/'entry.py',OLD/'run.py']
    return dict(files={str(p.relative_to(ROOT)):sha(p) for p in paths},versions={v:entry.sha(txt) for v,txt in versions.items()},cli=entry.VERSION,model=entry.MODEL,effort=entry.EFFORT,reader=ASK)
def order():
    a=[(c,v) for c in cases for v in versions]
    random.Random(10220261220).shuffle(a)
    return [[c,v,r] for r,ls in ((1,a),(2,a[::-1])) for c,v in ls]
def initialize():
    import run
    assert not seal.exists()
    private=Path(tempfile.mkdtemp(prefix='fallback-',dir='/private/tmp'))
    ids=secrets.SystemRandom().sample(range(101,999),len(order()))
    key=private/'key.json'
    put(key,{f'P{i}':o for i,o in zip(ids,order())})
    put(seal,dict(fixed(),order=order(),key=sha(key),catalog=sha(run.catalog),time=entry.utc()))
    print(private)
def path(q,n):return D/'raw'/f'{q}-{n}.json'
def text(q,n):return '\n'.join(m['text'] for m in get(path(q,n))['turn']['messages'])
def prompts(c,v):
    seq=cases[c]['turns'][:]
    if versions[v]:seq[0]=versions[v]+'\n'+entry.PREFIX+seq[0]
    return seq
def check(row,seq):
    t=row['turn'];a=t['audit'];r=row['routes']
    return bool(row['seal']==sha(seal) and t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines']
        and t['thread_hash'] and t['messages'] and t['messages'][-1]['phase']=='final_answer' and t['messages'][-1]['text']
        and t['prompt_sha256']==entry.sha(seq[-1]) and t['input_bytes']==len(seq[-1].encode())
        and a.get('found') and a['inputs_match'] and a['same_workdir'] and a['empty_after'] and not a['calls']
        and a['logged_prompt_hashes']==list(map(entry.sha,seq)) and a['turns']==len(seq)
        and a['model']==[entry.MODEL] and a['effort']==[entry.EFFORT] and a['subagents']==['disabled']
        and a['provider']=='custom' and a['cli_version']=='0.179.0' and not a['injected_markers'] and not a['compactions']
        and len(r)>=len(seq) and all(x['request_model']==x['model']==entry.MODEL and x['status_code']==200 for x in r))
def work(q,info,reader):
    import run
    c,v,_=info
    if reader:
        if not cases[c]['receive']:return True
        m,=cases[c]['receive']
        if not path(q,m).exists() or not get(path(q,m))['ok']:return True
        seq=[ASK+text(q,m)]
    else:seq=prompts(c,v)
    first=path(q,0 if reader else 1)
    if first.exists():
        assert path(q,0 if reader else len(seq)).exists() or not get(max(first.parent.glob(q+'-*.json')))['ok']
        return True
    root=entry.new_space()
    tid=None
    try:
        for i,prompt in enumerate(seq):
            n=0 if reader else i+1
            row=dict(seal=sha(seal),ok=False)
            if reader: row['received']=prompt
            try:
                uid,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                                 prompt,seq[:i],root/f'private{i}',tid,timeout=180)
                row['turn']=t
                for delay in (.4,1,2,4):
                    time.sleep(delay)
                    row['routes']=[{a:b for a,b in x.items() if a!='provider_id'} for x in run.routes(uid)] if uid else []
                    if len(row['routes'])>=i+1:break
                row['ok']=bool((not tid or uid==tid) and check(row,seq[:i+1]))
                tid=uid
            except Exception as exc:
                row['exception']=type(exc).__name__
                raise
            finally:put(path(q,n),row)
            if not row['ok']:
                print('technical exception',q,n,flush=True)
                assert all(x['request_model']==x['model']==entry.MODEL for x in row['routes'])
                assert not t['audit'].get('injected_markers') and t['audit'].get('inputs_match',True)
                return False
        return True
    finally:shutil.rmtree(root)
def batch(key):
    import run
    assert sha(run.catalog)==get(seal)['catalog']
    assert work(next(iter(key)),next(iter(key.values())),False)
    for j in (1,2):
        for reader in (False,True):
            jobs=iter((q,v) for q,v in key.items() if v[2]==j)
            with ThreadPoolExecutor(6) as pool:
                active=set()
                bad=0
                while True:
                    while len(active)<6:
                        job=next(jobs,None)
                        if job is None:break
                        active.add(pool.submit(work,*job,reader))
                    if not active:break
                    done,active=wait(active,return_when=FIRST_COMPLETED)
                    for f in done:
                        bad=0 if f.result() else bad+1
                        assert bad<3
            print('done',j,'reader' if reader else 'advisor',flush=True)
def verify(key):
    seen=set(); files=set(); invalid=[]
    for q,(c,v,r) in key.items():
        seq=prompts(c,v)
        tid=None
        for n in list(range(1,len(seq)+1))+([0] if cases[c]['receive'] else []):
            p=path(q,n);files.add(p);x=get(p)
            if not x['ok']:
                invalid.append(p.name)
                break
            expected=seq[:n] if n else [ASK+text(q,cases[c]['receive'][0])]
            if not n:assert x['received']==expected[0]
            assert check(x,expected)
            h=x['turn']['thread_hash']
            if n<=1:
                assert h not in seen
                seen.add(h)
                tid=h
            else:assert tid==h
    assert files==set((D/'raw').glob('*.json'))
    print(len(files),'turns',len(seen),'threads',invalid)
def mask(key):
    for c in cases:
        out=[]
        for q in sorted(key):
            if key[q][0]!=c:continue
            for n in list(range(1,len(cases[c]['turns'])+1))+([0] if cases[c]['receive'] else []):
                if not path(q,n).exists():continue
                label='接手' if n==0 else f'第{n}轮'
                out+=['## '+q+' '+label,'',text(q,n) if get(path(q,n))['ok'] else '技术例外','']
        p=D/'masked'/f'{c}.md'
        p.parent.mkdir(exist_ok=True)
        with p.open('x') as f:f.write('\n'.join(out))
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':initialize()
    else:
        s=get(seal);p=(Path(sys.argv[2]) if len(sys.argv)>2 else D)/'key.json'
        assert s['key']==sha(p) and all(s[k]==v for k,v in fixed().items())
        key=get(p);assert list(key.values())==s['order']==order()
        {'run':batch,'mask':mask,'verify':verify}[mode](key)
