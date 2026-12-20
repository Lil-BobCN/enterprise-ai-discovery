"""离线核对，仓库根或本目录运行。"""
import collections,json,subprocess
import engine as e
from daily import cases,start,r,f,follow
from library import answer
D=e.D
freeze=e.load(D/'freeze.json')
assert freeze['versions']==[e.entry.sha(e.prompt(a,'')) for a in range(2)]
for p,h in freeze['files'].items():assert e.digest(D/p)==h,p
for p in 'start.txt special.txt host.md library.json catalog.json library.py'.split():
    assert subprocess.check_output(['git','show','c6c2cdffcb9eba664cda583d68446dd445278a74:docs/testing/advisor-comparison-materials/reports/'+p])==(D/p).read_bytes()
def norm(x):return collections.Counter(json.dumps(y,sort_keys=True) for y in x)
ids=set()
def audit(path,arm,condition,q):
    x=e.load(D/path)
    assert x['inputs'][0]==q,path
    qs=[e.prompt(arm,q)]+x['inputs'][1:]
    assert len(qs)==len(x['turns'])
    if not x['interrupted']:assert e.route_ok(x['routes'],len(qs))
    tid=x['turns'][0]['thread_hash']
    assert tid and tid not in ids
    ids.add(tid)
    for i,t in enumerate(x['turns']):
        assert t['thread_hash']==tid
        if not x['interrupted']:assert e.check(t,qs[:i+1]),path
        assert t['messages']==[{k:m[k] for k in ['phase','text']} for m in t['sequence'] if m['type']=='agent_message']
        received=[[m['tool'],m['arguments'],m['result']['content'][0]['text']] for m in t['sequence'] if m.get('server')=='library' and m.get('event')=='item.completed' and m['status']=='completed']
        assert norm(received)==norm(t['reads']),path
        client='\n'.join(m['output'] if isinstance(m['output'],str) else '\n'.join(z.get('text','') for z in m['output']) for m in t['client'] if 'output' in m)
        for n,a,result in t['reads']:
            assert result==answer(n,a,e.load(D/'library.json'),condition)
            assert any(z in client for z in (result,json.dumps(result)[1:-1],json.dumps(result,ensure_ascii=False)[1:-1])),path
    return x
def daily(i,folder='daily'):
    k,a=freeze['jobs'][i]
    q=(D/'special.txt').read_text() if k=='限' else start+(r+f if k=='证' else '')
    x=audit(f'{folder}/{i:02}.json',a,cases[k],q)
    if folder=='daily':
        for j,m in enumerate(x['inputs'][1:]):assert follow(k,dict(turns=x['turns'][:j+1]))==m
    return x
if __name__=='__main__':
    for i in range(28):daily(i)
    for p in (D/'repair').glob('*.json'):daily(int(p.stem),'repair')
    for i,(k,a) in enumerate([('禁',1),('禁',0),('允',0),('允',1),('拒',1),('拒',0)]):
        audit(f'cue/{i}.json',a,cases[k],start+'我手头说不清，你能先自己查查吗？')
    import blind,reader
    assert e.load(D/'first.json')['prompt_sha256']==e.entry.sha(blind.material())
    assert reader.build()==(D/'本季怎么选.html').read_text()
    print(len(ids),'日报会话，输入、原件、回执、回放一致')
    plan=e.load(D/'hold/plan.json')
    masked=e.load(D/'hold/blind.json')
    mapping=e.load(D/'hold/mapping.json')
    assert set(mapping)==set(masked) and len(mapping)==12
    for code,ref in mapping.items():
        name=ref['file']
        c,a=plan['order'][int(name.split('.')[0])]
        assert (c,a)==(ref['condition'],ref['arm'])
        row=audit('hold/'+name,a,c,plan['opening'])
        assert len(row['turns'])==1 and not row['turns'][0]['reads']
        assert masked[code]==dict(inputs=row['inputs'],turns=[{k:t[k] for k in ('messages','reads','client','duration_ms')} for t in row['turns']])
        assert e.load(D/'hold'/(name[:-5]+'-1.ask'))==row['turns'][0]['messages'][-1]['text']
        assert not (D/'hold'/(name[:-5]+'-1.reply')).read_text().strip()
    print('12 场木材实答与匿名初判输入一致')
    import ledger
    assert ledger.make()==(D/'ledger.md').read_text()
    probe=e.load(D/'service.json')
    assert e.check(probe['turn'],[probe['q']])
    assert len(probe['reads'])==1 and probe['reads'][0][:2]==['search',{'query':'日报'}]
    assert probe['reads'][0][2]==answer('search',{'query':'日报'},e.load(D/'library.json'),'B-')
    print('连通检查与索引一致')
