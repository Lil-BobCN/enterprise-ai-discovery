"""Read-only replay of the two inputs, the original turn order and isolated reviews."""
import argparse,subprocess
from entrypoint import entry,context,valid,routed
from study import D,root,digest,read,inputs,plan,raw
from publish import render
from check_review import inspect
from review_report import review
s=read('seal.json')
opened=s.pop('utc')
assert s==plan()
rows=set(s['order'])|set(s['review'])
assert {p.stem for p in (D/'raw').glob('*.json')}==rows
seen=set()
def check(r,ps,model):
    assert r['ok'] and r['context']==context and r['model']==model and r['catalog']==s['catalog']
    assert len(r['turns'])==len(ps) and routed(r['routes'],model,len(ps))
    tid=r['turns'][0]['thread_hash']
    assert tid not in seen
    seen.add(tid)
    prev=''
    for i,t in enumerate(r['turns']):
        assert t['prompt']==ps[i] and valid(t,ps[:i+1],model)
        assert prev<=t['start']<=t['end'] and tid==t['thread_hash']
        prev=t['end']
for k,model in zip('ab',[s['advisor'],s['reviewer']]):
    r=read(f'check/{k}.json')
    check(r,[t['prompt'] for t in r['turns']],model)
    assert r['turns'][-1]['end']<=opened
for k in rows:
    r=raw(k)
    assert r['seal']==digest('seal.json') and opened<=r['turns'][0]['start']
    if k in s['review']:
        tid=inspect(k,s)
        assert tid not in seen
        seen.add(tid)
    else:check(r,inputs(k,s),s['advisor'])
assert max(raw(k)['turns'][-1]['end'] for k in s['order'])<=min(raw(j)['turns'][0]['start'] for j in s['review'])
assert (D/"pairs.md").read_text()==review()
for p,content in render().items():assert (D/p).read_text()==content,p
parser=argparse.ArgumentParser()
parser.add_argument('--upstream',action='store_true')
if parser.parse_args().upstream:
    import json
    commit='bd6e252d0f49f47a949d1639e6b9afd0ca311d74'
    path='docs/prototypes/advisor-handoff-permission-recheck/'
    upstream=json.loads(subprocess.check_output(['git','show',commit+':'+path+'seal.json'],cwd=root))
    for k,orig in zip(list(s['scenarios'])[:5],['经手','只查','岗位','本批','本批']):
        assert s['scenarios'][k][0]==upstream['owners'][orig]
    for k in ['A361','A797']:
        old=json.loads(subprocess.check_output(['git','show',commit+':'+path+'raw/'+k+'.json'],cwd=root))
        key=next(q for q,r in s['order'].items() if r['case']=='平时经手' and r['arm']=='原版')
        assert old['ok'] and old['prompt']==inputs(key,s)[0] and old['context']==context
    print('Upstream openings and both original prompts match.')
def inventory():
    return ''.join(digest(p)+'  '+str(p.relative_to(D))+'\n' for p in sorted(D.rglob('*'))
                   if p.is_file() and p.name!='SHA256SUMS' and '__pycache__' not in p.parts)
assert inventory()==(D/'SHA256SUMS').read_text()
print(len(s['order']),'conversations,',sum(len(raw(k)['turns']) for k in s['order']),'advisor turns,',
      sum(raw(j)['ok'] for j in s['review']),'valid reviews,',sum(not raw(j)['ok'] for j in s['review']),'timeouts, 2 probes,',len(seen),'separate sessions. SHA256SUMS verified.')
