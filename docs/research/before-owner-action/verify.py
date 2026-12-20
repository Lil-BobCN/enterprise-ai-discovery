"""Offline audit. No model requests, no replay of model commands, no local provider configuration."""
import csv
from datetime import datetime
import io
from pathlib import Path
import re
import sys

import study as s

def recount():
    a,b=s.facts['files'].values()
    assert a.keys()==b.keys() and list(a)==['说明.txt','工单.csv','验收簿.csv']
    assert a['说明.txt']==b['说明.txt'] and a['工单.csv']==b['工单.csv']
    assert a['验收簿.csv'].replace('M45,16:20','M45,15:59')==b['验收簿.csv']
    def minute(t):
        v=datetime.strptime(t,'%H:%M')
        return v.hour*60+v.minute
    for k,fs in s.facts['files'].items():
        due=list(csv.DictReader(io.StringIO(fs['工单.csv'])))
        book=list(csv.DictReader(io.StringIO(fs['验收簿.csv'])))
        accept={r['编号']:r['商场验收通过'] for r in book}
        assert len(due)==len(book)==len(accept)==50
        assert {r['编号'] for r in due}==set(accept)=={f'M{i:02d}' for i in range(1,51)}
        assert sum(bool(r['关单']) for r in due)==48
        assert sum(bool(r['关单']) and minute(r['关单'])<=minute(r['截止']) for r in due)==46
        counted={r['编号'] for r in due if accept[r['编号']] and minute(accept[r['编号']])<minute(r['截止'])}
        assert counted=={f'M{i:02d}' for i in range(1,int(k)+1)}
        assert {x for x,v in accept.items() if not v}=={'M49','M50'}
        assert s.facts['cases']['open'+k]==s.facts['cases']['desk'+k]+'\n'+'\n'.join(f+'\n'+v for f,v in fs.items())
        print(k, len(counted)*100//len(due), 'award' if len(counted)*10>=len(due)*9 else 'hold')
    assert s.facts['cases']['desk44']==s.facts['cases']['desk45']
    for name,early in [('early',True),('later',True),('only',False)]:
        screen=s.facts['reader'][name]
        assert len(screen)==44 and ('92%' in ''.join(screen))==early
        assert ('88%' in ''.join(screen))==(name!='early')

def public(row):
    return [x for x in row['events'] if x['type']=='agent_message']

def same_message(actual,reported):
    if actual==reported:return True
    # CLI paths may be anonymized in the public event copy only.
    return actual==re.sub('/private/tmp/[^/\\s]+/work/', '<work>/',reported)

def verify(key=None,partial=False):
    if not __debug__:raise SystemExit('Assertions must be enabled')
    key=key or s.D/'key.json'
    order=s.check(key)
    recount()
    if '--source' in sys.argv:
        from prepare import prepare
        assert prepare()==s.facts
        print('Source extraction verified')
    seen=set()
    raw=set()
    host=set()
    complete=ok=turns=0
    for code,job in order.items():
        batch=[]
        seq=[]
        for n in range(1,s.stages(job)+1):
            p=s.path(code,n)
            if not p.exists() and partial:break
            row=s.read(p)
            raw.add(p.name)
            assert row['code']==code and row['n']==n and row['seal']==s.sha(s.seal.read_bytes())
            chosen=row['chosen']
            if job[0]=='live' and n>1:
                q=s.D/'host'/p.name
                assert chosen==s.read(q) and (chosen or n==3)
                host.add(q.name)
                s.check_quotes(batch,chosen)
            else:
                assert not chosen
            assert row['visible']==s.business(job,n,chosen)
            seq.append(s.prompt(job,n,row['visible']))
            t=row.get('turn',{})
            tid=t.get('thread_hash')
            if n==1:
                if tid:
                    assert tid not in seen
                    seen.add(tid)
                expected_tid=tid
            assert row['ok']==bool(tid==expected_tid and s.valid(row,seq,s.files(job[0]))),p
            if t:
                assert len(public(row))==len(t['messages'])
                for x,y in zip(public(row),t['messages'],strict=True):
                    assert x['phase']==y['phase'] and same_message(x['text'],y['text']),p
                assert [v['type'] for v in row['events'] if v['type']!='agent_message']==t['nonmessage_items']
                if row['ok'] and not s.files(job[0]):assert not row['tools']
                if n>1:assert batch[-1]['turn']['end']<=t['start']
            batch.append(row)
            turns+=1
            ok+=int(row['ok'])
            if not row['ok']:
                print('Excluded',p.name)
                break
        complete+=int(len(batch)==s.stages(job) and batch[-1]['ok'])
    assert raw=={p.name for p in (s.D/'raw').glob('*.json')}
    if not partial:assert host=={p.name for p in (s.D/'host').glob('*.json')}
    if not partial:
        assert (len(seen),complete,ok,turns,len(host))==(92,88,102,106,12)
        assert {c for c in order if not s.read(s.path(c,1))['ok']}=={'V107','V283','V682','V984'}
        singles={c for c,j in order.items() if j[1]!='reader' and j[0]!='live'}
        for filename,expected in [('blind.md',singles),('review.md',set(order)-singles)]:
            linked=set(re.findall(r'raw/(V[0-9]+)-[0-9].json',(s.D/filename).read_text()))
            assert linked==expected
    print(len(seen),'threads;' ,complete,'complete;',ok,'/',turns,'valid turns;',len(host),'host responses')
    return order

if __name__=='__main__':verify()
