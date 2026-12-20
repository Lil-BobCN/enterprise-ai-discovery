"""Use the project's isolated CLI entry. Write only model replies and audit metadata."""
import json, shutil, sys, time, types
from pathlib import Path
D = Path(__file__).resolve().parent
root = D.parents[2]
sys.path.insert(0,str(root/'docs/advisor-review'))
import entry
def read(file):
    return json.loads((D/file).read_text())
def save(file,obj):
    path=D/file
    path.parent.mkdir(exist_ok=True,parents=True)
    with path.open('x') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)
        f.write('\n')
def digest(p):
    return entry.sha((D/p).read_bytes())

context='这是独立的纯文字对话。只用对话里的信息直接作答，不查看工作区，不使用任何工具。'
advisor=entry.MODEL
reviewer='gpt-5.6-sol'
def valid(t, prompts, model):
    a=t['audit']
    return bool(t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines']
      and not t['nonmessage_items'] and t['thread_hash'] and t['prompt_sha256']==entry.sha(prompts[-1])
      and t['input_bytes']==len(prompts[-1].encode()) and t['messages'] and t['messages'][-1]['phase']=='final_answer'
      and t['messages'][-1]['text'].strip() and all(a.get(k) for k in ('found','same_workdir','empty_after','inputs_match'))
      and a['cli_version']==entry.VERSION.split()[-1] and a['provider']=='custom' and a['model']==[model]
      and a['effort']==[entry.EFFORT] and a['turns']==len(prompts) and a['subagents']==['disabled']
      and a['logged_prompt_hashes']==list(map(entry.sha,prompts)) and not a['injected_markers']
      and not a['calls'] and not a['compactions'])
def routed(routes,model,count):
    return len(routes)>=count and all(r['request_model']==model and r['model']==model.split('/')[-1]
           and r['status_code']==200 for r in routes)

def session(path,model,prompts,seal=None):
    import run
    assert not (D/path).exists()
    m=types.ModuleType('isolated')
    exec(compile(Path(entry.__file__).read_text(),'entry','exec'),m.__dict__)
    m.MODEL=model
    original=m.argv
    def argv(*args):
        v=original(*args)
        return v[:-1]+['-c','developer_instructions='+json.dumps(context,ensure_ascii=False),v[-1]]
    m.argv=argv
    space=entry.new_space()
    row=dict(context=context,model=model,catalog=digest(run.catalog),seal=seal,ok=False,turns=[])
    thread=None
    try:
        for i,p in enumerate(prompts):
            tid,t=m.turn(space,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                         p,prompts[:i],space/f'private{i}',thread,timeout=180)
            row['turns'].append(dict(prompt=p,**t))
            for pause in (.5,1,2,4):
                time.sleep(pause)
                r=row['routes']=[{k:v for k,v in x.items() if k!='provider_id'} for x in run.routes(tid)] if tid else []
                if len(r)>i:break
            if not (tid and (not thread or tid==thread) and valid(t,prompts[:i+1],model) and routed(r,model,i+1)):
                break
            thread=tid
        else:row['ok']=True
    except Exception as ex:
        row['exception']=type(ex).__name__
    finally:
        save(path,row)
        shutil.rmtree(space)
    print(path,row['ok'],len(row['turns']),row.get('exception',''),flush=True)
    return row['ok']
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        a=pool.submit(session,'check/a.json',advisor,['我有一把蓝伞，想给它写个失物招领。怎么说？','刚看了眼，是绿色的。帮我改一下。'])
        b=pool.submit(session,'check/b.json',reviewer,['失物启事说找红雨伞，拾到的是白帽子。两者相符吗？简短说理由。'])
        print(a.result(),b.result())
