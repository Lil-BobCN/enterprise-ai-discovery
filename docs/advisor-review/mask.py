"""Prepare a second read without showing variant names. Source labels stay outside the packet."""
import json,random,pathlib
from hashlib import sha256
p=pathlib.Path(__file__).resolve().parent
output=p.parents[1]/'.inbox/rewrite/blind'
output.mkdir(exist_ok=True)
records=[]
source={}
r=random.Random(183537)
for f in sorted((p/'sessions/comparison').glob('*.json')):
    d=json.loads(f.read_text())
    label=str(r.randint(10000,99999))
    assert label not in source
    source[label]=f.name
    inputs=json.loads((p/'comparison/cases.json').read_text())[d['case']][1]
    turns='\n\n'.join('老板　'+inputs[i]+'\n\n回复　'+'\n'.join(m['text'] for m in t['messages']) for i,t in enumerate(d['turns']))
    records.append((d['case'],d['repeat'],label,turns))
assert len(records)==30
r.shuffle(records)
s=''
for case in ['print','locker','exhibit','music','sort']:
    for i in [1,2]:
        s+=f'\n## {case} 第{i}组\n'
        for key,rep,n,t in records:
            if key==case and rep==i:s+=f'\n### {n}\n\n{t}\n'
(output/'answers.md').write_text(s)
(p/'comparison/blind-key.json').write_text(json.dumps({'sha256':sha256(s.encode()).hexdigest(),'key':source},ensure_ascii=False,indent=2)+'\n')
