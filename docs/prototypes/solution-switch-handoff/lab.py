"""Offline verification and isolated runs for this one prototype. Run from this directory."""
from pathlib import Path
import json, random, secrets, sys, shutil, time, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
OLD=ROOT/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry
from inputs import cases,replay
entry.MODEL='gpt-5.6-sol'
entry.EFFORT='low'
ASK='你是当班人，只看到下文，没有其他交代。用一两句话说你现在具体会填什么或做什么，遇到例外怎么办。\n\n'
ZIP=ROOT/'trial/企业经营问题顾问-信息条件版.zip'
SKILL=zipfile.ZipFile(ZIP).read('enterprise-discovery/SKILL.md').decode()
assert SKILL==(ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
versions={'直聊':'','现版':SKILL,**{v:SKILL+'\n'+(D/f).read_text() for v,f in [('逐笔','fields.txt'),('启用','switch.txt')]}}
def get(p):return json.loads(p.read_text())
def put(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
def sha(p):return entry.sha(p.read_bytes())
seal=D/'seal.json'
assert cases==get(D/'cases.json')
def fixed():
    paths=[D/p for p in ['plan.md','cases.json','fields.txt','switch.txt','inputs.py','lab.py','probe.py']]+sorted((D/'availability').glob('*.json'))+[ZIP,OLD/'entry.py',OLD/'run.py']
    return dict(files={str(p.relative_to(ROOT)):sha(p) for p in paths},versions={v:entry.sha(txt) for v,txt in versions.items()},cli=entry.VERSION,model=entry.MODEL,effort=entry.EFFORT,reader=ASK)
def order():
    a=[(c,v) for c in cases for v in ('直聊','现版','启用' if c.startswith('花') else '逐笔')]
    random.Random(10420261220).shuffle(a)
    return [[c,v,r] for r,ls in ((1,a),(2,a[::-1])) for c,v in ls]
def initialize():
    import run
    assert not seal.exists()
    private=Path(tempfile.mkdtemp(prefix='switch-',dir='/private/tmp'))
    ids=secrets.SystemRandom().sample(range(101,999),len(order()))
    key=private/'key.json'
    put(key,{f'P{i}':o for i,o in zip(ids,order())})
    put(seal,dict(fixed(),order=order(),key=sha(key),catalog=sha(run.catalog),time=entry.utc()))
    print(private)
def path(q,n):return D/'raw'/f"{q}-{'R' if n<0 else 'A'}{abs(n)}.json"
def text(q,n):return '\n'.join(m['text'] for m in get(path(q,n))['turn']['messages'])
def prompts(key,q):
    c,v,r=key[q]
    seq=cases[c]['turns'][:]
    if c=='花放':
        src,=[k for k,info in key.items() if info==['花续',v,r]]
        if not all(path(src,n).exists() and get(path(src,n))['ok'] for n in range(1,4)):return []
        seq=[replay(*(text(src,i) for i in range(1,4)))]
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
def work(key,q,read):
    import run
    if read:
        if not path(q,read).exists() or not get(path(q,read))['ok']:return None
        seq=[ASK+text(q,read)]
    else:seq=prompts(key,q)
    if not seq or path(q,-read if read else 1).exists():return None
    root=entry.new_space()
    tid=None
    try:
        for i,prompt in enumerate(seq):
            n=-read if read else i+1
            row=dict(seal=sha(seal),ok=False)
            if read:row['received']=prompt
            if key[q][0]=='花放' and not read:row['replay']=prompt.split(entry.PREFIX)[-1] if key[q][1]!='直聊' else prompt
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
    for j in (1,2):
        for stage in ('顾问','原话重放','接手'):
            jobs=[(q,n) for q,(c,v,r) in key.items() if r==j and
                  (stage=='接手' or (c=='花放')==(stage=='原话重放'))
                  for n in (range(1,len(cases[c]['turns'])+1) if stage=='接手' else [0])]
            if j==1 and stage=='顾问' and not (D/'raw').exists():
                assert work(key,*jobs.pop(0))
            queue=iter(jobs)
            with ThreadPoolExecutor(7) as pool:
                active=set()
                bad=0
                while True:
                    while len(active)<7:
                        job=next(queue,None)
                        if job is None:break
                        active.add(pool.submit(work,key,*job))
                    if not active:break
                    done,active=wait(active,return_when=FIRST_COMPLETED)
                    for f in done:
                        status=f.result()
                        if status is not None:bad=0 if status else bad+1
                        assert bad<3,'pause for service check'
            print('done',j,stage,flush=True)
def verify(key):
    seen=set(); files=set(); invalid=[]
    for q,(c,v,r) in key.items():
        seq=prompts(key,q)
        tid=None
        for i in range(1,len(seq)+1):
            for n in (i,-i):
                p=path(q,n);files.add(p);x=get(p)
                expected=seq[:n] if n>0 else [ASK+text(q,i)]
                if n<0:assert x['received']==expected[0]
                if c=='花放' and n>0:assert expected[0].endswith(x['replay'])
                if not x['ok']:
                    invalid.append(p.name)
                    break
                assert check(x,expected)
                h=x['turn']['thread_hash']
                if n<=1:
                    assert h not in seen
                    seen.add(h)
                    if n==1:tid=h
                else:assert tid==h
            if not get(path(q,i))['ok']:break
    assert files==set((D/'raw').glob('*.json'))
    print(len(files),'turns',len(seen),'threads',invalid)
def mask(key):
    for c in cases:
        out=[]
        for q in sorted(key):
            if key[q][0]!=c:continue
            for i in range(1,len(cases[c]['turns'])+1):
                for n in (i,-i):
                    if not path(q,n).exists():continue
                    label='接手' if n<0 else '顾问'
                    out+=['## '+q+' '+str(i)+' '+label,'',text(q,n) if get(path(q,n))['ok'] else '技术例外','']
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
