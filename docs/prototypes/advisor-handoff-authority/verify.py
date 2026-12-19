"""Offline replay of evidence integrity. No provider, credentials or remote git required."""
from evidence import *
from addendum import extra,packet
from reread import shortlist
from review_notes import sensitivity
from collections import Counter
def verify(files=True):
    freeze=read('seal.json');assert freeze.pop('utc') and freeze==seal()
    assert digest('A.md')==digest(ROOT/'skills/enterprise-discovery/SKILL.md')
    assert read('prior.json')['commit']==ORIGIN
    for k,r in read('prior.json')['records'].items():
        assert [x['ask'] for x in r['turns']]==read('cases.json').get(r['case'],[x['ask'] for x in r['turns']])
    rec=read('prior.json')['records']
    assert read('controlled.json')['music-hidden-raw']['text'] in rec['129']['turns'][0]['say']
    assert read('controlled.json')['store-hidden-raw']['text']==rec['221']['turns'][0]['say']
    assert len({x['text'] for k,x in read('controlled.json').items() if k.startswith('scope-')})==1
    t=transfer(read('manual.json'));assert t==read('transfer.json')
    checks={q:prompts(q) for q in [*design(),*t['jobs']]}
    for lane,names in [('B',design()),('R',t['jobs'])]:
        pp=panels(names,lane);assert pp==read(lane+'-panels.json')
        assert Counter(i for ids in pp.values() for i in ids)==Counter({f'{q}.{n}':2 for q in names for n in range(1,len(checks[q])+1)})
        checks.update({q:[panel(ids)] for q,ids in pp.items()})
    ids=read('disputes.json');assert ids==shortlist()
    pp={f'Fz{i//6:03}':ids[i:i+6] for i in range(0,len(ids),6)}
    assert len(ids)==len(set(ids)) and pp==read('F-panels.json')
    checks.update({q:[panel(ids)] for q,ids in pp.items()})
    x=read('extra.json');stamp=x.pop('utc');assert x==extra()
    checks.update({q:[receive(v)] for q,v in x['cards'].items()})
    checks.update({q:[packet(ids)] for q,ids in x['groups'].items()})
    assert set(checks)=={p.stem for p in (D/'raw').glob('*.json')}
    hashes=set();stats=Counter();starts={};ends={}
    invalid=read('invalid.json')
    for q,ps in checks.items():
        row=read('raw/'+q+'.json')
        assert len(ps)==len(row['turns']) and row['seal']==digest('seal.json'),q
        if q in invalid:
            assert q[0] in 'BRF' and not row['complete'] and row['error']=='AssertionError' and digest('raw/'+q+'.json')==invalid[q]
            assert len(ps)==1 and row['turns'][0]['audit']['calls']==['function_call'] and row['turns'][0]['nonmessage_items']==['tool_call']
            assert not check(row['turns'][0],ps)
            assert row['turns'][0]['prompt_sha256']==entry.sha(ps[0]) and row['turns'][0]['audit']['logged_prompt_hashes']==[entry.sha(ps[0])]
            assert row['turns'][0]['audit']['inputs_match'] and row['turns'][0]['audit']['empty_after']
            stats['invalid']+=1
        else: assert row['complete'],q
        tid=row['turns'][0]['thread_hash'];assert tid and tid not in hashes,q
        hashes.add(tid)
        assert routes_ok(row['routes'],len(ps)),q
        for i,u in enumerate(row['turns']):
            assert u['thread_hash']==tid and (q in invalid or check(u,ps[:i+1])),(q,i)
        starts[q]=row['turns'][0]['start'];ends[q]=row['turns'][-1]['end']
        stats[q[0]]+=1; stats['turns']+=len(ps);stats['requests']+=len(row['routes'])
    assert len(invalid)==stats['invalid']
    assert ends['G134']<stamp<min(starts[q] for q in x['cards'])
    assert max(ends[q] for q in x['cards'])<min(starts[q] for q in x['groups'])
    assert max(ends[q] for q in x['groups'] if q[1]!='z')<min(starts[q] for q in x['groups'] if q[1]=='z')
    for q,data in t['jobs'].items():assert starts[q]>ends[data['source']]
    for layer in 'BRF':
        for q,group in read(layer+'-panels.json').items():
            assert all(starts[q]>ends[x.split('.')[0]] for x in group)
    assert min(starts[q] for q in checks if q[0]=='F')>max(ends[q] for q in checks if q[0] in 'BR')
    assert (D/'sensitivity.md').read_text()==sensitivity()
    assert (D/'交接原型.html').read_text()==html(t)
    assert (D/'index.md').read_text()==expose('BRF',t)
    print('Independent sessions',len(hashes),dict(stats))
    print('Transfer',len(t['parts']),'segments',Counter(v['channel'] for v in t['jobs'].values()))
    for path in D.glob('*.md'):
        if path.name in ['A.md','N.md']:continue
        for link in re.findall(r'\]\(([^()\s]+)\)',path.read_text()):
            if not link.startswith(('https://','#')):
                assert (D/link.split('#')[0]).is_file(),(path,link)
    if files:
        assert (D/'SHA256SUMS').read_text()==sums()
        print('SHA256SUMS verified')
def sums():
    paths=[p for p in D.rglob('*') if p.is_file() and p.name not in ['SHA256SUMS','.DS_Store'] and '__pycache__' not in p.parts]
    return ''.join(f'{digest(p)}  {p.relative_to(D)}\n' for p in sorted(paths))
if __name__=='__main__':verify()
