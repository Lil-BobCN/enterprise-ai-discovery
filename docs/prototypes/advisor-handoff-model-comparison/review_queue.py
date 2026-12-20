"""Drain the preregistered panels. An isolated timeout never gets a second answer."""
from study import *

def check(q,o):
    r=raw(q)
    if r['valid']:return
    if (D/'resume-G.json').exists() and r['turn']['end'] < read('resume-G.json')['turn']['start']:
        assert q in {'GX269','GX475','GY187','GY259','GY615','GY631','GY796','GY972'} or r['turn']['timeout']
        probe=read('resume-G.json')
        assert valid(probe['turn'],probe['routes'],probe['prompt'],MODELS['G'])
        return
    t=r['turn'];a=t['audit']
    if t['timeout']:
        assert t['duration_ms']>=179900 and not t['errors'] and set(t['nonmessage_items'])<={'tool_call'}
        assert all(a.get(k) for k in ('found','same_workdir','empty_after','inputs_match'))
        assert a['model']==[MODELS['G']] and a['cli_version']=='0.179.0' and a['provider']=='custom'
        assert a['turns']==1 and a['effort']==['max'] and a['subagents']==['disabled']
        assert set(a['calls'])<={'custom_tool_call'} and not a['compactions'] and not a['injected_markers']
        assert a['logged_prompt_hashes']==[entry.sha(prompt(o))]==[t['prompt_sha256']]
        assert all(x['status_code']==200 and x['request_model']==x['model']==MODELS['G'] for x in r['routes'])
        print(q,'timeout, no grade',flush=True)
    else:
        assert a['calls'] and set(a['calls'])=={'custom_tool_call'}
        assert set(t['nonmessage_items'])<= {'tool_call'}
        a['calls']=[];t['nonmessage_items']=[]
        assert valid(t,r['routes'],prompt(o),MODELS[o['model']])
        print(q,'tool event, no grade',flush=True)

def drain(m):
    import run
    record=read('seal.json')
    assert record.pop('utc') and record==plan() and sha(run.catalog)==record['catalog']
    todo=[]
    for s in 'XY':
        groups=review(m,s)
        if not (D/(m+s+'.json')).exists():save(m+s+'.json',groups)
        assert groups==jobs(m,s)
        for q,o in groups.items():
            if (D/f'raw/{q}.json').exists():check(q,o)
            else:todo.append((q,o))
    it=iter(todo)
    width=8 if m=='D' else 6
    with cf.ThreadPoolExecutor(width) as pool:
        pending={}
        while True:
            while len(pending)<width and (pair:=next(it,None)):pending[pool.submit(call,*pair)]=pair
            if not pending:return
            done,_=cf.wait(pending,return_when=cf.FIRST_COMPLETED)
            for f in done:
                q,o=pending.pop(f)
                if not f.result():check(q,o)
if __name__=='__main__':drain(sys.argv[1])
