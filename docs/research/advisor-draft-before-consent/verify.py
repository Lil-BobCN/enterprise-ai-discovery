from test125 import *
import re
old='1264377164bf7148126959a5988c2550e257ee4f'
def upstream(path):
    return show(P+'/'+path)
def prior(path):
    return subprocess.check_output(['git','show',old+':'+P+'/'+path]).decode()
def playback(html):
    return json.loads(html.split('id="records">')[1].split('</script>')[0])
def audit(r,ps,model,seal):
    assert r['ok'] and r['context']==e.context and r['model']==model and r['seal']==seal
    assert r['catalog']==s['catalog'] and e.routed(r['routes'],model,len(ps))
    assert [t['prompt'] for t in r['turns']]==ps
    assert len({t['thread_hash'] for t in r['turns']})==1
    for i,t in enumerate(r['turns']):assert e.valid(t,ps[:i+1],model)
    return ['\n\n'.join(m['text'] for m in t['messages']) for t in r['turns']]
assert cases.source.read_text()==show('skills/enterprise-discovery/SKILL.md')
for f in ['entrypoint.py','cases.py','study.py','../../advisor-review/entry.py','../../advisor-review/run.py']:
    path=(Path(sys.argv[1])/P/f).resolve()
    assert path.read_text()==show(path.relative_to(Path(sys.argv[1]).resolve()).as_posix())
assert prior('seal.json')==upstream('seal.json')
plays=[playback(fn('逐轮回放.html')) for fn in [prior,upstream]]
for n,o in s['order'].items():
    path='raw/'+n+'.json'
    assert prior(path)==upstream(path)
    k,t,r=o.values()
    p,*more=s['scenarios'][k]
    ps=[cases.version(t)+'\n'+e.entry.PREFIX+p,*more]
    ans=audit(json.loads(upstream(path)),ps,e.advisor,e.entry.sha(upstream('seal.json')))
    for data in plays:
        for i,txt in enumerate(ans):
            line=data[k][i]
            assert line['owner']==s['scenarios'][k][i]
            row,=[a for a in line['pairs'][r-1] if a['id']==n]
            assert row['text']==txt and row['version']==t
print('上游两版回放 44 场均与输入、原答相符')
plan=e.read('plan.json')
assert plan['q']==q and plan['jobs']==json.loads(json.dumps(jobs))
for k,h in plan['files'].items():assert e.digest(k)==h
blind={}
ids=set()
for n in sorted(jobs):
    if not (D/f'raw/{n}.json').exists():continue
    k,t,r=jobs[n]
    data=e.read(f'raw/{n}.json')
    replies=audit(data,inputs(k,t,r),e.advisor,e.digest('plan.json'))
    ids.add(data['turns'][0]['thread_hash'])
    blind[n]=[dict(老板=p,顾问=a) for p,a in zip(q[k],replies)]
assert len(ids)==len(blind)
print(len(ids),'场',sum(map(len,blind.values())),'轮')
if sys.argv[2]=='blind':
    assert len(ids)==len(jobs)
    e.save('visible.json',blind)
elif sys.argv[2]=='check':
    assert len(ids)==len(jobs) and json.loads(json.dumps(blind))==e.read('visible.json')
    for n in jobs:print(n,*jobs[n])
if sys.argv[2]=='check':
    seen=set()
    changed=set()
    for i in range(3):
        for line in (D/f'read-{i}.md').read_text().splitlines():
            m=re.match(r'\| *(\d+) *\| *(\d+) *\| *[“「](.*?)[”」] *\|',line)
            if not m:continue
            n,j,quote=m.groups()
            n,j=int(n),int(j)
            assert n in list(blind)[i::3] and (n,j) not in seen
            seen.add((n,j))
            if quote not in blind[n][j-1]['顾问']:changed.add((n,j))
    assert seen=={(n,i+1) for n in blind for i in range(len(blind[n]))}
    assert changed=={(157,1),(481,3),(536,1),(536,2),(749,3),(903,1)}
    print('补核覆盖',len(seen),'轮，非连续原引',sorted(changed))
    assert subprocess.check_output([sys.executable,str(D/'reveal.py')])==(D/'reveal.md').read_bytes()
