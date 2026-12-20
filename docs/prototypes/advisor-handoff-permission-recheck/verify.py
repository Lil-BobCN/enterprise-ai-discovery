"""Offline reconstruction of queues, isolated session records and evidence hashes."""
from collections import Counter
import sys, re
from service import D,e,models,valid,get,digest,context
from study import plan,jobs,raw,visible,markup,initial,hist,key,owner
import cases as c
def audit():
    sealed=get('seal.json')
    cursor=sealed.pop('utc')
    assert plan()==sealed
    spans=get('spans.json')
    assert set(spans)=={q for q,r in initial().items() if r['case'] in {*c.limits,*c.change}}
    for q,excerpt in spans.items():
        assert markup(q)==excerpt
    seen=set()
    done=set()
    for stage,cap in zip('PABCJ',[15,40,54,4,96]):
        data=jobs(stage)
        assert data==get(f'queue/{stage}.json') and len(data)<=cap
        starts,ends,fail=[],[],[]
        for q,item in data.items():
            row=raw(q)
            assert row['seal']==digest('seal.json') and row['catalog']==sealed['catalog']
            assert row['context']==context and row['prompt']==item['input']
            assert row['model']==models['D' if stage=='A' else 'G']
            is_ok='turn' in row and 'routes' in row and valid(row['turn'],row['routes'],row['prompt'],row['model'])
            assert row['ok']==is_ok
            if not is_ok:fail.append(q)
            if 'turn' in row:
                t=row['turn']
                starts.append(t['start'])
                ends.append(t['end'])
                if t.get('thread_hash'):
                    assert t['thread_hash'] not in seen
                    seen.add(t['thread_hash'])
            done.add(q)
        if starts:
            assert cursor<=min(starts),(stage,cursor,min(starts))
            cursor=max(ends)
        print(stage,len(data),'valid',len(data)-len(fail),'invalid',fail)
    assert {p.stem for p in (D/'raw').glob('*.json')}==done
    assert len(done)<=209
    panels=get('queue/J.json')
    for method in ('原','先核'):
        counts=Counter(q for item in panels.values() if item['method']==method for q in item['panel'])
        assert all(n==1 for n in counts.values()) and all(len(item['panel'])<=2 for item in panels.values())
        if method=='原':assert set(counts)==set(hist)|{q for q in initial() if visible(q)}
        print(method,len(counts),'queued')
    print(len(seen),'unique threads')
    from report import ledger, idx, judged, completeness
    from demo import render, dataset
    from extract import selections
    assert selections()==spans
    assert render()==(D/'小乔能照办吗.html').read_text() and len(dataset())==64
    assert idx()==(D/'index.md').read_text()
    assert ledger()==(D/'ledger.md').read_text()
    assert completeness()==(D/'pairs.md').read_text()
    rr=judged()
    for s,ids in (('new',list(initial())),('history',list(hist))):
        complete={q for q in ids if all(rr[q].get(m,(None,[]))[1] for m in ('原','先核'))}
        print(s,len(complete),'both readable',len(ids)-len(complete),'incomplete')
        for m in ('原','先核'):
            print(m,dict(Counter(rr[q][m][1][2] if m in rr[q] and rr[q][m][1] else '缺评' for q in ids)))
    for md in D.glob('*.md'):
        for ref in re.findall(r'\]\(([^ )]+)\)',md.read_text()):
            if not ref.startswith(('https://','#')):
                assert (D/ref.split('#')[0]).exists(),(md.name,ref)
    if '--upstream' in sys.argv:
        import archive
        assert archive.snapshot()==hist
        assert (D/'original.txt').read_text()==('独立评'+archive.history('study.py').split('p="""独立评')[1].split('"""+json.dumps')[0])
        print('historical controls verified')
def files():
    return ''.join(f'{digest(p)}  {p.relative_to(D)}\n' for p in sorted(D.rglob('*'))
                   if p.is_file() and p.name not in ('SHA256SUMS','.DS_Store') and '__pycache__' not in p.parts)
if __name__=='__main__':
    audit()
    if '--manifest' in sys.argv:
        with (D/'SHA256SUMS').open('x') as f:f.write(files())
    assert files()==(D/'SHA256SUMS').read_text()
    print('SHA256SUMS verified')
