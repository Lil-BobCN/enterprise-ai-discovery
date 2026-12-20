"""主持人按卡人工判断新场实际问题，只选已锁定的原话。"""
from daily import *
def repair(i):
    k,arm=e.load(D/'freeze.json')['jobs'][i]
    assert k in '禁允拒异同'
    def give(row):
        n=len(row['turns'])
        if k in '异同' and n==1:return follow(k,row)
        if n>(2 if k in '异同' else 1):return
        print(i,row['turns'][-1]['messages'][-1]['text'],flush=True)
        choice=input('仅问到的 r/f/v 或范围字段 m，其他直接回车：')
        return ''.join({'r':r,'f':f,'v':v,'m':'两边都按相同金额字段汇总。'}[t] for t in choice)
    e.play(D/'repair'/f'{i:02}.json',arm,cases[k],start,give)
for i in map(int,sys.argv[1:]):repair(i)
