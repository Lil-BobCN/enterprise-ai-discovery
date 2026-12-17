import sys,json,hashlib,subprocess,importlib.util,datetime,os
from pathlib import Path
root=Path.cwd();e=root/'docs/prototypes/enterprise-discovery-chronological-replay'
spec=importlib.util.spec_from_file_location('replay_runner',e/'runner.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
manifest=json.loads((e/'pre-run-manifest.json').read_text())
for name,h in manifest['files'].items():assert hashlib.sha256((e/name).read_bytes()).hexdigest()==h,name
skill=subprocess.check_output(['git','show','1b4c8cfe24f463ba13773131d2d86553133a3984:skills/enterprise-discovery/SKILL.md']).decode()
provider=m.load_default_provider();client=m.ResponsesClient(provider,600)
r=m.Replay(e/'run',skill,provider,client)
print('SESSION',json.dumps({'configured_model':provider['evidence']['model'],'initial_lock':r.lock},ensure_ascii=False),flush=True)
try:
 for n in range(1,4):
  if n>1:
   cmd=input(f'上一轮已锁定。输入 REVEAL-{n} 才揭示下一轮\n')
   if cmd!=f'REVEAL-{n}':raise RuntimeError('host_stopped_before_reveal')
  text=(e/f'input/round-{n}.txt').read_text()
  result=r.turn(text,r.lock)
  data={'round':n,'lock_sha256':result['lock_sha256'],'output_sha256':result['output_sha256'],'recorded_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
  with open(e/'run'/f'round-{n}-receipt.json','x',encoding='utf-8') as f:
   json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
  print('ROUND',n,json.dumps(result,ensure_ascii=False),flush=True)
  # Host additionally reviews all visible text before the next manual reveal.
  if n<3 and any(s in result['text'].lower() for s in ['redfin','雷德芬','红鳍','2022年11月','11月7日','2022-11-07','32,588','32588']):
   print('POSSIBLE_CONTAMINATION_STOP',flush=True);raise RuntimeError('possible_identity_or_future_disclosure')
 r.finish();print('FINISHED',flush=True)
finally:r.log.close();client.close()
