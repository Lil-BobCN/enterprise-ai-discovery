"""Offline evidence checks for the prototype, from a clean checkout. Python 3.11+."""
from panel import *
import count as counter
import records, repair, walkthrough, choice, final_panel, resolve
from collections import Counter
if not __debug__:raise SystemExit('Use python3 -B without -O')
stats=Counter()
threads=set()
expected=set()
def sealed(p,cfg):
    data=get(D/p)
    assert data.pop('utc') and data==cfg,p

def inspect_row(path,tag,prompts,start=0,thread=None,fixture=False):
    r=get(path)
    expected.add(path)
    assert r['name']==tag and not r['interrupted'] and len(r['turns'])==len(prompts)-start,path
    routes=r['routes']
    assert good_routes(routes) and len(routes)>=len(prompts),path
    if not fixture:assert r['seal']==digest(D/'seal.json')
    for i,t in enumerate(r['turns'],start+1):
        if fixture:t=dict(t,audit=dict(t['audit'],empty_after=t['audit']['fixtures_unchanged']))
        assert check(t,prompts[:i]),path
        if thread is None:
            thread=t['thread_hash']
            assert thread not in threads,path
            threads.add(thread)
        assert t['thread_hash']==thread and t['start']<=t['end'],path
        stats['turns']+=1
        if not fixture:stats['text_tool_events']+=len(t['audit']['calls'])
    return thread,len(routes)

def evidence():
    start=manifest()
    # The original collector scanned variants/*.md before the later E and K experiments existed.
    for j in ('E','K'):del start['files'][str((D/f'variants/{j}.md').relative_to(ROOT))]
    sealed('seal.json',start)
    cfg,e=config()
    sealed('second.json',cfg)
    assert (D/'variants/E.md').read_text()==e
    for q,name in key().items():
        k,j,r=name.split('-')
        parent=q[0]=='Q'
        db=get(D/'cards.json') if parent else cfg['cards']
        inp=inputs(name) if parent else [(D/f'variants/{j}.md').read_text()+'\n'+entry.PREFIX+cfg['inputs'][k]]
        tid,count=inspect_row(D/f'sessions/{q}.json',name,inp)
        if k in db:
            for i in (1,2):
                prefix='disclosure' if parent else 'extra'
                codes,why=get(D/f'{prefix}{i}.json')[q]
                assert why and codes==''.join(x for x in 'STU' if x in codes)
                if not codes:break
                inp.append(''.join(db[k][c] for c in codes))
                tid,count=inspect_row(D/f'sessions/{q}-{i+1}.json',name,inp,i,tid)
        assert len(dialogue(q))==len(inp)
        stats['requests']+=count
    cfg,b=choice.config()
    sealed('choice.json',cfg)
    assert (D/'variants/K.md').read_text()==b
    for q,name in cfg['blind'].items():
        k,j,r=name.split('-')
        inp=[(D/f'variants/{j}.md').read_text()+'\n'+entry.PREFIX+cfg['inputs'][k]]
        tid,count=inspect_row(D/f'sessions/{q}.json',name,inp)
        if k in cfg['cards']:
            for i in (1,2):
                codes,why=get(D/f'give{i}.json')[q]
                assert why and codes==''.join(x for x in 'STU' if x in codes)
                if not codes:break
                inp.append(''.join(cfg['cards'][k][c] for c in codes))
                tid,count=inspect_row(D/f'sessions/{q}-{i+1}.json',name,inp,i,tid)
        assert len(final_panel.last(q))==len(inp)
        stats['requests']+=count
    stats['advisor']=len(threads)
    h=handoffs()
    assert get(D/'handoff.json')==h
    for q,item in h.items():
        stats['requests']+=inspect_row(D/f'readback/{q}.json',q,[item['input']])[1]
    stats['receivers']=len(h)
    for mod in [records,repair,counter]:
        m=mod.meta()
        sealed(mod.__name__+'.json',m)
        for q,(n,j,r) in m['order'].items():
            p=D/f'records/{q}.json'
            row=get(p)
            assert row['seal']==digest(D/(mod.__name__+'.json'))
            text=(D/f'variants/{j}.md').read_text()+'\n'+entry.PREFIX+m['opening']
            stats['requests']+=inspect_row(p,q,[text],fixture=True)[1]
            stats['with_files']+=1
            stats['commands']+=len(row['commands'])
            stats['nonzero']+=sum(x['exit_code']!='0' for x in row['commands'])
    print('Business sessions:',dict(stats))
    for f in ('sessions','readback','records'):
        assert set((D/f).glob('*.json'))=={p for p in expected if p.parent.name==f}
    assert (D/'对照原话.html').read_text()==walkthrough.build()

def judges():
    jobs={}
    for i in range(len(groups())):
        for rnd in (1,2,3):jobs.update(panels(i,rnd))
    counts=Counter(q for batch in jobs.values() for q in batch)
    assert set(counts.values())=={2}
    current={}
    for i in [1,2,3]:current.update(final_panel.jobs_for(i))
    counts.update(q for batch in current.values() for q in batch)
    assert set(counts.values())=={2}
    assert len(counts)==stats['turns']-stats['with_files']
    jobs.update(get(D/'third.json'))

    texts={label:prompt(ids,label) for label,ids in jobs.items()}
    texts.update({k:final_panel.last_prompt(v) for k,v in current.items()})
    texts.update({k:resolve.dispute_prompt(v) for k,v in get(D/'disputes.json').items()})
    for mod in (records,repair,counter):
        for label,ids in mod.file_groups().items():texts[label]=mod.file_prompt(ids)
    for label,text in texts.items():
        stats['requests']+=inspect_row(D/f'reviews/{label}.json',label,[text])[1]
    assert set((D/'reviews').glob('*.json'))=={p for p in expected if p.parent.name=='reviews'}
    import index_results
    assert (D/'index.md').read_text()==index_results.reveal()
    assert (D/'fragments.md').read_text()==index_results.fragments()
    assert set(index_results.conflicts(index_results.ratings())) <= {x for f in ('third.json','disputes.json') for ids in get(D/f).values() for x in ids}
    print('Review sessions:',len(texts),'Total unique sessions:',len(threads),'Cumulative:',dict(stats))

    leftovers=sorted((D/'overlap').glob('*.json'))
    for path in leftovers:
        assert get(path)['excluded'] and path.name in {p.name for p in (D/'reviews').glob('*.json')}
        inspect_row(path,path.stem,[texts[path.stem]])
    print(len(leftovers),'duplicate reviewer sessions archived separately, excluded from comparisons')

def checksums(save=False):
    items=[p for p in sorted(D.rglob('*')) if p.is_file() and p.name!='SHA256SUMS' and '__pycache__' not in p.parts and p.name!='.DS_Store']
    txt=''.join(digest(p)+'  '+str(p.relative_to(D))+'\n' for p in items)
    if save:(D/'SHA256SUMS').write_text(txt)
    else:assert (D/'SHA256SUMS').read_text()==txt
    print(len(items),'files checked')
if __name__=='__main__':
    evidence()
    judges()
    checksums(sys.argv[1:]==['seal'])
