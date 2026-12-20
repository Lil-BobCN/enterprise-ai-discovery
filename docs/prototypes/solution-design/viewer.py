"""Build one offline file. No model calls."""
from lab import D,load,cases,masked
import json
s=load(D/'seal.json')
records={}
for code,(case,arm,repeat) in sorted(s['order'].items()):
    p=D/'sessions'/(code+'.json')
    if not p.exists(): continue
    r=load(p)
    if r['interrupted']: continue
    records[code]=dict(case=case,arm=arm,repeat=repeat,turns=[
        dict(text='\n\n'.join(m['text'] for m in t['messages']),
             reads=t['reads'],ms=t['duration_ms']) for t in r['turns']])
data=json.dumps(dict(cases=cases,records=records),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
(D/'方案对照.html').write_text((D/'viewer.html.in').read_text().replace('/*DATA*/',data))
