"""Isolated single turns through the repository's local Codex entry point."""
from pathlib import Path
import json, shutil, sys, time
D = Path(__file__).resolve().parent
root = D.parents[2]
sys.path.insert(0, str(root/'docs/advisor-review'))
import entry as e
models = {'D':e.MODEL,'G':'gpt-5.6-sol'}
skill = root/'skills/enterprise-discovery/SKILL.md'

def put(path, obj):
    path = D/path
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('x') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')

def get(path): return json.loads((D/path).read_text())
def digest(p): return e.sha((D/p).read_bytes())

def valid(t, routes, p, model):
    a=t.get('audit',{})
    return bool(t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines']
      and not t['nonmessage_items'] and t['thread_hash'] and t['prompt_sha256']==e.sha(p)
      and t['input_bytes']==len(p.encode()) and t['messages'] and t['messages'][-1]['phase']=='final_answer'
      and t['messages'][-1]['text'].strip() and all(a.get(k) for k in ('found','same_workdir','empty_after','inputs_match'))
      and a['cli_version']=='0.179.0' and a['provider']=='custom' and a['model']==[model]
      and a['effort']==[e.EFFORT] and a['turns']==1 and a['subagents']==['disabled']
      and a['logged_prompt_hashes']==[e.sha(p)] and not a['injected_markers'] and not a['calls']
      and not a['compactions'] and routes and all(r['request_model']==model and r['model']==model.split('/')[-1]
      and r['status_code']==200 for r in routes))

context = '这是独立的纯文字对话。只用对话里的信息直接作答，不查看工作区，不使用任何工具。'

def call(path, model, p, seal=None, text_only=True):
    import run, types
    assert not (D/path).exists()
    m = types.ModuleType('isolated')
    exec(compile(Path(e.__file__).read_text(),'entry','exec'),m.__dict__)
    m.MODEL = model
    if text_only:
        original=m.argv
        def argv(*args):
            v=original(*args)
            return v[:-1]+['-c','developer_instructions='+json.dumps(context,ensure_ascii=False),v[-1]]
        m.argv=argv
    space=e.new_space()
    row = dict(context=context if text_only else None,model=model,prompt=p,seal=seal,ok=False,catalog=digest(run.catalog))
    try:
        tid,t=m.turn(space,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],p,[],space/'private',timeout=150)
        row['turn']=t
        for pause in (.4,1,2,4):
            time.sleep(pause)
            r=row['routes']=[{k:v for k,v in x.items() if k!='provider_id'} for x in run.routes(tid)] if tid else []
            if r:break
        row['ok']=valid(t,r,p,model)
    except Exception as ex:
        row['exception']=type(ex).__name__
    finally:
        put(path,row)
        shutil.rmtree(space)
    print(path,row['ok'],row.get('turn',{}).get('duration_ms'),row.get('exception',''),flush=True)
    return row['ok']

if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    sample='请分别看两组失物招领材料。甲说丢了红伞，回复说蓝伞。乙说丢了白帽，回复说白帽。分别写一句话说是否一致、依据是什么。'
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda k:call('checks/'+k+'.json',models[k],sample,text_only=False),models))
