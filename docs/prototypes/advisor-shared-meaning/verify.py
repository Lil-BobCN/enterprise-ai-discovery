import json,hashlib,subprocess
from pathlib import Path
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def load(p):return json.loads(p.read_text())
subprocess.run(['shasum','-a','256','-c','freeze.sha'],check=True)
for p in Path('input').iterdir():
 assert p.read_bytes()==subprocess.check_output(['git','show','c6c2cdffcb9eba664cda583d68446dd445278a74:docs/testing/advisor-comparison-materials/bag/'+p.name])
assert Path('current.txt').read_bytes()==Path('../../../skills/enterprise-discovery/SKILL.md').read_bytes()
prefix='请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事是：'
def check(p):
 seen=[];tid=set()
 for i,x in enumerate(load(p)):
  assert not x.get('interrupted') and not x.get('exception'),p
  msg=x['input']
  if not i and p.parent.name!='initial':
   found=[v for v in ('current','trial') if sha(Path(v+'.txt').read_text()+'\n'+prefix+msg)==x['prompt_sha256']]
   assert len(found)==1,p
   if p.parent==Path('raw'):assert found[0][0]==p.stem[1]
  else:assert sha(msg)==x['prompt_sha256']
  seen.append(x['prompt_sha256']);tid.add(x['thread_hash'])
  assert x['audit']['logged_prompt_hashes']==seen and x['audit']['inputs_match'] and x['messages'] and not x['exit']
 assert len(tid)==1
 return next(iter(tid))
if __name__=='__main__':
 paths=list(Path('raw').glob('*.json'))+[p for p in Path('initial').glob('*.json') if '-map' not in p.name]
 assert len(set(map(check,paths)))==len(paths)
 print(len(paths),'个独立会话')
 hold=sorted(Path('hold/raw').glob('*.json'))
 assert len(hold)==16
 for p in hold:
  rows=load(p)
  assert [x['messages'] for x in rows]==load(p.parent.parent/'answers'/p.name)
  assert [x['input'] for x in rows]==load(p.parent.parent/'inputs'/p.name)
 assert len(set(map(check,paths+hold)))==len(paths+hold)
 print('留用复验逐轮核对通过')
