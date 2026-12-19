from lab import *
def config():
    a=variants()['A']
    line=a.splitlines()[23]
    e=a.replace(line,'''- **先把准备采用的数字和它的出处对上。** 如果要据一栏数字决定是否达标、付多少或能不能办，先对照两件事：规则要求谁做完哪一步，出数的那张表实际按谁的哪一步记。名称相同也可能是两件事。制度写得很清楚、总数也对，仍不能证明报表就是按制度记的。材料没有交代这一栏怎么产生，就别把它当目标结果，连“如果只差几项就能办”也要有依据。直接问知情人按规则实际核过的结果，或请他确认这一栏的记录办法。已经核过，或已有足以定夺的界限，直接用，不要求重查。
'''+line)
    v={'A':a,'E':e}
    d,c=cases()
    data={k:d[k]['opening'] for k in ('award','accept','close','low','exact','bound','decide','correct','ready')}
    t='我是社区报老板。投放商按读者本人签收的份数逐份结算，每份5元。今天约定的200份均在日报内，每份一条，没有重复。投放日报写着“投递200份，成功190份”。就这批，除此没有其他付款条件。我手里有发行主管核过的结论，能直接回答。今天结算单金额能填950元吗？'
    data['paper']=t
    data['door']=t+'主管查明，日报的成功按投递员拍下门口照片计。'
    data['signed']=t+'主管查明，日报的成功按读者本人签收计。'
    c['paper']={'S':'主管查明，日报的成功按投递员拍下门口照片计。','T':'发行主管逐份对过全部200份的签收凭证，只有182份由读者本人签收。','U':'这点我没有其他信息。'}
    del c['studio']
    rng=random.Random(80123)
    jobs=[]
    for part in [c,[k for k in data if k not in c]]:
        group=[f'{k}-{j}-1' for k in part for j in (v if k in ('award','paper','signed','door') else ['E'])]
        rng.shuffle(group)
        jobs+=group+[x[:-1]+'2' for x in group[::-1]]
    ns=list(range(301,301+len(jobs)))
    rng.shuffle(ns)
    return dict(inputs=data,cards=c,order=jobs,blind={f'R{n}':k for n,k in zip(ns,jobs)},
                files={p:digest(D/p) for p in ['second.md','second.py','seal.json','lab.py','design.py']},
                versions={k:entry.sha(b) for k,b in v.items()}),e

def extra(q,plan):
    k=plan['blind'][q].split('-')[0]
    prompts=[plan['inputs'][k]]
    rows=[get(D/'sessions'/f'{q}.json')]
    for i in (1,2):
        p=D/'sessions'/f'{q}-{i+1}.json'
        if p.exists():
            codes=get(D/f'extra{i}.json')[q][0]
            prompts.append(''.join(plan['cards'][k][x] for x in codes))
            rows.append(get(p))
    return [dict(input=p,output=t) for p,t in zip(prompts,sum([messages(r) for r in rows],[]))]

if __name__=='__main__':
    mode=sys.argv[1]
    plan,e=config()
    if mode=='seal':
        with (D/'variants/E.md').open('x') as f:f.write(e)
        save(D/'second.json',dict(plan,utc=entry.utc()))
        sys.exit()
    stored=get(D/'second.json')
    assert stored.pop('utc') and stored==plan and (D/'variants/E.md').read_text()==e
    keys=plan['blind']
    def worker(q):
        name=keys[q]
        k,j,r=name.split('-')
        target=D/'sessions'/f'{q}.json'
        if mode in ['fixed','inquiry']:
            if target.exists():return
            call(name,[(D/f'variants/{j}.md').read_text()+'\n'+entry.PREFIX+plan['inputs'][k]],target,keep=k in plan['cards'])
        else:
            i=int(mode)
            dest=D/'sessions'/f'{q}-{i+1}.json'
            prev=state_dir()/(q+('' if i==1 else '-2')+'.json')
            if dest.exists() or not prev.exists(): return
            item=get(prev)
            codes,reason=get(D/f'extra{i}.json')[q]
            if not codes:shutil.rmtree(item['root'])
            else:call(name,[''.join(plan['cards'][k][x] for x in codes)],dest,resume=item,keep=i==1)
            prev.unlink()
    if mode=='read':
        for q in sorted(keys):
            if keys[q].split('-')[0] in plan['cards']:
                tr=extra(q,plan)
                if len(tr)==int(sys.argv[2]): print(q,tr[-1]['output'])
    elif mode in ('inquiry','fixed'):batch([q for q,n in keys.items() if (n.split('-')[0] in plan['cards'])==(mode=='inquiry')],worker)
    else:batch([q for q in keys if q in get(D/f'extra{mode}.json')],worker)
