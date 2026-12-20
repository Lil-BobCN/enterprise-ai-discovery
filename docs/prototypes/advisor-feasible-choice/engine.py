"""Use the frozen repository entry, with a single offline read-only library."""
import sys, json, random, time, shutil, zipfile, secrets, concurrent.futures
from pathlib import Path
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
OLD=ROOT/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry
entry.MODEL='gpt-5.6-sol'
original=entry.argv
def argv(root,catalog,base,thread=None):
    a=original(root,catalog,base,thread)
    a[a.index('mcp_servers={}')] = 'mcp_servers.library={command='+json.dumps(sys.executable)+',args='+json.dumps([str(LIB/'library.py'),str(root/'tools.jsonl')])+',required=true}'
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

def prompt(arm,q):
    a,b=load(D/'change.json')
    assert current.count(a)==1
    return (current if arm==0 else current.replace(a,b))+'\n'+entry.PREFIX+q
LIB=D
def play(dest,arm,condition,q,follow):
    import run
    root=entry.new_space()
    row=dict(turns=[],routes=[],interrupted=False,inputs=[])
    (root/'condition').write_text(condition)
    tid=None
    count=0
    prior=[]
    try:
        for i in range(5):
            row['inputs'].append(q)
            if not i:q=prompt(arm,q)
            logfile=root/'tools.jsonl'
            logfile.write_text('')
            new,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],q,prior,root/f'private{i}',tid,timeout=210)
            prior.append(q)
            t['reads']=[json.loads(x) for x in logfile.read_text().splitlines()]
            t['sequence'],stream=capture(root,root/f'private{i}',new)
            t['client']=stream[count:]
            count=len(stream)
            row['turns'].append(t)
            for delay in (.4,1,2,4):
                time.sleep(delay)
                routes=[{k:v for k,v in x.items() if k!='provider_id'} for x in run.routes(new)] if new else []
                if len(routes)>len(row['routes']):break
            n=len(row['routes'])
            row['routes']=routes
            if not new or (tid and new!=tid) or not check(t,prior) or not route_ok(routes,n+1):
                row['interrupted']=True
                break
            tid=new
            q=follow(row)
            if not q:break
    except Exception as e:
        row.update(interrupted=True,exception=type(e).__name__)
        raise
    finally:
        write(dest,row)
        print(dest.name,len(row['turns']),row['interrupted'],flush=True)
        shutil.rmtree(root)
