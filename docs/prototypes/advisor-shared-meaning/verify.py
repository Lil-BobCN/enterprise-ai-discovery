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
 # 从匿名编号回查初判当时实际看到的业务内容，不允许带入后轮。
 all_seen=[]
 for f in sorted(Path('initial').glob('*-map.json')):
  names=load(f)
  result=load(f.with_name(f.name.replace('-map','')))
  assert len(result)==max(len(load(Path(n))) for n in names)
  for j,x in enumerate(result):
   packets=[]
   for k,n in enumerate(names,1):
    scene=load(Path(n))
    if len(scene)<=j:continue
    row=scene[j]
    view=dict(来话=row['input'],返回=[t['output'] for t in row.get('tools',[]) if 'output' in t],答复=[m['text'] for m in row['messages']])
    packets.append(f'第{k}场第{j+1}轮。'+json.dumps(view,ensure_ascii=False))
   assert x['input'].endswith('\n'.join(packets))
  all_seen.extend(names)
 assert sorted(all_seen)==sorted(str(p) for p in paths+hold if p.parent.name=='raw')
 assert len(all_seen)==45
 # 检查给定证据的唯一差异、普通场选卡和纠正原话
 cards=load(Path('input/cards.json'))
 cards.update(last='昨天烤好的面包到了包装台，装袋封口后交货。试机怎么送进去的我没在场。',unknown='这点我还没核实。')
 for p in Path('raw').glob('*.json'):
  rows=load(p);g=p.stem[0]
  first=Path('input',('known' if g=='K' else 'start')+'.txt').read_text()
  if g in 'FG':
   first+=''.join(cards[k] for k in ('process','aim','offer','how','amount','average','bill1' if g=='F' else 'bill0'))
  assert first==rows[0]['input']
  if g=='Q':assert rows[1]['input']=='我说的是给做好的面包装袋。'
  if g in 'AB':
   for j,x in enumerate(rows[1:]):
    assert x['input']==''.join(cards[k] for k in Path('decisions',p.stem+str(j)).read_text().split())
  if g=='S':assert not rows[0]['tools'] and not rows[0]['audit']['calls']
 print('匿名初判逐轮输入、开发分组和主持实发已核对')
 import re
 order=load(Path('hold/order.json'))
 q=re.findall('“(.*?)”',Path('host.md').read_text())
 assert list(map(sha,q))==order['quotes']
 for k,h in order['sha256'].items():assert sha(Path(Path(k).name).read_text())==h
 for p,(mode,k,version) in zip(hold,order['order'],strict=True):
  rows=load(p);steps=load(Path('hold/host')/p.name)
  first=q[0]+(''.join(q[1:4]+[q[k]]) if mode=='known' else '')
  assert rows[0]['input']==first and sha(Path(version+'.txt').read_text()+'\n'+prefix+first)==rows[0]['prompt_sha256']
  assert steps[0]==mode
  for x,keys in zip(rows[1:],steps[1:]):
   assert x['input']==''.join(q[k if t=='4' else int(t)] if t!='0' else '不清楚。' for t in keys)
 print('复验顺序、版本与主持卡原文一致')
