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

def session(name,k,lines,folder='raw',interactive=False):
    out=P/folder/(name+'-'+k)
    out.mkdir(parents=True,exist_ok=False)
    root=entry.new_space()
    thread=None
    previous=[]
    try:
        for i,line in enumerate(lines):
            prompt=(P/(k+'.md')).read_text()+'\n'+entry.PREFIX+line if not i else line
            tid,r=entry.turn(root,catalog,provider['base_url'],provider['experimental_bearer_token'],prompt,previous,root/str(i),thread,180)
            r.update(input=line,routes=[{j:v for j,v in row.items() if j!='provider_id'} for row in routes(tid)] if tid else [],catalog=entry.sha(catalog.read_bytes()))
            write(out/f'{i+1}.json',r)
            print(name,k,i+1,r['exit'],flush=True)
            a=r['audit']
            if not (tid and (not thread or tid==thread) and r['exit']==0 and r['messages'] and a.get('inputs_match') and a['empty_after'] and not a['calls'] and not a['compactions'] and not a['injected_markers'] and a['model']==[entry.MODEL]):
                print('STOP',name,k,flush=True)
                break
            previous.append(prompt)
            thread=tid
            if interactive:
                print('\n'.join(m['text'] for m in r['messages']),flush=True)
                if i==7:break
                key=input('card> ').strip()
                if key=='stop':break
                if key=='pending':line='我还得等财务回话。'
                elif key=='other':line=input('business text> ')
                else:line=get(P/'hotel/cards.json')[key]
                write(out/f'choice{i+1}.json',dict(key=key,why=input('reason> ')))
                lines.append(line)
    finally:
        shutil.rmtree(root)
def batch(cases,folder='raw',workers=3):
    jobs=[(name,k,lines,folder) for i,(name,lines) in enumerate(cases.items()) for k in ('ABC'[i%3:]+'ABC'[:i%3])]
    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(lambda args:session(*args),jobs))
if __name__=='__main__':
    if sys.argv[1]=='fixed':batch(get(P/'fixed.json'))
    if sys.argv[1]=='natural':
        for k in 'BCA':session('natural',k,[(P/'hotel/start.txt').read_text()],interactive=True)
