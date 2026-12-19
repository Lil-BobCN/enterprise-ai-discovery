import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

base = Path('docs/research/advisor-owner-value')
plan = '4b15b49e047af46e6bdca244ce0e3047b5d96dbb'
out = base / 'direct'
out.mkdir(exist_ok=False)
flags = ['--ephemeral','--skip-git-repo-check','--sandbox','read-only','--no-subagents',
         '--disable','memories','--disable','apps','--disable','hooks','--disable','shell_tool',
         '--enable','skip_host_skill_discovery','-c','web_search="disabled"','-c','mcp_servers={}',
         '-c','approval_policy="never"','-c','suppress_unstable_features_warning=true',
         '--model','gpt-6.3-astra','--json','-']
def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def digest(data):
    return hashlib.sha256(data).hexdigest()
def save(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
record = dict(plan=plan,cli=subprocess.check_output(['codex','--version'],text=True).strip(),
              command=['codex','exec','--cd','<empty temporary directory>',*flags],runs=[])
for name in 'abcdef':
    path = base / 'inputs' / (name+'.txt')
    data = path.read_bytes()
    assert data == subprocess.check_output(['git','show',plan+':'+str(path)])
    r = dict(sample=name,started_utc=now(),input_sha256=digest(data))
    print(name,r['started_utc'],flush=True)
    with TemporaryDirectory(prefix='chat-',dir='/private/tmp') as wd:
        assert not list(Path(wd).iterdir())
        try:
            p = subprocess.run(['codex','exec','--cd',wd,*flags],input=data,cwd=wd,
                               capture_output=True,timeout=240)
            raw,err,code=p.stdout,p.stderr,p.returncode
        except subprocess.TimeoutExpired as e:
            raw,err,code=e.stdout or b'',e.stderr or b'',-1
        r.update(ended_utc=now(),exit=code,workdir_still_empty=not list(Path(wd).iterdir()))
    (out / (name+'.jsonl')).write_bytes(raw)
    if err:
        (out / (name+'.stderr')).write_bytes(err)
    r['events_sha256']=digest(raw)
    events=[json.loads(s) for s in raw.splitlines() if s.strip()]
    r['events']=[e.get('item',{}).get('type',e['type']) for e in events]
    record['runs'].append(r)
    save(out/'runs.json',record)
    print(name,code,r['events'],flush=True)
    if code or not events or events[-1]['type']!='turn.completed':
        break
