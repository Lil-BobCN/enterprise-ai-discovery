"""校验盲评去标识、引文、顺序及用量。与 verify.py 同目录运行。"""
from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
import verify
import metrics
if not __debug__:raise SystemExit('请启用断言')
d=Path(__file__).resolve().parent
def read(f):return json.loads(f.read_bytes())
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def locked(folder,name):
    rows=(folder/(name+'.lock')).read_text().splitlines()
    assert digest(folder/(name+'.json')) in rows[0]
    return datetime.strptime(rows[1],'%a %b %d %H:%M:%S UTC %Y').replace(tzinfo=timezone.utc)
verify.check_runs()
assert json.loads(json.dumps(metrics.run()))==read(d/'metrics.json')
key=read(d/'reviews/map.json')
assert sorted(i for row in key.values() for i in row.values())==list(range(1,33))
assert len({c for row in key.values() for c in row})==32
seen=set()
for s in (1,2):
    folder=d/'reviews'/str(s)
    assert locked(folder,'guess')<=locked(folder,'review')
    packet=read(folder/'packet.json')
    guesses=read(folder/'guess.json'); reviews=read(folder/'review.json')
    assert len(packet)==8 and set(packet)==set(reviews)
    assert set(guesses)=={c for row in packet.values() for c in row}
    for k,row in packet.items():
        assert set(key[k])==set(row)==set(reviews[k]['sides'])
        assert len({(i-1)//2 for i in key[k].values()})==1
        for code,v in row.items():
            slot=key[k][code];assert slot not in seen;seen.add(slot)
            data=read(d/'sessions'/('%02d.json'%slot))
            assert data['repeat']==s and len(data['turns'])==len(v['turns'])
            assert (data['stop']=='脚本结束')==(v['state']=='完成')
            if v['state']!='完成':assert reviews[k]['winner']=='不可比'
            assert guesses[code]['confidence'] in ('高','中','低')
            for t,b in zip(data['turns'],v['turns']):
                raw='\n\n'.join(m['text'] for m in t['messages'])
                assert t['user']==b['老板'] and raw.replace('我会按《企业经营问题顾问》的方法，','')==b['答复']
                if t['usage']:
                    stop=t['request_range'][1]
                    for item in ['input_tokens','output_tokens']:
                        assert t['usage'][0][item]==sum(r[item] for r in data['routes'][:stop])
            quotes=reviews[k]['sides'][code]['quotes']
            assert quotes or not any(b['答复'] for b in v['turns'])
            for i,q in quotes:
                assert i>=1 and q and q in v['turns'][i-1]['答复']
assert len(seen)==32
print('32 份盲码、两次封存、脱敏差异、引文与分组用量一致。')
