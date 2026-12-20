"""Offline audit, Python 3.11+. No network, model calls or generated commands."""
import zipfile, itertools, collections
from lab import *
from audit import *
if not __debug__:raise SystemExit('核对须启用断言，请去掉 -O。')

def checksums():
    return ''.join(f'{digest(p)}  {p.relative_to(D)}\n' for p in sorted(D.rglob('*'))
        if p.is_file() and p.name not in ('.DS_Store','SHA256SUMS') and '__pycache__' not in p.parts)

def inspect_all(final=True):
    root=D.parents[2]
    meta=get(seal)
    start=meta.pop('utc')
    catalog=meta.pop('catalog')
    assert meta==manifest()
    assert (D/'skill.md').read_bytes()==(root/'skills/enterprise-discovery/SKILL.md').read_bytes()
    with zipfile.ZipFile(root/'trial/企业经营问题顾问-信息条件版.zip') as z:
        assert z.read('enterprise-discovery/SKILL.md')==(D/'skill.md').read_bytes()
    assert set(map(tuple,order.values()))==set(itertools.product(cases['inputs'],MODELS,['plain','skill'],[1,2]))
    assert len(order)==112 and len(list(comparison()))==56
    verify_ledgers()
    pool=set(); threads=set(); counters=collections.Counter()
    for p in (D/'probes').glob('*.json'):
        a=get(p)
        assert a['catalog_sha256']==catalog and a['turn']['end']<start
        assert checks(a,a['slug'],[a['prompt']],a['files'])
        assert a['turn']['messages'][-1]['text']==('蓝色杯子X71' if a['files'] else '就绪')
        threads.add(a['turn']['thread_hash'])
    assert len(threads)==4
    def examine(p,model,texts,files,prior=None):
        row=get(p);t=row['turn']
        assert p not in pool and row['seal']==digest(seal)
        pool.add(p)
        ok=checks(row,model,texts,files)
        assert ok!=row['interrupted'],p
        if not ok:
            assert p in [path('R410',1),path('R548',1)] and row['tool_stream'][-1]['output']=='unsupported call: exec_command',p
            t2=dict(t,audit=dict(t['audit'],calls=[]))
            assert checks(dict(row,turn=t2),model,texts,files)
            counters['excluded']+=1
        assert start<t['start']<=t['end']
        if prior:assert t['thread_hash']==prior
        else:
            assert t['thread_hash'] not in threads
            threads.add(t['thread_hash'])
        assert [x for x in row['sequence'] if 'text' in x]==t['messages']
        assert [x for x in row['sequence'] if 'command' in x]==row['commands']
        assert len(row['commands'])==t['nonmessage_items'].count('command_execution')
        if not files:assert not row['commands']
        return t
    for q,(k,m,v,i) in order.items():
        last=None;latest=start;prompts=[]
        assert path(q,1).exists()
        for n in range(1,rounds(q)+1):
            prompts.append(prompt(q,n))
            files=cases['materials'][k[4:]] if k.startswith('file') else {}
            t=examine(path(q,n),MODELS[m],prompts,files,last)
            assert t['start']>latest,(q,n,'补答先于初判')
            last=t['thread_hash'];counters['business_turns']+=1
            if files:
                c,r=delivery(q)
                assert c==r and len(r) in (0,3)
                counters['fully_read']+=bool(r)
                commands=get(path(q,n))['commands']
                counters['commands']+=len(commands)
                counters['failed']+=sum(x['exit_code']!='0' for x in commands)
            latest=t['end']
            for reader in 'DGT':
                p=path(q,n,reader)
                if not p.exists():
                    if final:assert reader=='T' and not dispute(q,n),p
                    continue
                if reader=='T':assert dispute(q,n)
                review_turn=examine(p,MODELS[reader if reader!='T' else 'D'],[review(q,n)],{})
                assert review_turn['start']>(latest if reader=='T' else t['end']),p
                blind(q,n,reader)
                if reader!='T':latest=max(latest,review_turn['end'])
                else:counters['third']+=1
                counters['reviews']+=1
    assert pool=={p for g in ('sessions','reviews') for p in (D/g).glob('*.json')}
    assert len(threads)==4+len(order)+counters['reviews']
    assert counters['fully_read']==11 and counters['excluded']==2
    if final:
        for n in (1,2):
            give=get(D/f'give{n}.json')
            assert set(give)=={q for q in order if order[q][0] in cases['cards'] and path(q,n).exists()}
            for q,(code,reason) in give.items():
                assert reason and code==''.join(c for c in 'SPOCBTU' if c in code)
                assert set(code)<=set(cases['cards'][order[q][0]])
                assert bool(code)==path(q,n+1).exists()
        for n in (1,2,3):
            assert get(D/f'third{n}.json')==sorted(q for q in order if path(q,n).exists() and dispute(q,n))
        assert counters['reviews']==counters['business_turns']*2+counters['third']
        from demo import make
        from report import build
        assert make()==(D/'报表对照.html').read_text()
        for name,content in build().items():assert content==(D/name).read_text(),name
        assert checksums()==(D/'SHA256SUMS').read_text()
    return dict(counters)
if __name__=='__main__':print('原件核对通过',inspect_all())
