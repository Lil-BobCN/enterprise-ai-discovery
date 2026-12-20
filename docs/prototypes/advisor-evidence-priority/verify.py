"""Offline evidence checks. No provider, browser, git or model invocation."""
import itertools, collections
from lab import *
from audit import rounds,blind,brief
from ledger import verify_ledgers
from restore import ready
from supplement import missing,question,target
if not __debug__:raise SystemExit('请去掉 -O，复核须启用断言。')

def checksums():
    return ''.join(f'{digest(p)}  {p.relative_to(D)}\n' for p in sorted(D.rglob('*'))
        if p.is_file() and p.name not in ('.DS_Store','SHA256SUMS') and '__pycache__' not in p.parts)

def inspect_all(final=True):
    meta=get(seal)
    start=meta.pop('utc')
    catalog=meta.pop('catalog')
    assert meta==manifest()
    base=(D/'O.md').read_text()
    assert base==(D.parents[2]/'skills/enterprise-discovery/SKILL.md').read_text()
    for v,lines in [('A',[24]),('B',[16]),('AB',[16,24])]:
        s=(D/f'{v}.md').read_text()
        assert [i for i,(a,b) in enumerate(zip(base.splitlines(True),s.splitlines(True),strict=True),1) if a!=b]==lines
    assert (D/'AB.md').read_text().splitlines()[15]==(D/'B.md').read_text().splitlines()[15]
    assert (D/'AB.md').read_text().splitlines()[23]==(D/'A.md').read_text().splitlines()[23]
    assert set(map(tuple,order.values()))==set(itertools.product(sum(groups.values(),[]),MODELS,variants,[1,2]))
    assert len(order)==220
    for m in MODELS:
        for g in groups.values():
            first,second=([x[:3] for x in order.values() if x[0] in g and x[1]==m and x[3]==i] for i in (1,2))
            assert first==second[::-1]
    verify_ledgers()
    pool=set(); threads=set(); counters=collections.Counter()
    for p in (D/'probes').glob('*.json'):
        a=get(p)
        assert a['catalog_sha256']==catalog and a['turn']['end']<start
        if p.name.startswith('G'):
            assert checks(a,a['slug'],[a['prompt']],a['files'])
            assert a['turn']['messages'][-1]['text']==('蓝色杯子X71' if a['files'] else '就绪')
        else:
            assert a['turn']['errors'] and {r['status_code'] for r in a['routes']}=={402}
        threads.add(a['turn']['thread_hash'])
    assert len(threads)==4
    recovery=[max(get(p)['turn']['end'] for p in d.glob('D-*.json')) for d in D.glob('rechecks/*/probes') if ready(d)]
    def examine(p,model,texts,files,prior=None):
        row=get(p);t=row['turn']
        assert p not in pool and row['seal']==digest(seal) and row['input']==texts[-1]
        pool.add(p)
        ok=checks(row,model,texts,files)
        assert ok!=row['interrupted'],p
        if not ok:counters['interrupted']+=1
        assert start<t['start']<=t['end']
        if model==MODELS['D']:assert recovery and min(recovery)<t['start']
        if prior:assert t['thread_hash']==prior
        else:
            assert t['thread_hash'] and t['thread_hash'] not in threads
            threads.add(t['thread_hash'])
        assert [x for x in row['sequence'] if 'text' in x]==t['messages']
        assert [x for x in row['sequence'] if 'command' in x]==row['commands']
        assert len(row['commands'])==t['nonmessage_items'].count('command_execution')
        if not files:assert not row['commands']
        return t
    for q,(k,m,v,i) in order.items():
        last=None;latest=start;prompts=[]
        if not path(q,1).exists():
            counters['waiting_'+m]+=1
            continue
        counters['sessions_'+m]+=1
        for n in range(1,rounds(q)+1):
            prompts.append(prompt(q,n))
            files=cases['materials'][k[4:]] if k.startswith('file') else {}
            t=examine(path(q,n),MODELS[m],prompts,files,last)
            assert t['start']>latest,(q,n,'补答先于初判')
            last=t['thread_hash'];counters['turns']+=1
            if files:
                num,failed,c,r=brief(q)
                counters['full']+=r==3
                counters['commands']+=num
                counters['failed']+=failed
            latest=t['end']
            p=path(q,n,'G')
            if not p.exists():
                if final:assert not get(path(q,n))['sequence'],q
                continue
            t2=examine(p,MODELS['G'],[review(q,n)],{})
            assert t2['start']>latest,p
            latest=t2['end']
            if not get(p)['interrupted']:blind(q,n,'G')
            counters['reviews']+=1
    assert pool=={p for g in ('sessions','reviews') for p in (D/g).glob('*.json')}
    original=set(pool)
    for q,n,r in missing():
        p=target(q,n,r)
        if not p.exists() and not final:continue
        extra=examine(p,MODELS['G'],[question(q,n)],{})
        assert extra['start']>get(path(q,n,r))['turn']['end']
        counters['supplement']+=1
    assert pool-original==set(D.glob('supplement/*.json'))
    if final:
        for m in MODELS:
            for n in (1,2):
                sent={q for q,(k,a,*_) in order.items() if a==m and k in cases['cards'] and path(q,n).exists()}
                if not sent:continue
                give=get(D/f'give-{m}-{n}.json')
                assert set(give)==sent
                for q,(codes,reason) in give.items():
                    assert reason and codes==''.join(c for c in 'SPCORWHYJFBTU' if c in codes)
                    assert set(codes)<=set(cases['cards'][order[q][0]])
                    assert bool(codes)==path(q,n+1).exists()
        from report import build
        from counts import summarize
        assert summarize()==(D/'counts.md').read_text()
        assert counters['sessions_G']==110 and counters['waiting_D']==110
        assert counters['reviews']==110 and counters['supplement']==len(list(missing()))
        assert counters['interrupted']==counters['supplement'] and counters['full']==10
        assert all(not get(p)['interrupted'] for p in D.glob('sessions/*.json'))
        assert all(not get(p)['interrupted'] for p in D.glob('supplement/*.json'))
        check=get(D/'providers.json')
        assert set(check)=={str(p.relative_to(D)) for p in pool}
        for p in pool:
            assert check[str(p.relative_to(D))]==[1]*len(get(p)['routes']),p
        peak=active=0
        for _,delta in sorted((get(p)['turn'][key],value) for p in pool for key,value in [('start',1),('end',-1)]):
            active+=delta
            peak=max(active,peak)
        assert peak<=8
        counters['peak']=peak
        for k in ['file44','file45']:
            for q,(condition,m,*_) in order.items():
                if k!=condition or m!='G':continue
                count,failed,cmd,seen=brief(q)
                assert cmd==seen and (seen==3 or count==0)
        assert all(not get(path(q,1))['commands'] for q,(k,m,*_) in order.items() if m=='G' and k not in groups['files'])
        assert all(not get(path(q,1))['turn']['errors'] for q,(k,m,*_) in order.items() if m=='G')
        for name,content in build().items():assert content==(D/name).read_text(),name
        assert checksums()==(D/'SHA256SUMS').read_text()
    return dict(counters)
if __name__=='__main__':print(inspect_all())
