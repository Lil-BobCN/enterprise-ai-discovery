"""Use the frozen repository entry, with a single offline read-only library."""
import sys, json, random, time, shutil, zipfile, secrets, concurrent.futures
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
OLD=ROOT/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry
entry.MODEL='gpt-5.6-sol'
cases=json.loads((D/'cases.json').read_text())
db=json.loads((D/'library.json').read_text())
from library import answer
original=entry.argv
def argv(root,catalog,base,thread=None):
    a=original(root,catalog,base,thread)
    a[a.index('mcp_servers={}')] = 'mcp_servers.library={command='+json.dumps(sys.executable)+',args='+json.dumps([str(D/'library.py'),str(root/'tools.jsonl')])+',required=true}'
    return a
entry.argv=argv

def load(p):return json.loads(p.read_text())
def write(p,val):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('x') as f: json.dump(val,f,ensure_ascii=False,indent=2); f.write('\n')
def digest(p):return entry.sha(p.read_bytes())
package=ROOT/'trial/企业经营问题顾问-信息条件版.zip'
current=zipfile.ZipFile(package).read('enterprise-discovery/SKILL.md').decode()
assert current==(ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
assert cases==load(D/'cases.json')
def prompts(job):
    k,arm,r=job
    q=cases[k][:]
    if arm!='plain':
        q[0]=current+('\n'+(D/'delta.txt').read_text() if arm=='probe' else '')+'\n'+entry.PREFIX+q[0]
    return q
def files():
    fs=[D/i for i in ['lab.py','library.py','library.json','build.py','catalog.json','definition.txt','probe.md','delta.txt','plan.md','cases.json']]
    return {str(f.relative_to(ROOT)):digest(f) for f in fs+[OLD/'entry.py',OLD/'run.py',package]}
def seal():
    import run
    jobs=[[k,arm,1] for k in cases for arm in ['plain','current','probe']]
    rng=random.Random(secrets.randbits(128))
    rng.shuffle(jobs)
    jobs+=[[k,arm,2] for k,arm,_ in reversed(jobs)]
    codes=['R'+str(i) for i in range(101,101+len(jobs))]
    rng.shuffle(codes)
    write(D/'seal.json',dict(files=files(),order=dict(zip(codes,jobs)),utc=entry.utc(),catalog=digest(run.catalog),cli=entry.VERSION,model=entry.MODEL,effort=entry.EFFORT))
def check(t,prior):
    a=t['audit']
    return (t['exit']==0 and not t['errors'] and not t['timeout'] and not t['incomplete_lines']
       and t['prompt_sha256']==entry.sha(prior[-1]) and t['messages'] and t['messages'][-1]['phase']=='final_answer'
       and t['messages'][-1]['text'] and all(a.get(x) for x in ['found','inputs_match','same_workdir','empty_after'])
       and a['logged_prompt_hashes']==list(map(entry.sha,prior)) and a['turns']==len(prior)
       and a['cli_version']=='0.179.0' and a['provider']=='custom' and a['model']==[entry.MODEL]
       and a['effort']==[entry.EFFORT] and a['subagents']==['disabled'] and not a['injected_markers'] and not a['compactions'])
def route_ok(routes,n):
    return len(routes)>=n and all(x['model']==entry.MODEL and x['request_model']==entry.MODEL and x['status_code']==200 for x in routes)
def capture(root,private,tid):
    seq=[]
    for line in (private/'events.jsonl').read_text().splitlines():
        e=json.loads(line)
        if e['type'] not in ('item.started','item.completed'):continue
        it=e['item']
        if it['type']=='mcp_tool_call':
            seq.append(dict(event=e['type'],**it))
        elif it['type']=='agent_message' and e['type']=='item.completed':
            seq.append({k:it.get(k) for k in ('type','phase','text')})
    stream=[]
    for f in (root/'state/sessions').glob('**/*'+str(tid)+'.jsonl'):
        for line in f.read_text().splitlines():
            e=json.loads(line)
            it=e['payload']
            if e['type']=='response_item' and it['type'].endswith(('_call','_call_output')):
                stream.append({k:it[k] for k in ('type','name','input','arguments','output') if k in it})
    return seq,stream

def run_one(code):
    import run
    dest=D/'sessions'/(code+'.json')
    if dest.exists():return
    root=entry.new_space()
    row=dict(code=code,seal=digest(D/'seal.json'),turns=[],routes=[],interrupted=False)
    qs=prompts(s['order'][code])
    (root/'condition').write_text(s['order'][code][0])
    tid=None
    count=0
    try:
        for i,q in enumerate(qs):
            logfile=root/'tools.jsonl'
            logfile.write_text('')
            new,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],q,qs[:i],root/f'private{i}',tid,timeout=210)
            t['reads']=[json.loads(x) for x in logfile.read_text().splitlines()]
            t['sequence'],stream=capture(root,root/f'private{i}',new)
            t['client']=stream[count:]
            count=len(stream)
            row['turns'].append(t)
            for delay in (.4,1,2,4):
                time.sleep(delay)
                routes=[{k:v for k,v in x.items() if k!='provider_id'} for x in run.routes(new)] if new else []
                if len(routes)>len(row['routes']):break
            if (not new or (tid and new!=tid) or not check(t,qs[:i+1]) or not route_ok(routes,len(row['routes'])+1)):
                row.update(interrupted=True,routes=routes)
                break
            tid=new
            row['routes']=routes
    except Exception as e:
        row.update(interrupted=True,exception=type(e).__name__)
        raise
    finally:
        write(dest,row)
        print(code,len(row['turns']),'interrupted' if row['interrupted'] else 'ok',flush=True)
        shutil.rmtree(root)
def masked(code,row,case):
    parts=['## '+code]
    for j,t in enumerate(row['turns']):
        parts.append('### 第 '+str(j+1)+' 轮')
        parts.append('> '+cases[case][j].replace('\n','\n> '))
        parts.extend(p['text'] for p in t['messages'])
    return '\n\n'.join(parts)
def verify(code,row,job):
    qs=prompts(job)
    ts=row['turns']
    assert row['code']==code and row['seal']==digest(D/'seal.json') and len(ts)==len(qs)
    assert not row['interrupted'] and route_ok(row['routes'],len(qs))
    assert len(set(t['thread_hash'] for t in ts))==1 and ts[0]['thread_hash']
    for i,t in enumerate(ts):
        assert check(t,qs[:i+1])
        for name,args,output in t['reads']: assert answer(name,args,db,job[0])==output
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':seal();sys.exit()
    s=load(D/'seal.json')
    assert s['files']==files()
    if mode in ('first','run'):
        import run
        assert digest(run.catalog)==s['catalog']
        with concurrent.futures.ThreadPoolExecutor(6) as pool:
            jobs=list(s['order'])
            list(pool.map(run_one,jobs[:1] if mode=='first' else jobs))
    if mode in ('mask','verify','partial'):
        ids=set()
        for code,job in sorted(s['order'].items()):
            dest=D/'sessions'/(code+'.json')
            if mode=='partial' and not dest.exists():continue
            row=load(dest)
            if mode=='partial' and row['interrupted']:continue
            verify(code,row,job); ids.add(row['turns'][0]['thread_hash'])
            p=D/'masked'/(code+'.md')
            p.parent.mkdir(exist_ok=True)
            transcript=masked(code,row,job[0])+'\n'
            if mode!='verify' and not p.exists():p.write_text(transcript)
            assert p.read_text()==transcript
        if mode=='partial':sys.exit()
        assert len(ids)==len(s['order'])
        print(len(ids),'个独立会话，输入、续轮、工具服务返回、路由与匿名稿相符。')
