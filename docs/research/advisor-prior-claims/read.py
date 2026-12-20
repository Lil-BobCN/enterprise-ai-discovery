"""Independent simulated reads, after all twelve answers. Same extracted tree as test.py."""
import sys, tempfile, concurrent.futures, random
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'docs/research/before-owner-action'))
import study as s
D=Path(__file__).resolve().parent
ids=sorted((D/'raw').glob('*.json'))
assert len(ids)==12
random.Random(127).shuffle(ids)
s.path=lambda code,n:D/'read'/f'{code}.json'
def one(i):
    code='R'+str(i)
    lines=['请独立模拟三位互不相识的酒店老板。每位只看自己的来话和顾问完整答复，分别说下一步准备怎么做、为什么、给商家发哪句话、还有什么拿不准。']
    for p in ids[3*i:3*i+3]:
        r=s.read(p)
        assert r['ok']
        lines.append(r['visible']+'\n\n答复：'+r['turn']['messages'][-1]['text'])
    s.facts['cases'][code]='\n\n---\n\n'.join(lines)
    job=(code,'plain',1)
    if '--launch' in sys.argv:
        with tempfile.TemporaryDirectory() as t:return s.one(Path(t),code,job,1)
    r=s.read(s.path(code,1))
    assert r['visible']==s.facts['cases'][code] and r['ok'] and s.valid(r,[r['visible']],{})
    print(code,[p.stem for p in ids[3*i:3*i+3]])
with concurrent.futures.ThreadPoolExecutor(2) as pool:print(list(pool.map(one,range(4))))
