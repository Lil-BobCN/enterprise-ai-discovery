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

new=old+'涉及按记录办理，先分清要判资格还是填确数。已核准的上下限足以定资格就直接答，填数才需要全批确数。依据不足时先说待核的事，再从获准资料按编号对上规则指定的事件和界限，有工具就实际运行比较，按原记录反查例外、空项和总数。核到足以支持该项决定再报可照办的话，仍缺的只请人补关键事实。'
assert original.count(old)==1
versions={'A':original,'B':original.replace(old,new)}
M=D/'mall'
def cases():
    s=(M/'start.txt').read_text()
    q='考核表上的实际及时率填多少？'
    h=read(M/'history.json')[0]['input']
    for k in ['44','45']:
        fs={p.name:p.read_text() for p in (M/k).iterdir()}
        yield 'desk'+k,[s],fs
        yield 'attach'+k,[h if k=='44' else h.replace('M45,16:20','M45,15:59')],{}
        yield 'known'+k,[(M/f'known{k}.txt').read_text()],{}
        if k=='44':
            a='验收簿.csv'
            for i,t in enumerate([s,s.replace('在各自截止前','不晚于各自截止时刻')]):
                yield 'eq'+str(i),[t],{**fs,a:(M/'edge.csv').read_text()}
            yield 'late',[s],{**fs,a:fs[a].replace('M47,16:20','M47,15:59')}
        else:
            for i,w in enumerate(['至少','恰好']):
                yield 'bound'+str(i),[s.replace(q,'').replace('这个月',f'设备主管核准{w}45项在截止前通过商场验收。这个月'),q],fs
def pair(folder,key,questions,fs):
    import run
    for arm in ('AB' if sum(key.encode())%2 else 'BA'):
        dest=folder/(key+arm+'.json')
        if dest.exists():continue
        root=e.new_space()
        for name,v in fs.items():(root/'work'/name).write_text(v)
        seq=[];tid=None; rows=[]
        try:
            for n,v in enumerate(questions,1):
                prompt=(versions[arm]+'\n'+e.PREFIX if n==1 else '')+v
                private=root/f'private{n}'
                row=dict(prompt=prompt,visible=v,events=[],tools=[],routes=[],ok=False)
                rows.append(row)
                thread,t=engine(fs).turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],prompt,seq,private,tid,timeout=200)
                row['turn']=t
                record(root,private,thread,row)
                seq.append(prompt)
                for delay in (.5,1,2,4):
                    time.sleep(delay)
                    row['routes']=[{k:x[k] for k in ('request_model','model','status_code')} for x in run.routes(thread)] if thread else []
                    if len(row['routes'])>=n:break
                row['ok']=bool((not tid or tid==thread) and valid(row,seq,fs))
                if not row['ok']:break
                tid=thread
        except Exception as exc:row['exception']=type(exc).__name__
        finally:
            put(dest,dict(fs=fs,rows=rows))
            shutil.rmtree(root)
        print(dest.name,row['ok'],flush=True)
        if not row['ok']:raise RuntimeError(dest.name)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda c:pair(D/'raw',*c),cases()))
