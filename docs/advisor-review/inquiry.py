"""Two-stage disclosure: read the isolated dialogue, record the card choices, resume it."""
import json,os,sys,shutil,tempfile,random,pathlib,time
from concurrent.futures import ThreadPoolExecutor
import run,entry
p=run.P/'inquiry'
out=run.P/'sessions/inquiry'
out.mkdir(exist_ok=True)
q=run.get(p/'cases.json')
_,v=run.load('comparison')
order=[f'{k}-{i}' for i in [1,2] for k in ['new','old','plain']]
random.Random(82).shuffle(order)
seal=p/'seal.json'
files=[run.P/'entry.py',run.P/'run.py',run.P/'inquiry.py',p/'plan.md',p/'cases.json']
base=dict(order=order,files={str(f.relative_to(run.P)):entry.sha(f.read_bytes()) for f in files},versions={k:entry.sha(s) for k,s in v.items()},catalog=entry.sha(run.catalog.read_bytes()),model=entry.MODEL,effort=entry.EFFORT,cli=entry.VERSION)
if not seal.exists():run.write(seal,dict(base,utc=entry.utc()))
assert all(run.get(seal)[k]==val for k,val in base.items())
local=run.P.parents[1]/'.inbox/rewrite/context'
local.mkdir(mode=0o700,exist_ok=True)
def execute(key):
    k,r=key.split('-')
    state=local/key
    if (out/(key+'.json')).exists():return
    if not state.exists():
        if sys.argv[1]!='1':return
        root=entry.new_space()
        tid=None
        hist=[]
        rec=dict(case='inquiry',variant=k,repeat=int(r),seal=entry.sha(seal.read_bytes()),turns=[],inputs=[])
        inp=q['opening']
    else:
        ctx=run.get(state)
        root=pathlib.Path(ctx['root'])
        tid,hist,rec=ctx['tid'],ctx['hist'],ctx['rec']
        if len(hist)+1!=int(sys.argv[1]):return
        choice=run.get(p/('round'+str(len(hist)+1)+'.json'))[key]
        rec.setdefault('decisions',[]).append(choice)
        if not choice[0]:
            run.write(out/(key+'.json'),rec)
            shutil.rmtree(root);state.unlink();return
        inp=''.join(q[c] for c in choice[0])
    rec['inputs'].append(inp)
    prompt=(v[k]+'\n'+entry.PREFIX if not hist and k!='plain' else '')+inp
    thread,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],prompt,hist,root/('private'+str(len(hist))),tid,timeout=150)
    rec['turns'].append(t);time.sleep(.35)
    rec['routes']=run.routes(thread)
    a=t['audit']
    if not(thread and (not tid or tid==thread) and t['exit']==0 and t['messages'] and a.get('inputs_match') and not a['injected_markers'] and a['empty_after'] and a['model']==[entry.MODEL] and a['effort']==['max'] and any(row['status_code']==200 and row['model']=='deepseek-flash' for row in rec['routes'])):
        rec['interrupted']=len(hist)+1
    hist.append(prompt)
    run.write(p/f'{key}-t{len(hist)}.json',{'input':inp,'turn':t})
    if len(hist)==3 or rec.get('interrupted'):
        run.write(out/(key+'.json'),rec);shutil.rmtree(root);state.unlink(missing_ok=True)
    else:
        state.write_text(json.dumps(dict(root=str(root),tid=thread,hist=hist,rec=rec)))
    print(key,len(hist),rec.get('interrupted'),flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(execute,order))
