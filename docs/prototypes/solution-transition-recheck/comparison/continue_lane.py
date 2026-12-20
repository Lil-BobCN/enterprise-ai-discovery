"""After an inspected pause, restart each selected model at the next unsent turn."""
from pathlib import Path
import sys,concurrent.futures as cf,itertools
import study as s
def lane(tmp,idx):
    import run
    model=s.MODELS[idx]
    jobs={q:x for q,x in s.check(tmp).items() if x[0]==model}
    assert s.sha(run.catalog)==s.get(s.SEAL)['catalog']
    s.entry.MODEL=model
    def work(q,read):
        return s.collect(tmp,q,*jobs[q][:3],read=read)
    first=True
    bad=0
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        for read in (False,True):
            for rep in (1,2):
                todo=[]
                for q,(_,k,_,j) in jobs.items():
                    if j!=rep:continue
                    if read:
                        n=s.CASES[k]['receive_after']
                        if n and s.path(q,n).exists() and s.get(s.path(q,n))['ok'] and not s.path(q,0).exists():todo.append(q)
                    else:
                        files=[s.path(q,n) for n in range(1,1+len(s.CASES[k]['turns']))]
                        if not files[-1].exists() and all(s.get(p)['ok'] for p in files if p.exists()):todo.append(q)
                if not todo:continue
                print(model,'reader' if read else 'advisor',rep,len(todo),'pending',flush=True)
                if first:
                    first=False
                    ok,halt=work(todo.pop(0),read)
                    if not ok:
                        print(model,'probe failed',flush=True)
                        return
                jobs_left=iter(todo)
                active={pool.submit(work,q,read):q for q in itertools.islice(jobs_left,3)}
                while active:
                    done,_=cf.wait(active,return_when=cf.FIRST_COMPLETED)
                    for task in done:
                        q=active.pop(task)
                        ok,halt=task.result()
                        bad=0 if ok else bad+1
                        if not ok:
                            print(model,'excluded',q,flush=True)
                            row=next(s.get(f) for f in s.OUT.glob(q+'-*.json') if not s.get(f)['ok'])
                            t=row.get('turn',{});a=t.get('audit',{})
                            # Previously inspected tool discovery is invalid, but does not contaminate another isolated session.
                            if a.get('calls') and set(a['calls'])<={'custom_tool_call','function_call'} and a.get('inputs_match') and a.get('empty_after') and not a.get('injected_markers') and all(x['status_code']==200 and x['model']==s.ROUTE[model] for x in row.get('routes',[])):
                                halt=False
                        if halt or bad>=3:return
                        new=next(jobs_left,None)
                        if new:active[pool.submit(work,new,read)]=new
    print(model,'ended',flush=True)
if __name__=='__main__':
    with cf.ProcessPoolExecutor(max_workers=4) as pool:
        tasks=[pool.submit(lane,Path(sys.argv[1]),int(i)) for i in sys.argv[2:]]
        for task in cf.as_completed(tasks):task.result()
