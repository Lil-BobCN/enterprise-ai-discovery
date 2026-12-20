"""Neutral entry checks only. Uses the existing local Codex provider."""
import json, sys, time, shutil, concurrent.futures, importlib.util
from pathlib import Path
D=Path(__file__).resolve().parent
OLD=D.parents[2]/'docs/advisor-review'
sys.path.insert(0,str(OLD))
import entry
MODELS={'D':entry.MODEL,'G':'gpt-5.6-sol'}
def engine(model,files=None):
    import types
    m=types.ModuleType('isolated')
    code=(OLD/'entry.py').read_text()
    if files:code=code.replace('not any((root / "work").iterdir())','fixture_ok(root)').replace('empty_after','fixtures_unchanged')
    exec(compile(code,'entry','exec'),m.__dict__)
    m.MODEL=model
    if files:
        m.OFF=tuple(x for x in m.OFF if x not in ('shell_tool','unified_exec'))
        m.fixture_ok=lambda root:{p.name:p.read_text() for p in (root/'work').iterdir()}==files
    return m
def routes(tid,minimum):
    import run
    for delay in (.4,1,2,4):
        time.sleep(delay)
        r=[{k:v for k,v in row.items() if k!='provider_id'} for row in run.routes(tid)] if tid else []
        if len(r)>=minimum:break
    return r
def probe(job):
    import run
    name,tools=job
    model=MODELS[name]
    files={'note.txt':'蓝色杯子X71'} if tools else {}
    prompt='请只读当前目录中的 note.txt，只回复文件里的内容。' if files else '请只回复“就绪”。'
    root=entry.new_space()
    for n,t in files.items():(root/'work'/n).write_text(t)
    try:
        tid,t=engine(model,files).turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],prompt,[],root/'tmpdata',timeout=90)
        r=routes(tid,1)
        print(job,t['messages'],t['errors'],t['audit'],r,flush=True)
        if t['errors']:
            print([str(json.loads(line).get('message',''))[:160] for line in (root/'tmpdata/events.jsonl').read_text().splitlines() if json.loads(line)['type']=='error'])
        cat=next(x for x in json.loads(run.catalog.read_text())['models'] if x['slug']==model)
        meta={'slug':model,'shell_type':cat['shell_type'],'base_sha256':entry.sha(cat['base_instructions']),'catalog_sha256':entry.sha(run.catalog.read_bytes()),'prompt':prompt,'files':files,'turn':t,'routes':r}
        dest=D/'probes'/f'{name}-{tools}.json'
        dest.parent.mkdir(exist_ok=True)
        with dest.open('x') as f:json.dump(meta,f,ensure_ascii=False,indent=2)
    finally:shutil.rmtree(root)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(4) as p:list(p.map(probe,[(n,t) for n in MODELS for t in (0,1)]))
