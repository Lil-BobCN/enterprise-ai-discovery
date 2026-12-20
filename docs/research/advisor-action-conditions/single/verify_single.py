"""Offline verification from the evidence checkout. No model requests."""
import hashlib,json,re,subprocess as sp,sys,tempfile
from pathlib import Path
from urllib.parse import unquote
D=Path(__file__).resolve().parent
R=D.parent
base='57eb2523c7e95dd6e4065b548684226cf3e1352b'
upstream='bacadf2559081d6ef70196815bb801180eb892f4'
folder='docs/prototypes/advisor-clarify-before-drafting'
def git(*args):
    return sp.check_output(['git',*args],cwd=R.parents[2])
sp.run([sys.executable,'-B',R/'verify.py'],check=True)
for name in git('ls-tree','--name-only',base+':docs/research/advisor-action-conditions').decode().splitlines():
    original=git('show',base+':docs/research/advisor-action-conditions/'+name)
    data=(R/name).read_bytes()
    assert data.startswith(original) if name=='README.md' else data==original,name
links=0
for md in R.rglob('*.md'):
    for dest in re.findall(r'\]\(([^)]+)\)',md.read_text()):
        if '://' not in dest:
            assert (md.parent/unquote(dest.split('#')[0])).exists(),(md,dest)
            links+=1
print(links,'local Markdown links resolved. Historical files preserved.')
with tempfile.TemporaryDirectory() as tmp:
    sp.run(['tar','-xf','-','-C',tmp],input=git('archive',upstream,folder,'docs/advisor-review'),check=True)
    sys.path.insert(0,str(Path(tmp)/folder))
    import entrypoint as e
    from run_single import draft,readers,reviews,raw
    old={json.loads(p.read_text())['turns'][0]['thread_hash'] for p in R.glob('*.json')}
    seen=set(old)
    end=''
    prompts=set()
    for batch in (draft(),readers(),reviews()):
        previous=end
        for i,p in batch:
            prompts.add(i+'.json')
            data=raw(i)
            t,=data['turns']
            assert t['prompt']==p and t['start']>=previous
            end=max(end,t['end'])
            assert data['model']==e.advisor and data['context']==e.context
            assert data['ok'] and e.valid(t,[p],e.advisor) and e.routed(data['routes'],e.advisor,1),i
            assert t['thread_hash'] not in seen
            seen.add(t['thread_hash'])
    assert len(prompts)==29 and prompts=={p.name for p in D.glob('*.json')}
    for k in '01':
        assert raw('m'+k+'2')['turns'][0]['prompt']==raw('m'+k+'4')['turns'][0]['prompt']
    sums={f:h for h,f in (line.split() for line in (D/'SHA256SUMS').read_text().splitlines())}
    assert prompts==set(sums)
    for name,h in sums.items():
        assert hashlib.sha256((D/name).read_bytes()).hexdigest()==h
    print('29 new isolated sessions, exact inputs, sequence, routes and checksums verified.')
