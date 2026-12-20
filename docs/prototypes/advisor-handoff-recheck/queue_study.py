"""Refill freed slots in the sealed order. Per pass, allow seven initial or fourteen reread sessions."""
from study import *

def drive(group):
    import run
    assert read('seal.json')==plan() and sha(run.catalog)==plan()['catalog']
    jobs=stage(group) if group in 'GTLR' else review(group)
    path=group+'.json'
    if not (D/path).exists():
        save(path,jobs)
    assert jobs==read(path)
    todo=iter(q for q in jobs if not (D/f'raw/{q}.json').exists())
    width=14 if group=='Z' else 7
    with concurrent.futures.ThreadPoolExecutor(max_workers=width) as pool:
        active={pool.submit(perform,q):q for q in itertools.islice(todo,width)}
        failed=0
        while active:
            done,_=concurrent.futures.wait(active,return_when=concurrent.futures.FIRST_COMPLETED)
            for f in done:
                q=active.pop(f)
                failed=0 if f.result() else failed+1
                if failed>=3:
                    raise RuntimeError('pause after three technical failures')
                if not raw(q)['valid'] and (raw(q).get('turn',{}).get('audit',{}).get('injected_markers') or
                     any(row['model']!='deepseek-flash' for row in raw(q).get('routes',[]))):
                    raise RuntimeError('pause to check isolation and routing')
            for q in itertools.islice(todo,len(done)):
                active[pool.submit(perform,q)]=q
    assert all((D/f'raw/{q}.json').is_file() for q in jobs)

if __name__=='__main__':
    for group in sys.argv[1]:
        drive(group)
