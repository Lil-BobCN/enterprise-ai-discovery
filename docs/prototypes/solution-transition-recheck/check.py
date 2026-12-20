"""离线核对中断、题本、上轮稿指纹和离线网页，不调用模型。"""
from pathlib import Path
import hashlib
import subprocess
import sys
import runner as r

D=Path(__file__).resolve().parent
prior=D/'interrupted'
original=prior/'seal.json' if (prior/'seal.json').exists() else D/'seal.json'
seal=r.get(original)
assert all(seal[k]==v for k,v in r.fixed().items())
assert seal['order']==[list(x) for x in r.make_order()]
assert len(r.CASES)==24
assert sum(len(r.prompts(k,v)) for k,v,_ in seal['order'])==126
assert sum(bool(r.CASES[k]['receive_after']) for k,v,_ in seal['order'])==34
failed=r.get(prior/'R030-1.json')
k,v,_=seal['order'][0]
assert failed['seal']==r.sha(original)
assert failed['turn']['prompt_sha256']==r.entry.sha(r.prompts(k,v)[0])
assert not failed['ok'] and not failed['turn']['messages'] and not failed['turn']['usage']
assert [x['status_code'] for x in failed['routes']]==[402]*6
for a,b,before,after in [('staff','whole','当班员工','老板'),('lastStaff','lastBoss','当班员工','老板'),
    ('lastStaffYes','lastBossYes','当班员工','老板'),('hotelStaff','hotelBoss','当班前台','老板'),
    ('talk','permit','每次都要我单独批准。','每次都要我单独批准。这次我已单独批准他今天在厂内用隔离副本复演这五单，结果只留厂内。')]:
    left=r.CASES[a]['turns'][0]
    assert left.count(before)==1 and left.replace(before,after)==r.CASES[b]['turns'][0]
print('24 cases per model · 110 advisor sessions · 126 advisor and 34 recipient slots')
print('Original preflight only · six 402 responses in one session · no business answer')
if (D/'comparison/verified.json').exists():
    from collections import Counter
    ledger=r.get(D/'comparison/collected.json')['ledger']
    assert len(ledger)==800
    print('Five-model study:',dict(Counter(ledger.values())))
page=D/'谁能接着谈.html'
content=page.read_text()
assert '__ARCHIVE__' not in content
assert not any(marker in content for marker in ('<script src=', 'fetch(', 'localStorage'))
assert '接手人实际收到' in content and 'P10' in content and 'P20' in content
if (D/'comparison/verified.json').exists():
    assert '同题对照' in content and all(k in content for k in ['M432','M295','GPT‑5.6 Sol','GPT‑6.1 Sol','GPT‑6.2 Astra','GPT‑6.3 Astra','DeepSeek Flash'])
    assert all(unit in content for unit,state in ledger.items() if state=='有效')
print('Offline HTML:',hashlib.sha256(content.encode()).hexdigest())
if '--rebuild' in sys.argv:
    subprocess.run([sys.executable,'-B',str(D/'build.py')],check=True)
    assert page.read_text()==content
    print('Rebuilt from pinned visible responses · identical')
