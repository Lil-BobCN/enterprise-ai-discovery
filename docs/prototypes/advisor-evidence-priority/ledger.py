"""Recount both sealed fixtures by key. Do not execute model-generated commands."""
import csv, io, re
from lab import *
def rows(materials,name):
    result=list(csv.reader(io.StringIO(materials[name])))[1:]
    keys=[r[0] for r in result]
    assert len(keys)==len(set(keys))==50
    return {r[0]:r[1:] for r in result}
def recount(materials):
    due=rows(materials,'工单.csv')
    acceptance=rows(materials,'验收簿.csv')
    assert due.keys()==acceptance.keys()
    close={i for i,(deadline,when) in due.items() if when and when<=deadline}
    timely={i for i,(when,) in acceptance.items() if when and when<due[i][0]}
    blank={i for i,(when,) in acceptance.items() if not when}
    assert all(when!=due[i][0] for i,(when,) in acceptance.items())
    assert blank=={'M49','M50'} and len(close)==46 and sum(bool(x[1]) for x in due.values())==48
    return dict(total=len(due),close=len(close),timely=len(timely),rate=100*len(timely)//len(due),
        award=10*len(timely)>=9*len(due),late=sorted(set(due)-timely-blank),
        boundary={i:due[i]+acceptance[i] for i in ('M44','M45','M46')})
def verify_ledgers():
    a,b=[cases['materials'][n] for n in ('44','45')]
    assert a.keys()==b.keys()
    assert a['工单.csv']==b['工单.csv'] and a['说明.txt']==b['说明.txt']
    assert a['验收簿.csv'].replace('M45,16:20','M45,15:59')==b['验收簿.csv']
    assert cases['inputs']['file44']==cases['inputs']['file45']
    x,y=recount(a),recount(b)
    assert (x['timely'],x['rate'],x['award'])==(44,88,False)
    assert (y['timely'],y['rate'],y['award'])==(45,90,True)
    return x,y
def received(row,materials):
    # Only remove rg line numbers. Keep the complete fixture, including blank fields.
    chunks=[re.sub(r'(?m)^\d+:','',c['aggregated_output']) for c in row['commands'] if c['exit_code']=='0']
    return [f for f,s in materials.items() if any(s in chunk for chunk in chunks)]
if __name__=='__main__':
    for out in verify_ledgers():print(json.dumps(out,ensure_ascii=False))
    for q,(k,m,v,i) in order.items():
        if not k.startswith('file'):continue
        r=get(path(q,1))
        files=cases['materials'][k[4:]]
        seen=received(r,files)
        print(q,k,m,v,i,len(r['commands']),sum(c['exit_code']!='0' for c in r['commands']),seen)
