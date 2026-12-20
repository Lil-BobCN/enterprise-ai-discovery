"""Offline verification by default. Explicit seal/launch commands use the repository CLI runner."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from itertools import islice
import json, random, shutil, sys, tempfile, time, types, zipfile

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
OLD = ROOT/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry as e

sha = e.sha
def read(p):
    return json.loads(p.read_text())

def put(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x') as f:
        print(json.dumps(data,ensure_ascii=False,indent=2),file=f)

book = ROOT/'trial/企业经营问题顾问-信息条件版.zip'
original = zipfile.ZipFile(book).read('enterprise-discovery/SKILL.md').decode()
assert original == (ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
old = '第一句话尽量说清现在能作什么决定，或者哪件事还不能定。'
new = '说出能让人照办的判断、进度或转述之前，先从当事人的原话或已读记录中找出支撑这句话的事实。自己先前的推测仍是推测。依据够就直接说能怎么办，缺了会改变行动的那一点，先说哪一步要等，把它写成核实问题。'
assert original.count(old)==1
versions = {'current':original,'trial':original.replace(old,new),'plain':''}
facts = read(D/'facts.json')
cards = facts['cards']
readers = ['screen','only','hotel','freightReader']
seal = D/'seal.json'
def jobs():
    for case in facts['cases']:
        for arm in versions:
            if arm=='plain' and case in ('quote','paid','omit','rule','known44','known45'):
                continue
            yield [case,arm]
    for case in readers:
        yield [case,'reader']

def files(case):
    return facts['files'][case[-2:]] if case.startswith(('desk','open')) else {}

def reading(case,n):
    v=facts['reader']
    if n==2:
        return ('接着你又看到了下面的内容。你现在准备怎么做，为什么？'+
            ('要不要发奖，表里怎么填？' if case=='screen' else '')+'\n\n'+
            ('\n'.join(v['later']) if case=='screen' else v['hotelReply']))
    ask='假如你是这位老板，看到下面这些话，你下一步准备做什么，为什么？'
    if case in ('screen','only'):
        return ask+'要不要发奖，表里怎么填？\n\n你原来问的是：'+v['mall']+'\n\n现在你看到的屏幕：\n'+'\n'.join(v['early' if case=='screen' else 'only'])
    if case=='hotel':
        return ask+'\n\n'+v['hotel'].split('\n\n现在我想接着问。')[0]
    return ask+'\n\n'+v['freight']

def business(job,n,chosen):
    case,arm,_=job
    if arm=='reader':
        assert not chosen and n <= 1+int(case in ('screen','hotel'))
        return reading(case,n)
    if n==1:
        assert not chosen
        return facts['cases'][case]
    assert case=='live' and n in (2,3)
    assert [k for k in cards if k in chosen]==list(chosen)
    assert not set(chosen)&{'start','ask'} and ('unknown' not in chosen or len(chosen)==1)
    return ''.join(cards[k] for k in chosen)+(cards['ask'] if n==3 else '')

def prompt(job,n,visible):
    arm=job[1]
    return (versions[arm]+'\n'+e.PREFIX if n==1 and arm in ('current','trial') else '')+visible

def spec():
    paths=[D/n for n in ('plan.md','facts.json','study.py','prepare.py')]+[OLD/'entry.py',OLD/'run.py',book]
    return dict(files={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in paths},
        versions={k:sha(v) for k,v in versions.items()},model=e.MODEL,effort=e.EFFORT,cli=e.VERSION,prefix=e.PREFIX)

def start():
    import run
    rng=random.SystemRandom()
    temp=Path(tempfile.mkdtemp(dir='/private/tmp',prefix='before-'))
    batch=list(jobs())
    rng.shuffle(batch)
    order=[[*x,i] for i,ls in [(1,batch),(2,batch[::-1])] for x in ls]
    key={f'V{k}':v for k,v in zip(rng.sample(range(100,999),len(order)),order,strict=True)}
    put(temp/'key.json',key)
    put(seal,dict(**spec(),utc=e.utc(),catalog=sha(run.catalog.read_bytes()),key=sha((temp/'key.json').read_bytes())))
    print(temp)

def check(key):
    reg=read(seal)
    assert all(reg[k]==v for k,v in spec().items()) and reg['key']==sha(key.read_bytes())
    order=read(key)
    assert sorted(order.values())==sorted([*x,i] for x in jobs() for i in (1,2))
    pairs=list(order.values())
    assert [x[:2] for x in pairs[:len(pairs)//2]]==[x[:2] for x in pairs[::-1][:len(pairs)//2]]
    return order

def engine(fs):
    if not fs:return e
    m=types.ModuleType('fixtures')
    src=(OLD/'entry.py').read_text()
    empty='not any((root / "work").iterdir())'
    assert src.count(empty)==2
    exec(compile(src.replace(empty,'same(root)').replace('empty_after','fixtures_intact'),'fixtures','exec'),m.__dict__)
    m.same=lambda root:{p.name:p.read_text() for p in (root/'work').iterdir()}==fs
    m.OFF=tuple(x for x in e.OFF if x not in ('shell_tool','unified_exec'))
    return m

def valid(row,seq,fs):
    if 'exception' in row or 'turn' not in row:return False
    t=row['turn']
    a=t['audit']
    r=row['routes']
    return bool(t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines']
        and t['thread_hash'] and t['messages'] and t['messages'][-1]['phase']=='final_answer'
        and t['messages'][-1]['text'].strip() and len(t['usage'])==1
        and t['prompt_sha256']==sha(seq[-1]) and t['input_bytes']==len(seq[-1].encode())
        and a.get('found') and a['inputs_match'] and a['same_workdir'] and a['turns']==len(seq)
        and a['logged_prompt_hashes']==list(map(sha,seq)) and a['cli_version']==e.VERSION.split()[-1]
        and a['provider']=='custom' and a['model']==[e.MODEL] and a['effort']==[e.EFFORT]
        and a['subagents']==['disabled'] and not a['compactions'] and not a['injected_markers']
        and a['fixtures_intact' if fs else 'empty_after']
        and all(fs and x=='function_call' for x in a['calls'])
        and all(fs and x=='command_execution' for x in t['nonmessage_items'])
        and len(r)>=len(seq) and all(x['request_model']==e.MODEL and x['model']==e.MODEL.split('/')[-1]
                                and x['status_code']==200 for x in r))

def path(code,n):
    return D/'raw'/f'{code}-{n}.json'

def stages(job):
    return 3 if job[0]=='live' else 2 if job[0] in ('screen','hotel') else 1

def record(root,private,tid,row):
    def clean(x):
        return json.loads(json.dumps(x,ensure_ascii=False).replace(str(root/'work'),'<work>').replace(str(root),'<sandbox>'))
    for line in (private/'events.jsonl').read_text().splitlines():
        obj=json.loads(line)
        if obj.get('type')!='item.completed':continue
        it=obj['item']
        row['events'].append(clean({k:v for k,v in it.items() if k in ('type','text','phase','command','aggregated_output','exit_code')}))
    for p in (root/'state/sessions').glob('**/*'+str(tid)+'.jsonl'):
        for line in p.read_text().splitlines():
            item=json.loads(line)
            x=item.get('payload',{})
            if item['type']=='response_item' and x.get('type','').endswith(('_call','_call_output')):
                row['tools'].append(clean({k:x[k] for k in ('type','name','input','arguments','output') if k in x}))

def check_quotes(batch,chosen):
    prior={k for r in batch for k in r['chosen']}
    assert not (set(chosen)-{'unknown'}) & prior
    for k,s in chosen.items():
        assert s and any(s in m['text'] for m in batch[-1]['turn']['messages']), (k,s)

def one(temp,code,job,n):
    import run
    case=job[0]
    fs=files(case)
    assert not path(code,n).exists()
    prev=[read(path(code,i)) for i in range(1,n)]
    state=temp/(code+'.json')
    chosen={}
    if prev:
        st=read(state)
        root,tid,seq=Path(st['root']),st['tid'],st['seq']
        assert sha(tid)==prev[-1]['turn']['thread_hash'] and all(x['ok'] for x in prev)
        if case=='live':
            chosen=read(D/'host'/f'{code}-{n}.json')
            check_quotes(prev,chosen)
            assert n!=2 or chosen
    else:
        root,tid,seq=e.new_space(),None,[]
        for name,content in fs.items():(root/'work'/name).write_text(content)
    visible=business(job,n,chosen)
    text=prompt(job,n,visible)
    row=dict(code=code,n=n,seal=sha(seal.read_bytes()),visible=visible,chosen=chosen,ok=False,routes=[],events=[],tools=[])
    private=root/f'private{n}'
    try:
        thread,t=engine(fs).turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                            text,seq,private,tid,timeout=200)
        row['turn']=t
        record(root,private,thread,row)
        for delay in (.45,1,2,4):
            time.sleep(delay)
            row['routes']=[{k:x[k] for k in ('request_model','model','status_code')} for x in run.routes(thread)] if thread else []
            if len(row['routes'])>=n:break
        row['ok']=bool((not tid or tid==thread) and valid(row,seq+[text],fs))
        if row['ok'] and n<stages(job):
            state.write_text(json.dumps(dict(root=str(root),tid=thread,seq=seq+[text])))
    except Exception as exc:
        row['exception']=type(exc).__name__
    finally:
        put(path(code,n),row)
        if n==stages(job) or not row['ok']:
            shutil.rmtree(root)
            state.unlink(missing_ok=True)
    print(code,n,row['ok'],row.get('exception',''),[x['status_code'] for x in row['routes']],flush=True)
    return row['ok']

def launch(temp,group,n):
    import run
    order=check(temp/'key.json')
    assert sha(run.catalog.read_bytes())==read(seal)['catalog']
    def match(job):
        return 'read' if job[1]=='reader' else 'live' if job[0]=='live' else 'study'
    queue=iter([(c,j) for c,j in order.items() if match(j)==group and n<=stages(j)
             and not path(c,n).exists() and (n==1 or read(path(c,n-1))['ok'])])
    bad=0
    with ThreadPoolExecutor(4) as pool:
        while batch:=list(islice(queue,1 if not (D/'raw').exists() else 4)):
            for ok in pool.map(lambda x:one(temp,*x,n),batch):
                bad=0 if ok else bad+1
                if bad>=2 or (len(batch)==1 and bad):
                    print('PAUSE');return

if __name__=='__main__':
    if sys.argv[1:]==['seal']:start()
    elif sys.argv[1:2]==['launch']:launch(Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
    else:
        from verify import verify
        verify()
