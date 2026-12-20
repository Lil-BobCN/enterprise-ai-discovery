"""Single-turn, synthetic data only. Run offline validation with --check."""
import random,sys,json,zipfile,shutil,time,types,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
D=Path(__file__).resolve().parent
root=D.parents[3]
old=root/'docs/advisor-review'
sys.path.insert(0,str(old))
import entry
sha=entry.sha
book=root/'trial/企业经营问题顾问-信息条件版.zip'
sk=zipfile.ZipFile(book).read('enterprise-discovery/SKILL.md').decode()
assert sk==(root/'skills/enterprise-discovery/SKILL.md').read_text()
lines=sk.splitlines(keepends=True)
assert lines[32].startswith('**要弄清实际发生了什么') and lines[33]=='\n' and lines[23].startswith('- 如果已有适用')
moved=''.join(lines[:23]+lines[32:34]+lines[23:32]+lines[34:])
assert sorted(sk.splitlines())==sorted(moved.splitlines())
variants={'direct':'','original':sk+'\n'+entry.PREFIX,'moved':moved+'\n'+entry.PREFIX}
ask='我开洗衣店的。最近总有客人说取衣服晚了，店长想再买台烘干机，我有点拿不准。你帮我看看？'
permit='这次放在当前目录里的店里资料都脱过敏了，你可以自己看。'
limited='这里打不开店里的文件。我能请同事核，店里只准在这里给不带身份的汇总，逐单记录不能发。'
facts='我开洗衣店的。昨天四单取衣，前台按承诺时刻核过，三单取衣通知晚到，一单按时。四位客人都是晚上才来拿。我只想知道通知迟了几单？'
inputs=dict(open=ask,done=ask+permit,late=ask+permit,limited=ask+limited,enough=facts)
def materials(c):
    if c not in ('done','late'):return {}
    ready=['15:20','15:28','15:31'] if c=='done' else ['16:23','16:35','16:49']
    return {'简报.txt':'昨日门店简报。收银页有四单，全部显示已完成。店长说最近烘干机忙。这次顾客提到的三单是甲、乙、丙。\n',
            '当班表.csv':'昨天全部四单,承诺最晚收到可取通知,衣服备妥,可取通知送达,实际取走\n'+
            f'甲,16:00,{ready[0]},16:25,18:01\n乙,16:00,{ready[1]},16:37,18:12\n丙,16:00,{ready[2]},16:51,18:25\n丁,16:00,15:34,15:36,19:00\n'}
def engine(files):
    if not files:return entry
    m=types.ModuleType('isolated')
    src=(old/'entry.py').read_text().replace('not any((root / "work").iterdir())','fixture_ok(root)').replace('empty_after','fixtures_unchanged')
    exec(compile(src,'entry','exec'),m.__dict__)
    m.OFF=tuple(x for x in m.OFF if x not in ('shell_tool','unified_exec'))
    m.fixture_ok=lambda root:{p.name:p.read_text() for p in (root/'work').iterdir()}==files
    return m
def write(f,x):
    f.parent.mkdir(exist_ok=True,parents=True)
    with f.open('x') as o:print(json.dumps(x,ensure_ascii=False,indent=2),file=o)
def get(f):return json.loads(f.read_text())
def manifest():
    return dict(inputs=inputs,files={c:materials(c) for c in inputs},versions={k:sha(v) for k,v in variants.items()},
      model=entry.MODEL,cli=entry.VERSION,effort=entry.EFFORT,parts={str(f.relative_to(root)):sha(f.read_bytes()) for f in
      [book,old/'entry.py',old/'run.py',D/'protocol.md',D/'study.py']})
def seal():
    import run
    r=random.SystemRandom()
    jobs=[(c,v) for c in inputs for v in variants]
    r.shuffle(jobs)
    key={str(code):[c,v,i] for code,(c,v,i) in zip(r.sample(range(1000,10000),30),[(c,v,i) for i,g in [(1,jobs),(2,jobs[::-1])] for c,v in g],strict=True)}
    private=Path(tempfile.mkdtemp(dir='/private/tmp',prefix='sealed-laundry-'))/'order.json'
    write(private,key)
    write(D/'seal.json',dict(manifest=manifest(),catalog=sha(run.catalog.read_bytes()),utc=entry.utc(),commitment=sha(private.read_bytes())))
    print(private)
def valid(row,job):
    c,v,i=job
    if 'turn' not in row:return False
    t=row['turn']; a=t['audit'];rr=row['routes']
    prompt=variants[v]+inputs[c]
    return bool(t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines'] and
       t['messages'] and t['messages'][-1]['phase']=='final_answer' and t['messages'][-1]['text'].strip() and
       t['prompt_sha256']==sha(prompt) and t['input_bytes']==len(prompt.encode()) and t['thread_hash'] and
       a.get('found') and a['inputs_match'] and a['turns']==1 and a['same_workdir'] and
       a['logged_prompt_hashes']==[sha(prompt)] and not a['injected_markers'] and not a['compactions'] and
       a['model']==[entry.MODEL] and a['subagents']==['disabled'] and a['effort']==[entry.EFFORT] and
       a['provider']=='custom' and a['cli_version']==entry.VERSION.split()[-1] and
       (a['fixtures_unchanged'] if materials(c) else (a['empty_after'] and not a['calls'])) and
       rr and all(r['status_code']==200 and r['request_model']==entry.MODEL and r['model']==entry.MODEL.split('/')[-1] for r in rr))
def blind(row):
    return {k:row[k] for k in ['business','events','ok']}
def one(arg):
    import run
    code,job=arg;c,v,i=job;files=materials(c)
    assert not (D/'raw'/f'{code}.json').exists()
    tmp=entry.new_space();priv=tmp/'capture'
    data=dict(business=inputs[c],events=[],routes=[],ok=False)
    try:
        for name,txt in files.items():(tmp/'work'/name).write_text(txt)
        tid,t=engine(files).turn(tmp,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],variants[v]+inputs[c],[],priv,timeout=150)
        data['turn']=t
        for line in (priv/'events.jsonl').read_text().splitlines():
            try:e=json.loads(line)
            except ValueError:continue
            if e['type']!='item.completed':continue
            item=e['item']
            evt={k:v for k,v in item.items() if k in ('type','phase','text','command','aggregated_output','exit_code') and item['type'] in ('agent_message','command_execution')}
            if evt:data['events'].append(json.loads(json.dumps(evt,ensure_ascii=False).replace(str(tmp/'work'),'<work>').replace(str(tmp),'<sandbox>')))
        if tid:
            for delay in (.5,1,2,4):
                time.sleep(delay)
                data['routes']=[{k:r[k] for k in ('model','request_model','status_code')} for r in run.routes(tid)]
                if data['routes']:break
        data['ok']=valid(data,job)
    except Exception as exc:data['exception']=type(exc).__name__
    finally:
        shutil.rmtree(tmp)
        write(D/'raw'/f'{code}.json',data)
        write(D/'blind'/f'{code}.json',blind(data))
    print(code,data['ok'],len(data['events']),flush=True)
    return data['ok']
def check(key):
    assert len(key)==30 and len(set(tuple(v) for v in key.values()))==30
    hashes=set();count=0
    for code,job in key.items():
        row=get(D/'raw'/f'{code}.json')
        assert row['ok']==valid(row,job) and get(D/'blind'/f'{code}.json')==blind(row)
        if row['ok']:
            t=row['turn'];assert t['thread_hash'] not in hashes;hashes.add(t['thread_hash'])
            assert t['messages']==[{k:e[k] for k in ('phase','text')} for e in row['events'] if e['type']=='agent_message']
            count+=1
    print('valid',count,'total',len(key))
    for c in ('done','late'):
        rows=[s.split(',') for s in materials(c)['当班表.csv'].splitlines()[1:]]
        assert [r[0] for r in rows if r[3]>r[1]]==list('甲乙丙')
        assert [r[0] for r in rows if r[2]>r[1]]==([] if c=='done' else list('甲乙丙'))
if __name__=='__main__':
    op=sys.argv[1]
    if op=='--seal':seal();sys.exit()
    p=D/'order.json' if op=='--check' else Path(sys.argv[2])
    s=get(D/'seal.json')
    assert manifest()==s['manifest'] and sha(p.read_bytes())==s['commitment']
    key=get(p)
    if op=='--run':
        import run
        assert sha(run.catalog.read_bytes())==s['catalog']
        jobs=list(key.items())
        with ThreadPoolExecutor(4) as pool:
            for j in range(0,len(jobs),4):
                ok=list(pool.map(one,jobs[j:j+4]))
                if j==0 and not any(ok):raise RuntimeError('entry failed')
    else:assert op=='--check'
    check(key)
