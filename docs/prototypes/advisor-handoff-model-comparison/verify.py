"""Verify the archive offline. This cannot establish business correctness."""
from study import *
from report import grades, paired, reason, tree, prefix
from preview import html
from demo import render
from collections import Counter
from review_notes import notes
from d_notes import judgment
import re

def manifest():
    return ''.join(sha(p)+'  '+p.relative_to(D).as_posix()+'\n' for p in sorted(D.rglob('*'))
                   if p.is_file() and p.name not in ('SHA256SUMS','.DS_Store') and '__pycache__' not in p.parts)

def verify(m):
    record=read('seal.json')
    frozen=record.pop('utc')
    assert record==plan()
    assert quote('「外「内」尾」')=='外「内」尾'
    for bad in ('「一」「二」','「错「例」','」「','「」'):assert not quote(bad)
    for f in ['reader1','reader2','G-0']:
        p=read('probes/'+f+'.json')
        assert valid(p['turn'],p['routes'],p['prompt'],MODELS['G'])
    failed=read('probes/D-0.json')
    assert failed['routes'] and all(x['status_code']==402 for x in failed['routes'])
    invalid=[];hashes=set();paths=set()
    for s in 'ABCRXY':
        rows=jobs(m,s)
        if s in 'BCR':assert rows==follow(m,s)
        if s in 'XY':
            assert rows==review(m,s)
            for o in rows.values():
                cards=json.loads(o['input'].split('\n')[-1])
                for i,ref in o['panel'].items():
                    assert cards[i]==[info(ref)['input'],out(ref)] and ref not in o['input']
            assert sorted(q for o in rows.values() for q in o['panel'].values())==sorted(q for q in business(m) if out(q))
        for q,o in rows.items():
            data=raw(q)
            paths.add(q)
            assert data['seal']==sha('seal.json')
            t=data['turn']
            assert t['start']>=frozen and t['prompt_sha256']==entry.sha(prompt(o))
            assert t['thread_hash'] and t['thread_hash'] not in hashes
            hashes.add(t['thread_hash'])
            assert valid(t,data['routes'],prompt(o),MODELS[o['model']])==data['valid'],q
            if not data['valid']:invalid.append(q)
            if 'parent' in o:assert raw(o['parent'])['turn']['end']<=t['start']
        print(s,len(rows),sum(raw(q)['valid'] for q in rows))
    assert paths=={p.stem for p in (D/'raw').glob(m+'*.json')}
    print('excluded',sorted(invalid))
    assert max(raw(q)['turn']['end'] for q in business(m))<min(raw(q)['turn']['start'] for s in 'XY' for q in jobs(m,s))
    for q,o in jobs(m,'B').items():
        a=out(o['parent'])
        assert a.count('「')==a.count('」')==1
        text=a.split('「')[1].split('」')[0]
        assert '\n'+(first(text) if o['case']=='首句' else text)+'\n' in o['input'],q
    for q,o in jobs(m,'C').items():
        a=out(o['parent'])
        if o['case']=='补齐':assert a in o['input']
        else:
            assert a.count('「')==a.count('」')==1
            assert '\n'+a.split('「')[1].split('」')[0]+'\n' in o['input']
    for q,o in jobs(m,'R').items():assert out(o['parent']) in o['input']
    samples=read(prefix(m)+'preview.json')['samples']
    assert (D/(prefix(m)+'preview.html')).read_text()==html(m)
    assert set(samples)=={o['parent'] for o in jobs(m,'B').values()}
    assert all(x['width']==320 and x['height']==48 and x['seen'] and quote(out(q)).startswith(x['seen']) for q,x in samples.items())
    print('preview',len(samples))
    gg=[grades(m,s) for s in 'XY']
    print('ratings',Counter(reason(a[1][1],gg[1][q][1][1]) or 'agree' for q,a in gg[0].items()))
    print('sensitivity pairs',sum(not row[-1] for row in paired(m,gg)))
    decisions=judgment if m=='D' else notes
    assert set(decisions)=={q for q in business(m) if out(q)}
    assert all(grade in ('无缺陷','一般','重要','严重','未定') and note for grade,note in decisions.values())
    report=(D/(prefix(m)+'adjudication.md')).read_text()
    index=(D/(prefix(m)+'index.md')).read_text()
    for q in business(m):
        assert index.count('## '+q+'\n')==1
        if q in decisions:
            grade,note=decisions[q]
            assert f'| {grade} | {note} |' in report
            assert all(g[q][0] in index.split('## '+q+'\n')[1].split('\n## ')[0] for g in gg)
    assert (D/'交接对照.html').read_text()==render()
    assert (D/'SHA256SUMS').read_text()==manifest()
    print('SHA256SUMS verified')
if __name__=='__main__':
    for m in 'GD':verify(m)
    ids=[read(p)['turn']['thread_hash'] for p in (D/'raw').glob('*.json')]
    assert len(ids)==len(set(ids))
    assert [o['input'] for o in initial('G').values()]==[o['input'] for o in initial('D').values()]
    for m in 'GD':
        probe=read('resume-'+m+'.json')
        assert valid(probe['turn'],probe['routes'],probe['prompt'],MODELS[m])
    for page in D.glob('*.md'):
        for href in re.findall(r'\]\(([^)]+)\)',page.read_text()):
            if href.startswith('http'):continue
            filename,_,fragment=href.partition('#')
            path=D/filename if filename else page
            assert path.is_file(),(page,href)
            if re.fullmatch('[dg][abcr]\d{3}',fragment):assert '## '+fragment.upper()+'\n' in path.read_text(),href
    print('Distinct sessions',len(ids))
