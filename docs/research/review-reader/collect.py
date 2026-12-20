"""独立首次阅读。只运行一次，离线复核用 --check。"""
from pathlib import Path
import json,sys,zipfile,shutil,time
D=Path(__file__).resolve().parent
root=D.parents[2]
sys.path.insert(0,str(root/'docs/advisor-review'))
import entry
book=root/'trial/企业经营问题顾问-信息条件版.zip'
skill=zipfile.ZipFile(book).read('enterprise-discovery/SKILL.md')
assert skill==(root/'skills/enterprise-discovery/SKILL.md').read_bytes()
question='你是第一次收到这份工作说明的助手。请用自己的话告诉我，照这份说明你会怎样工作？哪些地方你读完仍拿不准？'
prompt=skill.decode()+'\n'+question
p=D/'first.json'
manifest={'book':entry.sha(book.read_bytes()),'skill':entry.sha(skill),'question':question,'prompt':entry.sha(prompt),'source':entry.sha(Path(__file__).read_bytes()),'entry':entry.sha((root/'docs/advisor-review/entry.py').read_bytes()),'runner':entry.sha((root/'docs/advisor-review/run.py').read_bytes())}
if sys.argv[1:]==['--collect']:
    import run
    assert not p.exists()
    env=entry.new_space()
    try:
        tid,t=entry.turn(env,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],prompt,[],env/'private',timeout=150)
        time.sleep(.7)
        routes=[{k:v for k,v in r.items() if k in ['model','request_model','status_code']} for r in run.routes(tid)] if tid else []
        run.write(p,dict(manifest=manifest,turn=t,routes=routes))
    finally:
        shutil.rmtree(env)
else:
    assert sys.argv[1:]==['--check']
r=json.loads(p.read_text())
t=r['turn']
a=t['audit']
assert r['manifest']==manifest and t['prompt_sha256']==entry.sha(prompt) and t['input_bytes']==len(prompt.encode())
assert t['exit']==0 and not any(t[k] for k in ('errors','nonmessage_items','incomplete_lines','timeout')) and t['messages'][-1]['phase']=='final_answer'
assert a['found'] and a['turns']==1 and a['inputs_match'] and a['empty_after'] and a['same_workdir'] and not a['injected_markers'] and not a['calls'] and not a['compactions']
assert a['model']==[entry.MODEL] and a['subagents']==['disabled'] and a['cli_version']==entry.VERSION.split()[-1]
assert r['routes'] and all(row['request_model']==entry.MODEL and row['status_code']==200 and row['model']==entry.MODEL.split('/')[-1] for row in r['routes'])
print('OK',a['model'],t['end'],entry.sha(p.read_bytes()))
