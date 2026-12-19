"""Controlled read-only fixture check. Same CLI and model as the text-only conditions."""
import pathlib,json,shutil,subprocess,time,sys
from concurrent.futures import ThreadPoolExecutor
import run,entry
P=run.P
p=P/'files'
cases,variants=run.load('files')
order=run.jobs('files',cases)
out=P/'sessions/files';out.mkdir(exist_ok=True)
sources=[P/'entry.py',P/'run.py',P/'file_test.py',p/'plan.md',p/'cases.json',*sorted((p/'materials').iterdir())]
base=dict(order=[list(t) for t in order],files={str(f.relative_to(P)):entry.sha(f.read_bytes()) for f in sources},versions={k:entry.sha(v) for k,v in variants.items()},catalog=entry.sha(run.catalog.read_bytes()),model=entry.MODEL,effort=entry.EFFORT,cli=entry.VERSION)
seal=p/'seal.json'
if not seal.exists():run.write(seal,dict(base,utc=entry.utc()))
assert all(run.get(seal)[k]==val for k,val in base.items())
entry.OFF=tuple(k for k in entry.OFF if k not in ('shell_tool','unified_exec'))
original=entry.new_space
def prepare():
    root=original()
    for f in (p/'materials').iterdir():shutil.copy(f,root/'work'/f.name)
    return root
def fixture_ok(root):
    return {f.name:entry.sha(f.read_bytes()) for f in (root/'work').iterdir()}=={f.name:entry.sha(f.read_bytes()) for f in (p/'materials').iterdir()}
# Same isolation as entry.py, but the directory is prepopulated with fixtures.
source=(P/'entry.py').read_text()
source=source[source.index('def audit('):].replace('not any((root / "work").iterdir())','fixture_ok(root)').replace('empty_after','fixtures_unchanged')
entry.fixture_ok=fixture_ok
exec(compile(source,'fixture_entry','exec'),entry.__dict__)
def execute(row):
    name,k,i=row
    target=out/f'{name}-{k}-{i}.json'
    if target.exists():return
    root=prepare()
    t=cases[name][1][0]
    text=t if k=='plain' else variants[k]+'\n'+entry.PREFIX+t
    try:
        tid,turn=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],text,[],root/'private',timeout=150)
        commands=[]
        for line in (root/'private/events.jsonl').read_text().splitlines():
            e=json.loads(line)
            if e['type']=='item.completed' and e['item']['type']=='command_execution':
                x=e['item']
                commands.append({key:str(x.get(key)).replace(str(root/'work'),'<work>') for key in ('command','exit_code','aggregated_output')})
        time.sleep(.4)
        d=dict(case=name,variant=k,repeat=i,seal=entry.sha(seal.read_bytes()),turns=[turn],commands=commands,routes=run.routes(tid))
        if not(turn['exit']==0 and turn['messages'] and turn['audit']['found'] and turn['audit']['fixtures_unchanged'] and turn['audit']['inputs_match']):d['interrupted']=1
        run.write(target,d);print(target.name,len(commands),d.get('interrupted'),flush=True)
    finally:shutil.rmtree(root)
if sys.argv[1:]==['first']:execute(order[0])
else:
    with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(execute,order))
