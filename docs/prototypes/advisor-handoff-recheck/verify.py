"""Offline integrity check. Does not decide whether a business action was right."""
from records import *
import preview

def validate():
    assert plan()==read('seal.json') and sha('A.md')==sha('../../../skills/enterprise-discovery/SKILL.md')
    assert len(initial())==96
    for g in 'TLR':
        assert stage(g)==read(g+'.json'),g
    for g in 'XYZ':
        assert review(g)==read(g+'.json'),g
    alljobs=units()+[k for g in 'XYZ' for k in read(g+'.json')]
    assert len(set(alljobs))==len(alljobs)
    assert set(alljobs)=={f.stem for f in (D/'raw').glob('*.json')}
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
    assert opinions()==read('opinions.json')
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
    validate()
