"""Run sealed test inputs via the repository's Codex CLI entry. Never overwrite a session."""
import json, sys, pathlib, os, tomllib, sqlite3, random, shutil, time, subprocess, zipfile
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import entry
P=pathlib.Path(__file__).resolve().parent
home=pathlib.Path.home()
catalog=home/'.codex/cc-switch-model-catalog.json'
provider=tomllib.loads((home/'.codex/config.toml').read_text())['model_providers']['custom']
assert provider['base_url']=='http://127.0.0.1:15721/v1'
def write(path,value):
    with path.open('x') as f: json.dump(value,f,ensure_ascii=False,indent=2); f.write('\n')
def get(path):return json.loads(path.read_text())
def routes(tid):
    dbpath=home/'.cc-switch/cc-switch.db'
    with closing(sqlite3.connect(dbpath.as_uri()+'?mode=ro',uri=True,timeout=10)) as db:
        db.row_factory=sqlite3.Row
        return [dict(row) for row in db.execute("""select provider_id,model,request_model,status_code,input_tokens,
          output_tokens,cache_read_tokens,created_at from proxy_request_logs
          where app_type='codex' and session_id in (?,?) order by created_at,rowid""",(tid,'codex_'+tid))]
def load(batch):
    folder=P/batch
    cases=get(folder/'cases.json')
    variants=get(folder/'variants.json') if (folder/'variants.json').exists() else {}
    if batch!='prototype':
        for k,data in [('old',subprocess.check_output(['git','show','018372f:trial/企业经营问题顾问-试用版.zip'])),('new',(P.parents[1]/'trial/企业经营问题顾问-信息条件版.zip').read_bytes())]:
            import io
            variants[k]=zipfile.ZipFile(io.BytesIO(data)).read('enterprise-discovery/SKILL.md').decode()
    return cases,variants
def jobs(batch,cases):
    rows=[(n,k,r) for r in (1,2) for n,(keys,_) in cases.items() for k in keys]
    random.Random(20261220).shuffle(rows)
    return rows
def main(batch):
    folder=P/batch
    cases,variants=load(batch)
    order=jobs(batch,cases)
    out=P/'sessions'/batch
    out.mkdir(parents=True,exist_ok=True)
    files=[P/'entry.py',P/'run.py',folder/'cases.json',folder/'plan.md']
    if (folder/'variants.json').exists(): files.append(folder/'variants.json')
    seal=dict(files={str(f.relative_to(P)):entry.sha(f.read_bytes()) for f in files},versions={k:entry.sha(v) for k,v in variants.items()},order=[list(t) for t in order],catalog=entry.sha(catalog.read_bytes()),cli=entry.VERSION,model=entry.MODEL,effort=entry.EFFORT)
    log=folder/'seal.json'
    if not log.exists():write(log,dict(seal,utc=entry.utc()))
    assert all(get(log)[k]==v for k,v in seal.items())
    def run(row):
        name,k,r=row
        dest=out/f'{name}-{k}-{r}.json'
        if dest.exists():return
        inputs=cases[name][1][:]
        if k!='plain':inputs[0]=variants[k]+'\n'+entry.PREFIX+inputs[0]
        root=entry.new_space()
        result=dict(case=name,variant=k,repeat=r,seal=entry.sha(log.read_bytes()),turns=[])
        thread=None
        try:
            for i,prompt in enumerate(inputs):
                tid,turn=entry.turn(root,catalog,provider['base_url'],provider['experimental_bearer_token'],prompt,inputs[:i],root/f'private{i}',thread,timeout=150)
                result['turns'].append(turn)
                time.sleep(.25)
                result['routes']=routes(tid)
                a=turn['audit']
                if not (tid and (not thread or tid==thread) and turn['exit']==0 and turn['messages'] and a['found'] and a['inputs_match'] and a['empty_after'] and a['model']==[entry.MODEL] and a['effort']==['max'] and not a['injected_markers'] and not a['compactions'] and a['subagents']==['disabled'] and any(x['model']=='deepseek-flash' and x['status_code']==200 for x in result['routes'])):
                    result['interrupted']=i+1
                    break
                thread=tid
        except Exception as exc:result['exception']=type(exc).__name__
        finally:
            write(dest,result)
            print(dest.stem,len(result['turns']),result.get('interrupted'),result.get('exception'),flush=True)
            shutil.rmtree(root)
    if sys.argv[2:]==['first']:run(order[0])
    else:
        with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(run,order))
if __name__=='__main__':main(sys.argv[1])
