"""Offline checks, Python 3.11+. No provider, network, git history or model commands needed."""
from viewer import *
from ledger import verify_ledgers, received
from report import render
import zipfile
from collections import Counter
if not __debug__:raise SystemExit('请去掉 -O，以便执行全部核对。')
def main():
    meta=get(D/'seal.json')
    assert meta.pop('utc') and meta.pop('catalog') and meta==manifest()
    for key,h in get(OLD/'freeze.json')['sha256'].items():assert digest(ROOT/key)==h
    assert (D/'variants/A.md').read_bytes()==(ROOT/'skills/enterprise-discovery/SKILL.md').read_bytes()
    with zipfile.ZipFile(ROOT/'trial/企业经营问题顾问-信息条件版.zip') as z:
        assert z.read('enterprise-discovery/SKILL.md')==(D/'variants/A.md').read_bytes()
    assert set(names)==set(cases['inputs']) and len(order)==len(names)*6==84
    assert len(set(tuple(x) for x in order.values()))==84
    for g in ('ask','fixed','files'):
        jobs=[row for q,row in order.items() if group(q)==g]
        half=len(jobs)//2
        assert jobs[half:]==[[k,v,2] for k,v,i in reversed(jobs[:half]) if i==1]
    for o in verify_ledgers():print(o)
    for n in (1,2):
        cards=get(D/f'give{n}.json')
        assert set(cards)=={q for q in order if group(q)=='ask' and path(q,n).exists()}
        for q,(code,why) in cards.items():
            assert why and code==''.join(c for c in 'SPOCBTU' if c in code)
            assert bool(code)==path(q,n+1).exists()
    expected=set()
    tids=set()
    totals=Counter()
    def inspect(p,inputs,prior=None,files=None):
        assert p not in expected
        expected.add(p)
        r=get(p)
        assert r['seal']==digest(D/'seal.json')
        t=r['turn']
        if p==path('B903',1):
            assert r['interrupted'] and t['audit']['calls']==['function_call'] and t['nonmessage_items']==['tool_call']
            assert check(dict(t,audit=dict(t['audit'],calls=[])),inputs,False)
            assert not path('B903',2).exists()
            totals['excluded']+=1
        else:assert not r['interrupted'] and check(t,inputs,bool(files)),p
        assert good(r['routes']) and len(r['routes'])>=len(inputs)
        if prior:assert t['thread_hash']==prior
        else:
            assert t['thread_hash'] not in tids,p
            tids.add(t['thread_hash'])
        if files:
            assert set(received(r,files))==set(files)
            assert len(r['commands'])==t['nonmessage_items'].count('command_execution')
            totals['commands']+=len(r['commands'])
            totals['failed_commands']+=sum(z['exit_code']!='0' for z in r['commands'])
        else:assert r['commands']==[]
        assert t['start']<=t['end']
        return t
    thirds=get(D/'third.json')
    for q,(k,v,i) in order.items():
        prompts=[]
        prev=None
        review_end=''
        for n in range(1,rounds(q)+1):
            prompts.append(prompt(q,n))
            files=cases['materials'][k[4:]] if group(q)=='files' else None
            t=inspect(path(q,n),prompts,prev,files)
            assert t['start']>review_end,(q,n)
            prev=t['thread_hash']
            totals['business_turns']+=1
            for j in range(1,4 if [q,n] in thirds else 3):
                a=inspect(D/'reviews'/f'{q}-{n}-{j}.json',[review(q,n)])
                assert a['start']>t['end']
                if j<=2:review_end=max(review_end,a['end'])
                else:assert a['start']>review_end
                totals['readings']+=1
        assert prev
    assert expected=={p for sub in ('reviews','sessions') for p in (D/sub).glob('*.json')}
    assert (D/'同一份看板.html').read_text()==make()
    assert (D/'index.md').read_text()==render()
    assert len(tids)==len(order)+totals['readings']
    sums=D/'SHA256SUMS'
    files=[p for p in sorted(D.rglob('*')) if p.is_file() and p!=sums and '__pycache__' not in p.parts and p.name!='.DS_Store']
    assert sums.read_text()==''.join(f'{digest(p)}  {p.relative_to(D)}\n' for p in files)
    print('通过',len(order),'个业务会话',dict(totals),len(files),'份文件')
if __name__=='__main__':main()
