"""Pass the path to the extracted 7e44b624 tree. Offline unless --launch."""
import sys, tempfile, concurrent.futures
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'docs/research/before-owner-action'))
import study as s
D=Path(__file__).resolve().parent
full=s.read(s.path('V464',1))['visible']
a,b=full.rsplit('\n\n顾问：',1)
old,end=b.split('\n\n现在我想接着问。')
parts=['3000 元已经锁定，换不换都要发生，是当前决策里的固定成本。','但这不妨碍把已经付钱的牌子用好。','那现在就可以换，不必再拿 3000 元当换牌门槛。']
assert all(x in old for x in parts)
for k,x in enumerate(parts+['','那现在就可以换。','3000 元已经付了。']):
    s.facts['cases'][str(k)]=a+('\n\n顾问：'+x if x else '')+'\n\n现在我想接着问。'+end
s.path=lambda code,n:D/'raw'/f'{code}.json'
jobs=[(str(i)+str(j),(str(i),'current',j)) for j in (1,2) for i in (range(6) if j==1 else reversed(range(6)))]
if '--launch' in sys.argv:
    with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor(3) as pool:
        for n in range(0,len(jobs),3):
            if not all(list(pool.map(lambda p:s.one(Path(tmp),*p,1),jobs[n:n+3]))):break
else:
    for code,job in jobs:
        r=s.read(s.path(code,1))
        v=s.business(job,1,{})
        assert r['visible']==v and r['ok'] and s.valid(r,[s.prompt(job,1,v)],{})
        print(code,r['turn']['messages'][-1]['text'][:65])
