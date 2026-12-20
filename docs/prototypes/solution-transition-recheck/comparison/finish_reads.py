"""Queue the already defined second reads when the first reader has finished that unit."""
from review import *
import review
import study

def ready(group):
    graded=readings('x')
    done={q for i in list_ids('x') if vote(i).exists() for q in get(packet(i))}
    return {q for q in done if q not in graded or graded[q][1]!='符合' or int(q[1:4])%10==0}

def stream(key):
    import run
    assert sha(run.catalog)==get(SEAL)['catalog'] and get(STAMPS)==stamp()
    entry.MODEL=READERS['y']
    bad=0
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        active={}
        while True:
            finished=(D/'first-done.json').exists()
            ids=list_ids('y')
            seen={q for i in ids for q in get(packet(i))}
            todo=sorted(ready('y')-seen)
            random.Random(98400+len(ids)).shuffle(todo)
            for n in range(0,len(todo),3):
                take=todo[n:n+3]
                if len(take)<3 and not finished:break
                i='y'+str(len(ids)+1).zfill(3)
                save(packet(i),{q:card(key,q[:4],int(q[-1])) for q in take})
                ids.append(i)
            jobs=[i for i in ids if not vote(i).exists() and i not in active.values()]
            for i in jobs[:4-len(active)]:active[pool.submit(read,i)]=i
            if not active:
                if finished:break
                time.sleep(15);continue
            done,_=cf.wait(active,timeout=10,return_when=cf.FIRST_COMPLETED)
            for f in done:
                ok,halt=f.result()
                active.pop(f)
                bad=0 if ok else bad+1
                if halt or bad>=3:return

if __name__=='__main__':stream(check(Path(sys.argv[1])))
