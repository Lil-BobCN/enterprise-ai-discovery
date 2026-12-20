from pathlib import Path
import sys,json,time,shutil
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'advisor-review'))
import entry as e,run as r
def session(name,version,first,reply,limit,doc=None,folder=D/'raw'):
 root=e.new_space()
 dest=folder/(name+'.json')
 assert not dest.exists()
 tid=None; prev=[]; rows=[]
 try:
  prompt=(D/(version+'.txt')).read_text()+'\n'+e.PREFIX+first if version else first
  if doc:
   (root/'work'/doc[0]).write_text(doc[1])
   e.OFF=tuple(x for x in e.OFF if x not in ('shell_tool','unified_exec'))
   import inspect
   exec(inspect.getsource(e.turn).replace('assert not any((root / "work").iterdir())',''),e.__dict__)
  for i in range(limit):
   row=dict(input=first if not i else prompt)
   rows.append(row)
   t,a=e.turn(root,r.catalog,r.provider['base_url'],r.provider['experimental_bearer_token'],prompt,prev,root/f'p{i}',tid,timeout=150)
   row.update(a)
   if doc:
    logs=list((root/'state/sessions').glob('**/*.jsonl'))
    row['tools']=[q['payload'] for q in map(json.loads,logs[0].read_text().splitlines()) if q['type']=='response_item' and q['payload']['type'] in ('function_call','function_call_output','custom_tool_call','custom_tool_call_output')]
   time.sleep(.35)
   row['route']=[(x['model'],x['status_code']) for x in r.routes(t)]
   b=a['audit']
   if not(t and (not tid or t==tid) and a['exit']==0 and a['messages'] and b['inputs_match'] and not b['injected_markers'] and not b['compactions'] and b['model']==[e.MODEL] and b['subagents']==['disabled'] and ('deepseek-flash',200) in row['route']):
    row['interrupted']=True;break
   prev.append(prompt);tid=t
   if i+1==limit:break
   prompt=reply(i,a['messages'])
   if not prompt:break
 except Exception as ex:
  rows.append(dict(exception=type(ex).__name__))
 finally:
  r.write(dest,rows);shutil.rmtree(root)
 return rows
