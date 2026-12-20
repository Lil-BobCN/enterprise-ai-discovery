"""Print anonymised outer quotes before sending. No arm, model, order or outcome."""
from study import *
def transfers(m,s):
    for q,o in sorted(jobs(m,s).items()):
        if s=='A' and (o['arm']=='固定' or o['case'] in ('未发','拒查')):continue
        if s=='B' and o['case']!='接通':continue
        a=out(q)
        yield q,quote(a),a
if __name__=='__main__':
    for q,t,a in transfers(*sys.argv[1:3]):
        print(q,a.count('「'),a.count('」'),t or ('异常 '+a))
