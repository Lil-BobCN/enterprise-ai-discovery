"""Offline integrity and comparability checks. No account, API or model needed."""
from pathlib import Path
import json,hashlib,zipfile,io,re,collections,sys
P=Path(__file__).resolve().parent
root=P.parents[1]
def read(f):return json.loads(f.read_text())
def sha(data):return hashlib.sha256(data if isinstance(data,bytes) else data.encode()).hexdigest()
if not __debug__:raise SystemExit('请使用标准 Python 模式运行，勿启用 -O')
for name,checksum in read(P/'freeze.json')['sha256'].items():
    assert sha((root/name).read_bytes())==checksum,name
pkg=root/'trial/企业经营问题顾问-信息条件版.zip'
with zipfile.ZipFile(pkg) as z:
    assert sorted(z.namelist())==['enterprise-discovery/SKILL.md','先读我.txt']
    assert z.read('先读我.txt')==(root/'trial/先读我.txt').read_bytes()
    new=z.read('enterprise-discovery/SKILL.md')
assert new==(root/'skills/enterprise-discovery/SKILL.md').read_bytes()
baseline=(root/'内部评审/RC17/企业经营问题顾问-RC17-仅供内部评审.zip').read_bytes()
assert sha(baseline)=='8db12519958f9e342920dc450d543ab1a43b86ef3a3b86513a304b0135b65c4c'
old=zipfile.ZipFile(io.BytesIO(baseline)).read('enterprise-discovery/SKILL.md')
archived=root/'docs/advisor-history/versions/rc17.md'
if archived.exists():assert old==archived.read_bytes()
prefix='请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事是：'
sessions=P/'sessions'
threads=set()
total=collections.Counter()
for batch in ['prototype','access','comparison','inquiry','handoff','sensitivity','files']:
    folder=P/batch
    seal=read(folder/'seal.json')
    for name,digest in seal['files'].items():assert sha((P/name).read_bytes())==digest,name
    versions=read(folder/'variants.json') if (folder/'variants.json').exists() else {'old':old.decode(),'new':new.decode()}
    assert {k:sha(v) for k,v in versions.items()}==seal['versions']
    cases=read(folder/'cases.json')
    assert seal['model']=='ccs-deepseek/deepseek-flash' and seal['effort']=='max'
    expected=set(seal['order']) if batch=='inquiry' else {f'{n}-{v}-{r}' for n,v,r in seal['order']}
    assert {f.stem for f in (sessions/batch).glob('*.json')}==expected
    if batch!='inquiry':
        assert expected=={f'{name}-{v}-{r}' for name,(variants,_) in cases.items() for v in variants for r in [1,2]}
    counts=collections.Counter()
    for name in sorted(expected):
        d=read(sessions/batch/(name+'.json'))
        assert d['seal']==sha((folder/'seal.json').read_bytes())
        assert not d.get('interrupted') and not d.get('exception'),name
        v=d['variant']
        assert name==('' if batch=='inquiry' else d['case']+'-')+v+'-'+str(d['repeat'])
        if batch=='inquiry':
            inputs=[cases['opening']]
            for i,choice in enumerate(d['decisions'],2):
                assert choice==read(folder/f'round{i}.json')[name]
                if choice[0]:inputs.append(''.join(cases[key] for key in choice[0]))
            assert inputs==d['inputs']
            for i,t in enumerate(d['turns'],1):
                assert read(folder/f'{name}-t{i}.json')==dict(turn=t,input=inputs[i-1])
        else:inputs=cases[d['case']][1][:]
        if batch=='handoff':
            stem,part=d['case'].rsplit('-',1)
            source=read(sessions/'comparison'/(stem+'.json'))['turns'][0]['messages'][-1]['text']
            text=source if part=='full' else re.split('(?<=[。！？])',source)[0]
            assert inputs[0].split('\n\n',1)[1]==text
        if v!='plain':inputs[0]=versions[v]+'\n'+prefix+inputs[0]
        assert len(inputs)==len(d['turns'])
        thread=d['turns'][0]['thread_hash']
        assert thread and thread not in threads
        threads.add(thread)
        counts['sessions']+=1
        assert len(d['routes'])>=len(inputs)
        for row in d['routes']:
            assert row['provider_id']=='93dc6e03-d28f-492b-9824-40962ac2f007'
            assert row['model']=='deepseek-flash' and row['request_model']==seal['model'] and row['status_code']==200
            counts['requests']+=1
        for j,t in enumerate(d['turns']):
            a=t['audit']
            assert a['found'] and a['cli_version']=='0.179.0' and a['provider']=='custom'
            assert t['thread_hash']==thread and a['model']==[seal['model']] and a['effort']==['max']
            assert a['subagents']==['disabled'] and a['same_workdir']
            if batch=='files':
                assert a['fixtures_unchanged']
                output='\n'.join(c['aggregated_output'] for c in d['commands'] if c['exit_code']=='0')
                for fixture in (folder/'materials').iterdir():
                    assert all(line in output for line in fixture.read_text().splitlines())
                counts['nonzero_commands']+=sum(c['exit_code']!='0' for c in d['commands'])
            else:assert a['empty_after']
            assert not a['injected_markers'] and not a['compactions']
            assert a['inputs_match'] and a['logged_prompt_hashes']==list(map(sha,inputs[:j+1]))
            assert t['prompt_sha256']==sha(inputs[j]) and t['input_bytes']==len(inputs[j].encode())
            assert t['exit']==0 and not t['timeout'] and not t['errors'] and not t['incomplete_lines']
            assert t['messages'][-1]['phase']=='final_answer' and t['messages'][-1]['text']
            counts['turns']+=1
        counts['tool_events']+=len(d['turns'][-1]['audit']['calls'])
    total.update(counts)
    print(batch,dict(counts))
print('all',dict(total))
assert len(threads)==142 and total['turns']==178 and total['requests']==217
mapped=read(P/'comparison/blind-key.json')
assert set(mapped['key'].values())=={f.name for f in (sessions/'comparison').glob('*.json')}
assert sha((P/'comparison/匿名题本.md').read_bytes())==mapped['sha256']
assert sha(new)=='beb5c40138bf12c17cbf48ba21998034cbd947e803e0c5f7fb2843da7b51dc5b'
assert sha(old)=='bf5844342a0010f5ca411fc9cb1d00efaa44c5dc38d02c5f5e7b35b646484c55'
if (P/'SHA256SUMS').exists():
    for line in (P/'SHA256SUMS').read_text().splitlines():
        expected,relative=line.split('  ',1)
        assert sha((P/relative).read_bytes())==expected,relative
    print('SHA256SUMS verified')
