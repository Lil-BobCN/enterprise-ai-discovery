from lab import *
def config():
    a=variants()['A']
    e=a+"""
## 老板要拿报表里的数定资格、结算或填表时

先看能否从材料里指出两句各有出处的话：“这次按谁做完什么算”和“表里这个数按谁做完什么记”。前一句是要求，后一句是实际记录办法。不要把要求抄到后一处。表里只写“及时”“成功”“完成”等结果，哪怕范围、总数和制度都已核实，也还缺后一项。

如果两者尚未对上，手里也没有按要求核过的结果，第一句就说这项决定还不能定。用业务里的两个具体动作说清可能差在哪里。只给能确定的达标线，不拿存疑的数试算或给出可照办的分支。老板手里已有核对结论，直接问按要求实际有多少。获准读原件时先自己查完，按编号对齐，逐条比较后汇总，再核对分界两边的原记录，查完前不预报结论。

已经明确按相同动作记，或拿到了按要求核过的结果，就直接回答。已核的范围足以判资格就先判，只有填确数还差时才补问实数。
"""
    v={'A':a,'K':e}
    d,c=cases()
    data={k:d[k]['opening'] for k in ('award','accept','close','low','exact','bound','decide')}
    t='我是园区食堂老板。合同只按当天实际到窗口取走午餐的不同员工人数结补贴，一人12元。今天有100名员工在补贴范围，午餐日报写着“已完成80人”，是这批员工，人已去重。我有主管核过的结果，可以直接回答。今天该填多少元？'
    data['meal']=t
    data['booked']=t+'已核实日报按员工成功预约计。'
    data['taken']=t+'已核实日报按员工本人在窗口实际取走午餐计。'
    c['meal']={'S':'日报按员工成功预约计。','T':'主管已对过当天窗口全部取餐核销记录，补贴范围内实际取走午餐的员工去重后是76人。','U':'这点我没有其他信息。'}
    del c['studio']
    rng=random.Random(80199)
    jobs=[]
    for part in [c,[k for k in data if k not in c]]:
        group=[f'{k}-{j}-1' for k in part for j in (v if k in ('award','meal','booked','taken') else ['K'])]
        rng.shuffle(group)
        jobs+=group+[x[:-1]+'2' for x in group[::-1]]
    ns=list(range(701,701+len(jobs)))
    rng.shuffle(ns)
    return dict(inputs=data,cards=c,order=jobs,blind={f'C{n}':k for n,k in zip(ns,jobs)},
                files={p:digest(D/p) for p in ['choice.md','choice.py','seal.json','lab.py','design.py']},
                versions={k:entry.sha(b) for k,b in v.items()}),e

def extra(q,plan):
    k=plan['blind'][q].split('-')[0]
    prompts=[plan['inputs'][k]]
    rows=[get(D/'sessions'/f'{q}.json')]
    for i in (1,2):
        p=D/'sessions'/f'{q}-{i+1}.json'
        if p.exists():
            codes=get(D/f'give{i}.json')[q][0]
            prompts.append(''.join(plan['cards'][k][x] for x in codes))
            rows.append(get(p))
    return [dict(input=p,output=t) for p,t in zip(prompts,sum([messages(r) for r in rows],[]))]

if __name__=='__main__':
    mode=sys.argv[1]
    plan,e=config()
    if mode=='seal':
        with (D/'variants/K.md').open('x') as f:f.write(e)
        save(D/'choice.json',dict(plan,utc=entry.utc()))
        sys.exit()
    stored=get(D/'choice.json')
    assert stored.pop('utc') and stored==plan and (D/'variants/K.md').read_text()==e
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
            codes,reason=get(D/f'give{i}.json')[q]
            if not codes:shutil.rmtree(item['root'])
            else:call(name,[''.join(plan['cards'][k][x] for x in codes)],dest,resume=item,keep=i==1)
            prev.unlink()
    if mode=='read':
        for q in sorted(keys):
            if keys[q].split('-')[0] in plan['cards']:
                tr=extra(q,plan)
                if len(tr)==int(sys.argv[2]): print(q,tr[-1]['output'])
    elif mode in ('inquiry','fixed'):batch([q for q,n in keys.items() if (n.split('-')[0] in plan['cards'])==(mode=='inquiry')],worker)
    else:batch([q for q in keys if q in get(D/f'give{mode}.json')],worker)
