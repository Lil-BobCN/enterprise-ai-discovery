from pathlib import Path
import json,hashlib,sys
P=Path(__file__).resolve().parent
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def get(p):return json.loads(p.read_text())
def collect(main_only=False):
    fixed=get(P/'fixed.json')
    seen=set()
    sets={}
    index={}
    for folder in ([P/'raw'] if main_only else [P/'raw',P/'held/raw']):
        for path in sorted(folder.iterdir()):
            name,version=path.name.rsplit('-',1)
            key=sha('临窗'+path.name)[:6]
            rows=[]
            hashes=[]
            index[key]=str(path.relative_to(P))
            files=sorted(path.glob('[0-9]*.json'),key=lambda p:int(p.stem))
            assert files,path
            for i,f in enumerate(files,1):
                r=get(f)
                a=r['audit']
                assert int(f.stem)==i and a['turns']==i
                if i==1:
                    tid=r['thread_hash']
                    assert tid and tid not in seen
                    seen.add(tid)
                assert tid==r['thread_hash']
                prompt=r['input']
                if name in fixed:assert prompt==fixed[name][i-1]
                if name=='natural':
                    c=get(P/'hotel/cards.json')
                    c['pending']='我还得等财务回话。'
                    assert prompt==c['start' if i==1 else get(path/f'choice{i-1}.json')['key']]
                if i==1:
                    import entry
                    prompt=(P/(version+'.md')).read_text()+'\n'+entry.PREFIX+prompt
                hashes.append(sha(prompt))
                assert hashes==a['logged_prompt_hashes'] and hashes[-1]==r['prompt_sha256']
                assert a['inputs_match'] and a['empty_after'] and a['same_workdir'] and not (a['calls'] or a['compactions'] or a['injected_markers'])
                assert a['model']==[entry.MODEL] and a['subagents']==['disabled'] and a['effort']==['max']
                assert r['exit']==0 and not r['errors'] and r['messages'] and not r['timeout']
                assert len([t for t in r['routes'] if t['status_code']==200 and t['model']=='deepseek-flash'])>=i,f
                assert r['start']<=r['end'] and (i==1 or last<=r['start'])
                last=r['end']
                rows.append([r['input'],[m['text'] for m in r['messages']]])
            if name in fixed:assert len(rows)==len(fixed[name])
            sets[key]=rows
    assert all({v[-1] for v in index.values() if v[:-1]==base}==set('ABC') for base in {v[:-1] for v in index.values()})
    assert all('raw/'+n+'-A' in index.values() for n in [*fixed,'natural'])
    if not main_only:
        assert len(index)==48 and sum(map(len,sets.values()))==159
    return dict(sorted(sets.items())),index
if __name__=='__main__':
    data,idx=collect()
    first=get(P/'first.json')
    assert first=={k:v for k,v in data.items() if idx[k].startswith('raw/')}
    for name,obj in [('blind',data),('map',idx),('second',{k:v for k,v in data.items() if k not in first})]:
        s=json.dumps(obj,ensure_ascii=False,indent=2)+'\n'
        p=P/(name+'.json')
        if 'build' in sys.argv:p.write_text(s)
        assert p.read_text()==s
    print(len(idx),'sessions',sum(map(len,data.values())),'turns')
