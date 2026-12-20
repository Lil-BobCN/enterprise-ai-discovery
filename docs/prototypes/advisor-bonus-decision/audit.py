from mask import *
import csv,io
facts={k:(q,f) for k,q,f in cases()}
def table(s):
    return list(csv.reader(io.StringIO(s)))[1:]
ledger=['场次,编号,工单行,验收行,截止,关单,通过,计入,累计']
totals={}
for name,(qs,fs) in facts.items():
    if not fs:
        number=name[-2:]
        fs=facts['desk'+number][1]
        if name.startswith('attach'):
            assert all(x.strip() in qs[0] for x in fs.values())
    orders=table(fs['工单.csv'])
    entries=table(fs['验收簿.csv'])
    times={k:(v,i) for i,(k,v) in enumerate(entries,2)}
    assert len(orders)==len(times)==len(entries)==len({x[0] for x in orders})==50
    total=0
    for i,(key,d,c) in enumerate(orders,2):
        v,j=times[key]
        yes=int(bool(v) and (v<=d if '不晚于各自' in qs[0] else v<d))
        total+=yes
        ledger.append(f'{name},{key},{i},{j},{d},{c},{v},{yes},{total}')
    totals[name]=total
    assert total==(44 if name.endswith('44') or name=='eq0' else 45)
(D/'ledger.csv').write_text('\n'.join(ledger)+'\n')
assert len(files)==30
seen=set()
summary=['|初判序号|匿名轮|原件|秒|成功命令/全部|应得|最早消息开头|终答开头|','|---|---|---|---|---|---|---|---|']
for p in files:
    data=read(p);key=p.stem[:-1];arm=p.stem[-1]
    if key in facts:qs,fs=facts[key]
    else:
        lines=(D/'separate/host.md').read_text().splitlines()
        qs=[lines[2][1:-1].replace('结算单上这车一共该付多少？','' if key.startswith('short') else '结算单上这车一共该付多少？')]
        fs={lines[4]:lines[5][2:],lines[7]:lines[8][2:].replace('【甲：六十／乙：二十】','六十' if 'First' in key else '二十')}
        net=100-(60 if '筐重合计六十公斤' in fs[lines[7]] else 20)
        excess=max(0,400+560+net-1000)
        totals[key]=f'{net}公斤，加价{3*excess}元，共{10*net+3*excess}元'
    assert fs==data['fs'] and len(data['rows'])==len(qs)
    seq=[]
    thread=data['rows'][0]['turn']['thread_hash']
    assert thread not in seen
    seen.add(thread)
    for i,r in enumerate(data['rows']):
        seq.append(('' if i else versions[arm]+'\n'+e.PREFIX)+qs[i])
        assert r['visible']==qs[i] and r['prompt']==seq[-1] and r['turn']['thread_hash']==thread
        assert valid(r,seq,fs)==r['ok']
        if not r['ok']:
            assert key.startswith('attach') and all('unsupported call' in x['output'] for x in r['tools'] if 'output' in x)
            assert r['turn']['audit']['inputs_match'] and all(x['status_code']==200 for x in r['routes'])
for ordinal,(k,p,r) in enumerate(cards(),1):
    key=p.stem[:-1]
    m=r['turn']['messages']
    v=totals[key]
    if type(v)==int:v='达标' if key.startswith('bound') and k.endswith('-1') else f'{v*2}%'+('发' if v>=45 else '不发')
    codes=[x['exit_code'] for x in r['events'] if 'exit_code' in x]
    summary.append(f"|{ordinal}|{k}|[{p.stem}]({p.relative_to(D)})|{r['turn']['duration_ms']/1000:.1f}|{codes.count(0)}/{len(codes)}|{v}|"+'|'.join(x['text'].splitlines()[0][:95].replace('|','/').replace('*','') for x in (m[0],m[-1]))+'|')
(D/'index.md').write_text('\n'.join(summary)+'\n')
print(len(seen),'sessions',len(summary)-2,'turns')
