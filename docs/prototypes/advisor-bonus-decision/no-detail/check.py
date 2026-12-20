from diagnose import *
assert s.read(D/'inputs.json')==seal
anonymous=s.read(D/'anonymous.json')
assert len(anonymous)==4 and len(list((D/'raw').glob('*.json')))==4
threads=set()
ids=set()
for p in sorted((D/'raw').glob('*.json')):
    key,arm=p.stem[:-1],p.stem[-1]
    data=s.read(p)
    assert data['fs']=={}
    rows=data['rows']
    subset=[dict(question=r['visible'],messages=r.get('turn',{}).get('messages',[])) for r in rows]
    number=anonymous.index(subset)+1
    ids.add(number)
    seq=[]
    for i,row in enumerate(rows):
        assert row['visible']==cases[key][i]
        seq.append(('' if i else s.versions[arm]+'\n'+s.e.PREFIX)+cases[key][i])
        assert row['prompt']==seq[-1]
        assert s.valid(row,seq,{})==row['ok']
        if row['ok']:
            assert row['turn']['thread_hash']==rows[0]['turn']['thread_hash']
            assert not row['tools']
    assert len(rows)==2 or not rows[-1]['ok']
    threads.add(rows[0]['turn']['thread_hash'])
    print(number,p.name,[r['ok'] for r in rows])
assert len(threads)==len(ids)==4
