"""Offline replay of pairing, masking, original inputs, handovers, totals and the demo."""
from collections import Counter, defaultdict
import json
from lab import D, get, seal, fixed, order, sha, verify, cases, text, path, entry, prompts
from build import build, page
from inputs import r0, rules, local, ban, r1, short, who
s=get(seal)
assert sha(D/'key.json')==s['key']
assert all(s[k]==v for k,v in fixed().items())
key=get(D/'key.json')
assert list(key.values())==s['order']==order()
verify(key)
def first(k):return cases[k]['turns'][0]
for k,v in rules.items():assert first(k)==r0+v+local+r1+short
assert first('R禁')==first('R同').replace(local,ban)
for k,v in who.items():assert first(k)==first('F独').replace(who['F独'],v)
assert first('F宽')==first('F人').replace('最多等7分钟','最多等22分钟')
for n,k in [(6000,'H占'),(5000,'H平')]:
    assert first(k)==first('H漏').replace('留0个',f'留{n}个')
from inputs import miss,ok
assert first('H全')==first('H漏').replace(miss,ok)
assert first('R续')==first('R同')
for code in 'RF':
    live=cases[code+'续']['turns']
    fixed_turn=first(code+'固')
    assert fixed_turn.startswith('前情记录（按时间先后）\n'+'\n'.join(live[:-1])+'\n')
    assert fixed_turn.endswith('本次我说：'+live[-1])
for p in sorted((D/'availability').glob('*.json'))+list((D/'after-pause').glob('*.json')):
    a=get(p)
    assert a['turn']['prompt_sha256']==entry.sha(a['prompt']) and a['turn']['audit']['inputs_match']
    assert all(x['request_model']==a['model'] for x in a['routes'])
data,ledger=build(key)
assert (D/'退路复验.html').read_text()==page(data)
assert (D/'index.md').read_text()=='\n'.join(ledger)+'\n'
cost=defaultdict(Counter)
notes=[]
for c in cases:
    lines=[]
    for q in sorted(key):
        case,v,r=key[q]
        if c!=case:continue
        for n in list(range(1,len(cases[c]['turns'])+1))+([0] if cases[c]['receive'] else []):
            p=path(q,n);role='顾问' if n else '接手';stats=cost[v,role]
            if not p.exists():
                stats['缺上游']+=1
                continue
            row=get(p);t=row['turn']
            label='接手' if n==0 else f'第{n}轮'
            lines.extend(['## '+q+' '+label,'',text(q,n) if row['ok'] else '技术例外',''])
            if not row['ok']:
                stats['中断']+=1
                assert row['seal']==sha(seal)
                seq=prompts(c,v)[:n]
                assert n and t['exit']==1 and not t['messages'] and t['errors']
                assert t['audit']['inputs_match'] and t['prompt_sha256']==entry.sha(seq[-1])
                assert t['audit']['logged_prompt_hashes']==list(map(entry.sha,seq))
                assert t['audit']['model']==[entry.MODEL] and not t['audit']['calls']
                assert t['thread_hash']==get(path(q,1))['turn']['thread_hash']
                assert [x['status_code'] for x in row['routes']][-2:]==[503,429]
                notes.append((q,n,[x['status_code'] for x in row['routes']]))
                continue
            stats['有效轮']+=1
            stats['字']+=len(text(q,n))
            stats['毫秒']+=t['duration_ms']
            stats['输入']+=t['usage'][-1]['input_tokens']
            stats['输出']+=t['usage'][-1]['output_tokens']
            stats['多条可见消息']+=int(len(t['messages'])>1)
            if any(x in text(q,n) for x in ('切换账号','使用限制','已切换账户','限流','额度用尽')):
                notes.append((q,n,'核对服务提示'))
    assert (D/'masked'/(c+'.md')).read_text()=='\n'.join(lines)
print(*sorted(cost.items()),sep='\n')
print(notes)
from statistics import median
for role in ('顾问','接手'):
    matched=defaultdict(dict)
    for q,(c,v,r) in key.items():
        for n in (range(1,len(cases[c]['turns'])+1) if role=='顾问' else [0]):
            if path(q,n).exists() and get(path(q,n))['ok']:
                matched[c,r,n][v]=len(text(q,n))
    complete=[a for a in matched.values() if len(a)==3]
    print(role,len(complete),{v:(sum(x[v] for x in complete),median(x[v] for x in complete)) for v in s['versions']})
