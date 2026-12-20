"""Small neutral availability check using the existing local Codex provider."""
from pathlib import Path
import sys, json, shutil, time
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'advisor-review'))
import entry, run
if len(sys.argv)>1:
    entry.MODEL=sys.argv[1]
    entry.EFFORT=sys.argv[2]
root=entry.new_space()
prompt='只回答一个字，春天之后是什么季节？'
try:
    tid,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],prompt,[],root/'logs',timeout=85)
    time.sleep(1)
    rows=[{k:v for k,v in r.items() if k!='provider_id'} for r in run.routes(tid)] if tid else []
    obj=dict(model=entry.MODEL,prompt=prompt,turn=t,routes=rows)
    print(t['exit'],t['messages'],t['errors'],rows)
    target=Path('availability')/(entry.MODEL.split('/')[-1]+'-'+t['start'][:19].replace(':','')+'.json')
    target.parent.mkdir(exist_ok=True)
    run.write(target,obj)
finally:
    shutil.rmtree(root)
