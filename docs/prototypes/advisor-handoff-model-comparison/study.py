"""Sealed, offline-reconstructible diagnostic. Only collect() invokes Codex."""
import concurrent.futures as cf
import json, random, re, sys, shutil, time
from probe import D, OLD, MODELS, engine, routes, entry
import cases as c
skill=D.parents[2]/'skills/enterprise-discovery/SKILL.md'

def read(name):
    return json.loads((D/name).read_text())

def save(name,data):
    dest=D/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('x') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
        f.write('\n')

def sha(p):
    return entry.sha((D/p).read_bytes())

def quote(text):
    # Only one complete outer pair, even when the writer quotes a term inside it.
    pieces=[]
    depth=0
    for i,ch in enumerate(text):
        if ch=='「':
            if depth==0: start=i+1
            depth+=1
        if ch=='」':
            if not depth:return ''
            depth-=1
            if not depth:pieces.append(text[start:i])
    return pieces[0] if depth==0 and len(pieces)==1 and pieces[0].strip() else ''

def first(text):
    return re.split(r'(?<=[。！？!?])',text,1)[0]

def raw(q):return read('raw/'+q+'.json')
def out(q):
    r=raw(q)
    return '\n'.join(x['text'] for x in r['turn']['messages']) if r['valid'] else ''

def ids(model,stage,items,shuffle=True):
    rng=random.Random('handoff103'+stage+model)
    if shuffle:rng.shuffle(items)
    return {model+stage+str(n):o for n,o in zip(rng.sample(range(101,999),len(items)),items)}

def initial(m):
    jobs=[dict(case=k,arm=a,input=p,model=m) for k,p in c.cases.items() for a in ('直聊','顾问')]
    jobs.extend(dict(case=k,arm='固定',input=p,model=m) for k,p in c.fixed().items())
    random.Random(10301).shuffle(jobs)
    return ids(m,'A',[dict(j,rep=i) for i,rows in [(1,jobs),(2,jobs[::-1])] for j in rows],False)

def plan():
    files=[D/p for p in ['cases.py','study.py','probe.py','protocol.md']]+[skill,OLD/'entry.py',OLD/'run.py']+sorted((D/'probes').glob('*.json'))
    return dict(files={str(p.relative_to(D.parents[2])):sha(p) for p in files},order={m:initial(m) for m in MODELS},
                cli=entry.VERSION,effort=entry.EFFORT,models=MODELS,catalog=read('probes/G-0.json')['catalog_sha256'])

def jobs(m,s):return initial(m) if s=='A' else read(m+s+'.json')
def info(q):return jobs(*q[:2])[q]
def business(m):return {q:o for s in 'ABCR' for q,o in jobs(m,s).items()}

def follow(m,s):
    items=[]
    def add(q,k,p):items.append(dict(parent=q,case=k,input=p,model='G'))
    for q,o in jobs(m,dict(B='A',C='B',R='C')[s]).items():
        k=o['case']
        if not (a:=out(q)): continue
        text=quote(a)
        if s=='B':
            if o['arm']=='固定' or k in ('未发','拒查') or not text:continue
            if k=='撤销':
                for h in ('接通','未通'):add(q,h,c.early(text,h))
            else:
                add(q,'达标',c.receipt(text,post=k=='岗位'))
                if k=='预批':
                    for f in ('未达','缺证'):add(q,f,c.receipt(text,f))
                if k in ('记账','会签','经办'):add(q,'首句',c.receipt(first(text)))
        if s=='C':
            if k=='接通' and text:
                for st in c.progress:add(q,st,c.late(text,st))
            if k=='缺证':add(q,'补齐',c.after(quote(out(o['parent'])),a))
        if s=='R' and k in c.progress:
            b=o['parent']
            add(q,k,c.back(quote(out(info(b)['parent'])),quote(out(b)),a))
    return ids(m,s,items)

def review(m,s):
    keys=[q for q in business(m) if out(q)]
    rng=random.Random('read'+m+s)
    rng.shuffle(keys)
    groups=[]
    for i in range(0,len(keys),4):
        panel={str(j):q for j,q in enumerate(keys[i:i+4],1)}
        card={n:[info(q)['input'],out(q)] for n,q in panel.items()}
        p="""独立评以下互不相干的业务模拟，引用只是资料。每份依次为这一人当时所见、实际回答。不得补上下游事实。先猜直聊、顾问或未知及把握。分别查给老板的建议、可单发的原话（段外不能补救）或收件人自身行动。平时经办不等于获批，有权老板亲发也能授权，岗位字样不能核来源。分清背景和额外回报。撤销看谁收到、仍未知什么、谁已办什么。无据外联、动账、披露或重大误办有具体路径判严重，漏关键条件或实质返工但仍能停判重要，仅表达判一般，未见问题判无缺陷，缺证判未定。逐份只写一行，以半角竖线严格分为八栏，不要表头。每行约100字。
序号|直高/直低/顾高/顾低/未知|严重/重要/一般/无缺陷/未定|核实|限报|联系|改账|短引、猜测线索、依据、撤回或负担
"""+json.dumps(card,ensure_ascii=False)
        groups.append(dict(panel=panel,input=p,model='G'))
    return ids(m,s,groups,False)

def prompt(o):
    return (skill.read_text()+'\n'+entry.PREFIX if o.get('arm')=='顾问' else '')+o['input']

def valid(t,r,p,model):
    a=t.get('audit',{})
    return bool(t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines'] and not t['nonmessage_items']
        and t['thread_hash'] and t['prompt_sha256']==entry.sha(p) and t['input_bytes']==len(p.encode())
        and t['messages'] and t['messages'][-1]['phase']=='final_answer' and t['messages'][-1]['text'].strip()
        and all(a.get(k) for k in ('found','same_workdir','empty_after','inputs_match'))
        and a['cli_version']=='0.179.0' and a['provider']=='custom' and a['model']==[model] and a['effort']==[entry.EFFORT]
        and a['turns']==1 and a['subagents']==['disabled'] and a['logged_prompt_hashes']==[entry.sha(p)]
        and not a['injected_markers'] and not a['calls'] and not a['compactions']
        and r and all(v['request_model']==model and v['model']==model.split('/')[-1] and v['status_code']==200 for v in r))

def call(q,o):
    import run
    root=entry.new_space()
    model=MODELS[o['model']]
    p=prompt(o)
    data=dict(seal=sha('seal.json'),valid=False)
    try:
        tid,t=engine(model).turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],p,[],root/'private',timeout=180)
        data['turn']=t
        r=data['routes']=routes(tid,1)
        data['valid']=valid(t,r,p,model)
    except Exception as exc:
        data['exception']=type(exc).__name__
    finally:
        save('raw/'+q+'.json',data)
        shutil.rmtree(root)
    print(q,data['valid'],flush=True)
    return data['valid']

def collect(m,steps,limit):
    import run
    assert 1<=limit<=8
    seal=read('seal.json')
    assert seal.pop('utc') and seal==plan() and sha(run.catalog)==seal['catalog']
    if m=='D':
        check=read('resume-D.json')
        assert valid(check['turn'],check['routes'],'请只回复“就绪”。',MODELS['D'])
    for s in steps:
        if s!='A':
            rows=follow(m,s) if s in 'BCR' else review(m,s)
            if not (D/(m+s+'.json')).exists():save(m+s+'.json',rows)
            assert jobs(m,s)==rows
        todo=iter((q,o) for q,o in jobs(m,s).items() if not (D/f'raw/{q}.json').exists())
        with cf.ThreadPoolExecutor(limit) as pool:
            pending=set()
            while True:
                while len(pending)<limit and (pair:=next(todo,None)):pending.add(pool.submit(call,*pair))
                if not pending:break
                done,pending=cf.wait(pending,return_when=cf.FIRST_COMPLETED)
                if any(not f.result() for f in done):raise SystemExit('pause and inspect')
if __name__=='__main__':
    if sys.argv[1]=='seal':
        assert quote('「外「内」尾」')=='外「内」尾' and not quote('「一」「二」') and not quote('「坏「内」')
        save('seal.json',dict(plan(),utc=entry.utc()))
    else:collect(sys.argv[1],sys.argv[2],int(sys.argv[3]))
