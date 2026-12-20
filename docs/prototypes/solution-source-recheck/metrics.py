"""Descriptive counts only. Judgments on what a reply supports stay in the report."""
from statistics import median
from audit import *
folder=D/'repeat'
order=load(folder/'seal.json')['order']
rows=[]
for code,(key,arm,i) in order.items():
    r=load(folder/'sessions'/(code+'.json'))
    t=r['turns'][0]
    opened=[args['id'] for name,args,out in t['reads'] if name=='read']
    texts=[args['id'] for name,args,out in t['reads'] if name=='read' and '｜' in out]
    assert all(not x['reads'] for x in r['turns'][1:])
    rows.append(dict(code=code,key=key,arm=arm,done=not r['interrupted'],opens=opened,received=texts,
                     four={'H3','H8','H9','A4'}<=set(texts),calls=len(t['reads']),seconds=t['duration_ms']/1000,
                     chars=sum(len(m['text']) for m in t['messages'])))
def subset(key,arm=None):
    return [r for r in rows if r['key'].startswith(key) and (arm is None or r['arm']==arm)]
for arm in names:
    print(names[arm])
    for key in ('B','H','S','F',''):
        rs=subset(key,arm)
        done=[r for r in rs if r['done']]
        print(key or '合计','完成',len(done),'首轮等待中位秒',median(r['seconds'] for r in done),'首轮字符中位',median(r['chars'] for r in done),'调用含中断',sum(r['calls'] for r in rs))
    for key,ids in [('B',['A6','P4','P7']),('S',['A9','W1511','W1825'])]:
        for doc in ids:
            print(doc,'尝试',[r['code'] for r in subset(key,arm) if doc in r['opens']],'正文',[r['code'] for r in subset(key,arm) if doc in r['received']])
for key in ('H00','H01','H10','H11','F'):
    rs=subset(key)
    print(key,'完成',sum(r['done'] for r in rs),'首轮重开四份',sum(r['four'] for r in rs),'完成且重开四份',sum(r['four'] and r['done'] for r in rs),'取回方法',sum('H7' in r['received'] for r in rs))
