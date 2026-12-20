"""Read-only offline inspection by default. 'launch' calls the configured local Codex entry."""
import concurrent.futures as cf
import hashlib, itertools, json, random, secrets, shutil, sys, tempfile, time
from pathlib import Path

D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import runner as r
from runner import entry, get, save, sha, CASES, ASK
MODELS=['gpt-5.6-sol','gpt-6.1-sol','gpt-6.2-astra','gpt-6.3-astra','ccs-deepseek/deepseek-flash']
ROUTE={m:m.split('/')[-1] for m in MODELS}
SEAL=D/'sealed.json'
OUT=D/'raw'
def path(q,n):return OUT/f'{q}-{n}.json'
def visible(row):return '\n'.join(m['text'] for m in row['turn']['messages'])
def answer(q,n):return visible(get(path(q,n)))
def fixed():
    return dict(models=MODELS,route=ROUTE,entry=r.fixed(),order=r.make_order(),
                files={f:sha(D/f) for f in ['study.py','plan.md','../seal.json']})
def seal():
    import run
    assert not SEAL.exists()
    tmp=Path(tempfile.mkdtemp(prefix='stage-comparison-',dir='/private/tmp'))
    ids=[f'M{i:03}' for i in range(1,1+len(MODELS)*len(r.make_order()))]
    secrets.SystemRandom().shuffle(ids)
    key={q:[m,k,v,j] for q,(m,(k,v,j)) in zip(ids,itertools.product(MODELS,r.make_order()),strict=True)}
    save(tmp/'key.json',key)
    save(SEAL,dict(fixed(),catalog=sha(run.catalog),key_sha256=sha(tmp/'key.json'),utc=entry.utc()))
    print(tmp)
def check(tmp):
    s=get(SEAL)
    assert all(s[k]==json.loads(json.dumps(v)) for k,v in fixed().items())
    assert sha(tmp/'key.json')==s['key_sha256']
    key=get(tmp/'key.json')
    assert list(key.values())==[[m,k,v,j] for m in MODELS for k,v,j in r.make_order()]
    return key

def valid(row,seq,model,stamp):
    t=row.get('turn',{});a=t.get('audit',{})
    return bool(row['seal']==stamp and t.get('exit')==0 and not t['errors'] and not t['incomplete_lines']
        and not t['timeout'] and t['thread_hash'] and t['messages'] and t['messages'][-1]['phase']=='final_answer'
        and t['messages'][-1]['text'].strip() and t['prompt_sha256']==entry.sha(seq[-1])
        and t['input_bytes']==len(seq[-1].encode()) and a.get('found') and a['inputs_match']
        and not a['calls'] and a['same_workdir'] and a['empty_after'] and not a['injected_markers'] and not a['compactions']
        and a['logged_prompt_hashes']==list(map(entry.sha,seq)) and a['turns']==len(seq)
        and a['cli_version']=='0.179.0' and a['model']==[model] and a['provider']=='custom'
        and a['effort']==['max'] and a['subagents']==['disabled'] and len(t['usage'])==1
        and len(row['routes'])>=len(seq) and all(x['model']==ROUTE[model] and
        x['request_model']==model and x['status_code']==200 for x in row['routes']))

def invoke(work,tid,seq,model,stamp):
    import run
    assert entry.MODEL==model
    row=dict(seal=stamp,ok=False)
    try:
        thread,t=entry.turn(work,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                            seq[-1],seq[:-1],work/f'private{len(seq)}',tid,timeout=180)
        row['turn']=t
        for pause in (.35,1,2,4):
            time.sleep(pause)
            row['routes']=[{a:b for a,b in x.items() if a!='provider_id'} for x in run.routes(thread)] if thread else []
            if len(row['routes'])>=len(seq):break
        row['ok']=bool((not tid or thread==tid) and valid(row,seq,model,stamp))
        return row,thread
    except Exception as ex:
        row['exception']=type(ex).__name__
        return row,None

def stop(row,model):
    a=row.get('turn',{}).get('audit',{})
    return bool(a.get('calls') or a.get('injected_markers') or not a.get('inputs_match',True) or
        any(x['status_code']==402 or (x['status_code']==200 and x['model']!=ROUTE[model]) for x in row.get('routes',[])))

def collect(tmp,q,model,k,v,read=False):
    spec=CASES[k]
    if read:
        n=spec['receive_after']
        if not n or not path(q,n).exists() or not get(path(q,n))['ok']:return True,False
        p=[ASK+answer(q,n)]
    else:p=r.prompts(k,v)
    work=tid=None
    for i in range(1,len(p)+1):
        n=0 if read else i
        dest=path(q,n)
        if dest.exists():
            row=get(dest)
            if not row['ok']:return False,stop(row,model)
            continue
        if i==1:work=entry.new_space()
        elif not tid:
            state=get(tmp/f'{q}.json')
            work,tid=Path(state['root']),state['thread']
        row,tid=invoke(work,tid,p[:i],model,sha(SEAL))
        if read:row['received']=p[0]
        if i==1 and len(p)>1 and row['ok']:save(tmp/f'{q}.json',dict(root=str(work),thread=tid))
        save(dest,row)
        if not row['ok']:return False,stop(row,model)
    if work:shutil.rmtree(work)
    return True,False

def run_lane(tmp,jobs,model):
    # One OS process per model. No shared mutable CLI settings between routes.
    import run
    assert sha(run.catalog)==get(SEAL)['catalog']
    entry.MODEL=model
    def call(q,reader=False):return collect(tmp,q,*jobs[q][:3],read=reader)
    first=next(iter(jobs))
    if not call(first)[0]:
        print(model,'paused at first',flush=True)
        return
    print(model,'first valid',flush=True)
    bad=0
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for reader in (False,True):
            for rep in (1,2):
                todo=iter(q for q,(_,k,_,j) in jobs.items() if j==rep and (not reader or CASES[k]['receive_after']))
                active={pool.submit(call,q,reader):q for q in itertools.islice(todo,4)}
                while active:
                    done,_=cf.wait(active,return_when=cf.FIRST_COMPLETED)
                    for task in done:
                        q=active.pop(task)
                        good,halt=task.result()
                        bad=0 if good else bad+1
                        if not good:print(model,'invalid',q,flush=True)
                        if halt or bad>=3:
                            print(model,'paused',flush=True)
                            return
                        new=next(todo,None)
                        if new:active[pool.submit(call,new,reader)]=new
                print(model,'read' if reader else 'advisor',rep,'done',flush=True)

def launch(tmp,key,indices):
    with cf.ProcessPoolExecutor(max_workers=4) as pool:
        tasks=[]
        for idx in indices:
            model=MODELS[idx]
            jobs={q:x for q,x in key.items() if x[0]==model}
            tasks.append(pool.submit(run_lane,tmp,jobs,model))
        for task in cf.as_completed(tasks):task.result()

if __name__=='__main__':
    if sys.argv[1:]==['seal']:seal()
    elif sys.argv[1]=='launch':
        tmp=Path(sys.argv[2])
        launch(tmp,check(tmp),list(map(int,sys.argv[3:])) or [4,1,2,3,0])
    else:print('Review plan.md before running. No requests sent.')
