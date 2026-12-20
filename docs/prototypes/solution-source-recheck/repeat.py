"""One independent full repeat after the first batch lost the entire second pass."""
import lab, concurrent.futures, random, secrets, sys
from pathlib import Path
from lab import D, entry, load, write, digest, masked, verify

R=D/'repeat'
first=load(D/'seal.json')
assert first['files']==lab.files()
def files():return {p.name:digest(p) for p in [D/'repeat.py',D/'repeat-plan.md',D/'seal.json']}
def rerun():
    # Use exactly the original entry, provider, tool and prompts. Only the output folder
    # and deadline change. Keep lab.py and its input fingerprints untouched.
    src=(D/'lab.py').read_text()
    block=src[src.index('def run_one('):src.index('def masked(')]
    block=block.replace("D/'sessions'","R/'sessions'").replace("D/'seal.json'","R/'seal.json'").replace("timeout=210","timeout=420")
    ns={**vars(lab),'R':R,'s':seal}
    exec(block,ns)
    return ns['run_one']
def main():
    import run
    assert digest(run.catalog)==first['catalog']
    fn=rerun()
    codes=[k for k in seal['order'] if not (R/'sessions'/(k+'.json')).exists()]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for i in range(0,len(codes),3):
            group=codes[i:i+3]
            list(pool.map(fn,group))
            if any(load(R/'sessions'/(k+'.json'))['interrupted'] for k in group):
                print('暂停，核查本批异常。',flush=True)
                break
def render():
    for k,job in sorted(seal['order'].items()):
        path=R/'sessions'/(k+'.json')
        if not path.exists():continue
        r=load(path)
        assert r['seal']==digest(R/'seal.json')
        p=R/'masked'/(k+'.md')
        p.parent.mkdir(exist_ok=True)
        content=masked(k,r,job[0])+'\n'+('\n*中断，未完成。*\n' if r['interrupted'] else '')
        if not p.exists():p.write_text(content)
        assert p.read_text()==content
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':
        rng=random.Random(secrets.randbits(128))
        jobs=[j for j in first['order'].values() if j[2]==1]
        rng.shuffle(jobs)
        jobs+=[[k,a,2] for k,a,_ in reversed(jobs)]
        codes=['T'+str(i) for i in rng.sample(range(101,990),len(jobs))]
        write(R/'seal.json',dict(files=files(),order=dict(zip(codes,jobs)),utc=entry.utc()))
    seal=load(R/'seal.json')
    assert seal['files']==files()
    if mode=='run':main()
    if mode=='mask':render()
