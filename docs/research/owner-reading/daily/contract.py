"""Controlled replay, isolated from the discovery study. Verify offline."""
from pathlib import Path
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
import study as s

D = Path(__file__).resolve().parent
HERE = D / 'contrast'
SEAL = HERE / 'seal.json'
e = s.entry
order = [('plain', False), ('current', True), ('current', False), ('plain', True)]
order += order[::-1]
base = '\n'.join(s.read(D / 'raw' / f'N590-{i}.json')['visible'] for i in (1, 2))
assert base.count('今年合同') == 1
second = base.replace('今年合同', '今年洗涤合同')

def inputs(i):
    arm, explicit = order[i]
    visible = second if explicit else base
    return (s.SKILL.decode() + '\n' + e.PREFIX if arm == 'current' else '') + visible, visible

def spec():
    paths = [D/'contract.py', D/'contract.md', D/'seal.json', D/'raw/N590-1.json', D/'raw/N590-2.json']
    return dict(files={**s.files(), **{str(p.relative_to(s.ROOT)):s.sha(p.read_bytes()) for p in paths}},
                model=e.MODEL, cli=e.VERSION, effort=e.EFFORT, catalog=s.read(D/'seal.json')['catalog'],
                order=[list(x) for x in order], prompts=[s.sha(inputs(i)[0]) for i in range(8)])

def one(i):
    import run
    target = HERE/f'C{i+1}.json'
    assert not target.exists()
    text, visible = inputs(i)
    space = e.new_space()
    tid,t = e.turn(space, run.catalog, run.provider['base_url'], run.provider['experimental_bearer_token'],
                   text, [], space/'private', timeout=180)
    routes = []
    for delay in (.4,1,2,4):
        time.sleep(delay)
        routes = [{k:v for k,v in r.items() if k!='provider_id'} for r in run.routes(tid)] if tid else []
        if routes: break
    ok = s.valid(t,[text],routes)
    s.put(target,dict(seal=s.sha(SEAL.read_bytes()),visible=visible,turn=t,routes=routes,ok=ok))
    shutil.rmtree(space)
    print(i+1,ok,flush=True)
    return ok

def verify():
    seen = {s.read(p)['turn']['thread_hash'] for p in (D/'raw').glob('*-1.json')}
    attempted = good = 0
    for i in range(8):
        p = HERE/f'C{i+1}.json'
        if not p.exists(): continue
        row = s.read(p)
        text,visible = inputs(i)
        assert row['visible'] == visible and row['seal'] == s.sha(SEAL.read_bytes())
        t = row['turn']
        assert row['ok'] == s.valid(t,[text],row['routes'])
        attempted += 1
        if t['thread_hash']:
            assert t['thread_hash'] not in seen
            seen.add(t['thread_hash'])
        good += int(row['ok'])
    print('contrast:',good,'valid /',attempted,'attempted of 8 planned')
    assert attempted==8

if __name__=='__main__':
    mode = sys.argv[1]
    if mode == 'seal':
        s.put(SEAL,dict(**spec(),utc=e.utc()))
    else:
        assert all(s.read(SEAL)[k]==v for k,v in spec().items())
        if mode=='verify':
            verify()
        elif mode=='launch':
            import run
            assert s.sha(run.catalog.read_bytes())==spec()['catalog']
            with ThreadPoolExecutor(max_workers=2) as pool:
                failures=0
                for i in range(0,8,2):
                    for ok in pool.map(one, [i,i+1]):
                        failures=0 if ok else failures+1
                    if failures>=2: break
