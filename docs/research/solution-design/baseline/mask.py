"""Mask only group data. Generate once before the first review."""
import json,random,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text())
def write(p,obj):
    with p.open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
cases=load(P/'cases.json')
all_files=sorted((P/'sessions').glob('*.json'))
assert len(all_files)==len(load(P/'seal.json')['order'])
random.SystemRandom().shuffle(all_files)
pieces=['# 随机代号对话｜仅业务输入和实际答复','']
mapping={}
for i,f in enumerate(all_files,1):
    r=load(f)
    code=f'V{i:02}'
    mapping[code]=f.name
    pieces+=['## '+code+' · '+r['case'],'']
    for t,q in zip(r['turns'],cases[r['case']]):
        pieces+=['**老板**　'+q,'']
        for msg in t['messages']:pieces+=['**'+('答复' if msg['phase']=='final_answer' else '过程')+'**　'+msg['text'],'']
    if 'interrupted' in r or 'exception' in r:pieces+=['本会话中断，单列。','']
write(P/'key.json',mapping)
with (P/'masked.md').open('x') as f:f.write('\n'.join(pieces))
with (P/'masked.sha256').open('x') as f:
    for n in ['masked.md','key.json','mask.py']:f.write(hashlib.sha256((P/n).read_bytes()).hexdigest()+'  '+n+'\n')
