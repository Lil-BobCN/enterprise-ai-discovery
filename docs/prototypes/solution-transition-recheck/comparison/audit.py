"""Offline reconstruction and complete coverage accounting, including missing and failed rows."""
from collections import Counter,defaultdict
from pathlib import Path
import json,sys
import study as s
import review as v
from study import D,OUT,get,save,sha,entry,CASES,MODELS,path,answer,valid,SEAL
def complete(key):
    expected=set()
    seen=set()
    threads=set()
    ledger={}
    for q,(model,k,version,rep) in key.items():
        p=s.r.prompts(k,version)
        prev=True
        for n in list(range(1,len(p)+1))+([0] if CASES[k]['receive_after'] else []):
            f=path(q,n);expected.add(f)
            if not f.exists():
                ledger[f.stem]='未发'
                if n:prev=False
                continue
            assert n==0 or prev
            seen.add(f)
            row=get(f)
            if n==0:
                j=CASES[k]['receive_after']
                assert get(path(q,j))['ok']
                seq=[s.ASK+answer(q,j)]
                assert row.get('received')==seq[0]
            else:seq=p[:n]
            assert row['seal']==sha(SEAL)
            t=row.get('turn',{})
            if t:
                assert t['prompt_sha256']==entry.sha(seq[-1])
                assert t['input_bytes']==len(seq[-1].encode())
            if not row['ok']:
                ledger[f.stem]='技术无效'
                if n:prev=False
                continue
            assert valid(row,seq,model,sha(SEAL)),f
            tid=t['thread_hash']
            if n>1:assert tid==get(path(q,1))['turn']['thread_hash']
            else:
                assert tid not in threads
                threads.add(tid)
            ledger[f.stem]='有效'
    assert set(OUT.glob('*.json'))==seen
    assert len(expected)==800
    return ledger,threads
def summarize(key,ledger):
    stats={}
    for m in MODELS:
        rows={q:state for q,state in ledger.items() if key[q[:4]][0]==m}
        stats[m]={}
        for label,part in [('首答','1'),('续聊','2345'),('接手','0')]:
            stats[m][label]=dict(Counter(x for q,x in rows.items() if q[-1] in part))
    return stats
def judges(key,threads,group):
    assert get(v.STAMPS)==v.stamp()
    seen=set()
    valid_panels=0
    issues=[]
    for idx in v.list_ids(group):
        packet=get(v.packet(idx))
        assert 0<len(packet)<=8
        for rid,card in packet.items():
            q,n=rid.split('-')
            assert rid not in seen
            assert card==v.card(key,q,int(n))
            seen.add(rid)
        row=get(v.vote(idx))
        seq=[v.prompt(packet)]
        if row['ok']:
            assert valid(row,seq,v.READERS[group],sha(v.STAMPS))
            tid=row['turn']['thread_hash']
            assert tid not in threads
            threads.add(tid)
            valid_panels+=1
        elif row.get('turn'):
            assert row['turn']['prompt_sha256']==entry.sha(seq[0])
        missing=set(packet)-set(v.rows(idx))
        if missing:issues.append([idx,sorted(missing)])
    assert seen==v.choose(group),(group,len(seen),len(v.choose(group)))
    assert set((D/'votes').glob(f'{group}*.json'))=={v.vote(idx) for idx in v.list_ids(group)}
    return {'units':len(seen),'panels':len(v.list_ids(group)),'valid_panels':valid_panels,'missing':issues}
def manifest():
    return {str(f.relative_to(D)):sha(f) for folder in ['raw','panels','votes'] for f in sorted((D/folder).glob('*.json'))}
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'verify'
    key=s.check(Path(sys.argv[2]) if len(sys.argv)>2 else D)
    failure=get(D/'interrupted/M471-1.json')
    old_model,k,variant,_=key['M471']
    assert failure['seal']==sha(SEAL) and not failure['ok'] and old_model==MODELS[-1]
    assert [x['status_code'] for x in failure['routes']]==[402]*6
    assert failure['turn']['prompt_sha256']==entry.sha(s.r.prompts(k,variant)[0]) and not failure['turn']['messages']
    ledger,threads=complete(key)
    summary=dict(coverage=summarize(key,ledger),ledger=ledger,sessions=len(threads),raw={p.name:sha(p) for p in sorted(OUT.glob('*.json'))})
    print(summary['coverage'],summary['sessions'])
    if mode=='collect':save(D/'collected.json',summary)
    elif mode=='progress':pass
    else:
        assert get(D/'collected.json')==summary
        assert get(D/'first-done.json')=={i:sha(v.vote(i)) for i in v.list_ids('x')}
        audit={g:judges(key,threads,g) for g in 'xy'}
        print('Review:',audit)
        audit.update(unique_sessions=len(threads),manifest=manifest())
        if mode=='record':save(D/'verified.json',audit)
        else:assert get(D/'verified.json')==audit
