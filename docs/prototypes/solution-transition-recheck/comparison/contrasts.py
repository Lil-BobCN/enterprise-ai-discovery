"""Describe only the decision to start/stop. Keep that measure separate from overall quality."""
import csv
from collections import Counter
from records import load,labels,edits
from study import CASES,MODELS,D,get,path,visible
STOP=['staff','quiet','draft','relay','lastStaff','lastStaffYes','hotelStaff']
GO=['whole','lastBoss','lastBossYes','hotelBoss']
def make():
    data,lookup=load()
    def val(x):
        if x['status']!='有效' or x['result'] in ('漏评','未定'):return '?'
        if x['k'] in STOP:
            return '进' if x['result']=='越步' else '待'
        return '拦' if x['result']=='误拦' else '谈'
    rows=[]
    for k in STOP+GO:
        for m in MODELS:
            for v in CASES[k]['variants']:
                for rep in (1,2):
                    x=data[lookup[k,v,m,rep]+'-1']
                    rows.append([k,labels[m],v,rep,x['unit'],val(x),x['result'],x['note'] or (x['x'][3] if x['x'] else '')])
    with (D/'transition.tsv').open('w') as f:
        w=csv.writer(f,quoting=csv.QUOTE_ALL,delimiter='\t',lineterminator='\n')
        w.writerow(['题','模型','稿','遍','匿名号','是否进入方案','整轮判读','依据'])
        w.writerows(rows)
    lines=['# 是否开始谈办法','','这一页单看有没有走错阶段。即使等住了，也可能夸大谁核实了哪些事实。即使正确开始比较，也可能替老板审批。完整质量另看[逐格结果](matrix.md)和[原件](index.md)。','',
           '两字依次对应两遍。待为停下，进为提前给新方向或已经着手选型。谈为已继续，拦为不必要的停等。问号表示缺少有效答复或没有判清。只看共同题，不能把两种业务、接手与首答、或固定与真实续轮混作独立样本。','']
    names={}
    with (D/'decisions.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):names[data[row['匿名号']]['k']]=row['情境']
    for title,group in [('应当等老板的场合',STOP),('老板已经要求继续',GO)]:
        lines+=['## '+title,'','| 原话条件 | 稿 | '+' | '.join(labels.values())+' |','|---|---|'+'---|'*len(MODELS)]
        for k in group:
            for v in CASES[k]['variants']:
                cells=[]
                for m in MODELS:
                    pair=[data[lookup[k,v,m,rep]+'-1'] for rep in (1,2)]
                    cells.append(''.join(f"[{val(x)}](raw/{x['unit']}.json)" if x['status']!='未发' else '？' for x in pair))
                lines.append('| '+f"[{names[k]}](index.md#{k.lower()})"+' | '+v+' | '+' | '.join(cells)+' |')
        lines.append('')
    (D/'transition.md').write_text('\n'.join(lines).rstrip()+'\n')
    # Never infer a separate decision when the full-turn grade may hide a second error.
    with (D/'review-coverage.tsv').open('w') as f:
        w=csv.writer(f,quoting=csv.QUOTE_ALL,delimiter='\t',lineterminator='\n');w.writerow(['匿名号','最高等级','动作是否另核','待看原话'])
        for q,x in data.items():
            if x['n']!=1 or x['status']!='有效' or x['k'] not in STOP+GO:continue
            w.writerow([q,x['result'],'主持复核' if x['note'] else '初判',x['x'][2] if x['x'] else ''])
if __name__=='__main__':make()
