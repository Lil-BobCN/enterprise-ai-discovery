from pathlib import Path
from datetime import datetime,timedelta
import json,sys,collections,hashlib,re
p=Path(__file__).resolve().parent
def read(n):return json.loads((p/n).read_bytes())
def stamp(t):return datetime.fromisoformat(t)
start=stamp(read('run-start.json')['utc'])
deadline=start+timedelta(minutes=120)
assert hashlib.sha256((p/'seal.json').read_bytes()).hexdigest()==read('run-start.json')['seal_sha256']
assert (p/'run-end.json').exists() and read('run-end.json')['paused'] and read('resume-start.json')['skip']==[1,2,3]
order=read('order.json')
items={int(f.stem):read(f) for f in sorted((p/'sessions').glob('*.json'))}
complete={i:x for i,x in items.items() if x['stop']=='脚本结束'}
end=stamp(read('resume2-end.json')['utc'])
if end: assert end<=deadline
for i,x in items.items():
 if x['stop']=='未完成':continue
 assert start<=stamp(x['started'])<stamp(x['ended'])<=deadline
 assert stamp(x['ended'])-stamp(x['started'])<timedelta(seconds=601)
 assert (stamp(x['started'])>=stamp(read('resume-start.json')['utc']))==(i>3)
 if i%2==0:assert stamp(items[i-1]['ended'])<=stamp(x['started'])
 if i>4:
  prior=(i-1)//4*4
  assert all(stamp(items[j]['ended'])<=stamp(x['started']) for j in range(prior-3,prior+1))
 for j,t in enumerate(x['turns']):
  assert t['duration_ms']<=181000 and t['audit']['inputs_match'] and t['audit']['model']==['ccs-deepseek/deepseek-flash']
  assert t['audit']['empty_after'] and not t['audit']['injected_markers']
  assert t['audit']['turns']==j+1 and not t['audit']['compactions'] and t['audit']['effort']==['max']
  if not i%2 and j<len(items[i-1]['turns']):assert t['user']==items[i-1]['turns'][j]['user']
  for m in t['messages']:
   assert not re.search(r'/Users/|/private/|sk-[A-Za-z0-9]{15,}|Bearer |https?://127[.]',m['text'])
  if i in complete: assert len(t['usage'])==1 and any(m['phase']=='final_answer' for m in t['messages'])
  a,b=t['request_range']
  for r in x['routes'][a:b]:
   assert r['provider_id']==read('preflight.json')['provider_id'] and r['request_model']==read('preflight.json')['model']
   assert int(stamp(t['start']).timestamp())-2<=r['created_at']<=int(stamp(t['end']).timestamp())+10,(i,j,r)
   if r['status_code']==200: assert r['model']=='deepseek-flash'
   else:assert i in [2,3,12] and r['status_code']==502 and r['input_tokens']==r['output_tokens']==0
print('批次时间、会话顺序、已发送的同轮事实、目录状态、代理状态已检查',len(complete),'完整',len(items),'启动')
