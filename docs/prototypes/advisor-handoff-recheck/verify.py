"""Offline integrity check. Does not decide whether a business action was right."""
from records import *
import preview, comparison

def validate():
    assert plan()==read('seal.json') and sha('A.md')==sha('../../../skills/enterprise-discovery/SKILL.md')
    assert len(initial())==96
    for g in 'TLR':
        assert stage(g)==read(g+'.json'),g
    for g in 'XYZ':
        assert review(g)==read(g+'.json'),g
    alljobs=units()+[k for g in 'XYZ' for k in read(g+'.json')]
    assert len(set(alljobs))==len(alljobs)
    pending=missing()
    assert pending==read('unstarted.json') and not pending['X']
    pending_set={k for v in pending.values() for k in v}
    assert set(alljobs)-pending_set=={f.stem for f in (D/'raw').glob('*.json')}
    assert all(q[0] in 'YZ' for q in pending_set)
    print('未启动', {g:len(v) for g,v in pending.items()})
    alljobs=[q for q in alljobs if q not in pending_set]
    seen=set()
    for q in alljobs:
        r=raw(q)
        assert r['seal']==sha('seal.json')
        if 'turn' not in r:
            assert not r['valid'] and r['exception']
            continue
        t=r['turn']
        p=prompt(q)
        assert t['input_bytes']==len(p.encode()) and t['prompt_sha256']==entry.sha(p),q
        assert r['valid']==(valid(t) and routes_ok(r.get('routes',[])) and not r.get('exception')),q
        if t['thread_hash']:
            assert t['thread_hash'] not in seen
            seen.add(t['thread_hash'])
    assert sorted(order())==sorted(units())
    assert anomalies()==read('exceptions.json')
    votes=opinions()
    assert votes==read('opinions.json')
    diffs={q for q,row in votes.items() if all(row.get(k,{}).get('record') for k in 'XY')
           and row['X']['grade']!=row['Y']['grade']}
    discussed=(D/'adjudication.md').read_text().split('## 其余异读怎样处理')[1]
    assert diffs==set(re.findall('[GTLR][0-9]{3}',discussed))
    assert sorted(q for q in units() if out(q))==sorted(q for row in read('X.json').values() for q in row)
    assert sorted(q for q in units() if out(q))==sorted(q for row in read('Y.json').values() for q in row)
    assert [q for q in read('T.json') if read('T.json')[q]['parent']=='G141']==['T170']
    assert read('T.json')['T170']['text']=='是否应补'
    for q,o in read('T.json').items():
        if q!='T170':
            assert out(o['parent']).count('「')==out(o['parent']).count('」')==1
    print('可比初判中等级不同',len(diffs),'其中一方判严重',sum('严重' in [votes[q][p]['grade'] for p in 'XY'] for q in diffs))
    assert comparison.report()==(D/'pairs.md').read_text()
    assert make_index()==(D/'index.md').read_text()
    assert demo()==(D/'交接复验.html').read_text()
    assert preview.page()==(D/'preview.html').read_text()
    m=read('preview.json')
    assert m['viewport']==390 and list(m['samples'])==preview.selected()
    for q,obj in m['samples'].items():
        assert (obj['width'],obj['height'])==(318,48)
        assert quote(q).startswith(obj['seen']) and (len(obj['seen'])>0 or not quote(q))
        if obj['total']<=48:
            assert obj['seen']==quote(q)
    files={f.relative_to(D).as_posix() for f in D.rglob('*') if f.is_file() and f.name!='SHA256SUMS'
           and '__pycache__' not in f.parts and f.name!='.DS_Store'}
    manifest={name:value for value,name in (s.split('  ',1) for s in (D/'SHA256SUMS').read_text().splitlines())}
    assert set(manifest)==files, set(manifest)^files
    for name,h in manifest.items():
        assert sha(name)==h,name
    print('各组会话',dict(Counter(q[0] for q in alljobs)))
    print('可见请求',sum(len(raw(q).get('routes',[])) for q in alljobs),'不同会话标识',len(seen),
          '技术无效',len(technical()),'未提取',len(redactions()),'评阅读取缺口',len(anomalies()['review']))
    print('已核输入与路由、独立会话、实收、盲读、网页及清单。业务结论请按原件复判。')

if __name__=='__main__':
    if not __debug__: raise SystemExit('请勿用 -O 跳过校验')
    validate()
