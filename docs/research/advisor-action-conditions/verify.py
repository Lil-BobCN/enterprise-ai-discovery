"""Offline only. Requires both archived Git objects and Python 3.11+."""
import subprocess as sp, tempfile, sys, json, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
V='bacadf2559081d6ef70196815bb801180eb892f4'
P='docs/prototypes/advisor-clarify-before-drafting'
def git(*args):
    return sp.check_output(['git',*args],cwd=D.parents[2])
for n in (514,169,780,646,526):
    f=':'+P+'/raw/A%d.json'%n
    assert git('show',V+f)==git('show','1264377164bf7148126959a5988c2550e257ee4f'+f)
with tempfile.TemporaryDirectory(dir=D) as tmp:
    sp.run(['tar','-xf','-','-C',tmp],input=git('archive',V,P,'docs/advisor-review','skills/enterprise-discovery'),check=True)
    S=Path(tmp)/P
    sp.run([sys.executable,'-B',S/'verify.py','--upstream'],check=True)
    sys.path.insert(0,str(S))
    import entrypoint as e
    from test import get,jobs,old
    from follow import follow
    assert old('514')['prompt']==old('169')['prompt']
    seen=set()
    for stage in (jobs(),follow()):
        for batch in stage:
            for i,p in batch:
                r=get(i)
                t,=r['turns']
                model=e.reviewer if i in ('judge','second') else e.advisor
                assert t['prompt']==p and r['context']==e.context and r['model']==model
                assert t['thread_hash'] not in seen
                seen.add(t['thread_hash'])
                if r['ok']:
                    assert e.valid(t,[p],model) and e.routed(r['routes'],model,1),i
                else:
                    a=t['audit']
                    assert model==e.reviewer and t['timeout'] and t['exit'] is None
                    assert t['thread_hash'] and not t['errors'] and not t['nonmessage_items']
                    assert a['logged_prompt_hashes']==[e.entry.sha(p)] and a['inputs_match']
                    assert a['model']==[model] and a['empty_after'] and not a['calls']
                    assert not a['injected_markers'] and not a['compactions']
                    print(i,'timed out, excluded')
    assert len(seen)==20==len(list(D.glob('*.json')))
    for line in (D/'SHA256SUMS').read_text().splitlines():
        h,f=line.split()
        assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h
    print('20 separate sessions. Inputs, routes, audit fields and saved files verified.')
