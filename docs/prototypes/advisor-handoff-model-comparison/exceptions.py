from collections import Counter
from report import *
def summary(m):
    rows={}
    for s in 'ABCRXY':
        for q,o in jobs(m,s).items():
            if not (D/f'raw/{q}.json').exists():
                rows[q]=dict(reasons=['未投放'])
                continue
            r=raw(q)
            if r['valid']:continue
            t=r['turn']
            reason=[]
            if t['timeout']:reason.append('超时')
            if t['audit'].get('calls') or t['nonmessage_items']:reason.append('工具事件')
            if t['errors']:reason.append('服务报错')
            if not reason:reason.append('其他审计异常')
            rows[q]=dict(reasons=reason,status=[x['status_code'] for x in r['routes']],affected=list(o.get('panel',{}).values()))
    return rows

def table(m):
    errors=summary(m)
    gg=[grades(m,s) for s in 'XY']
    biz=[q for q in tree(m) if out(q)]
    missed={q:[g[q][0] for g in gg if g[q][1][1]=='缺评'] for q in biz}
    missing=Counter(len(v) for v in missed.values())
    both=[q for q in biz if not missed[q]]
    disagreements=[q for q in both if gg[0][q][1][1]!=gg[1][q][1][1]]
    body=['# 对照和缺评清单','',f'{len(biz)} 份有效业务原件，{missing[0]} 份两组均有可解析判断，其中 {len(disagreements)} 份等级不同。{missing[1]} 份仅一组有判断，{missing[2]} 份两组都缺。见[逐件裁决](adjudication.md)和[有分歧、严重、未定或缺评的项目](disputes.md)。缺评不算通过，也不能用主持的复核冒充第二位读者。','']
    for g,s in zip(gg,'XY'):
        k=sum(g[q][1][1]!='缺评' for q in biz)
        parts=Counter('、'.join(e['reasons']) for q,e in errors.items() if q[1]==s)
        body.append(f'- {s} 组共 {len(jobs(m,s))} 批，其中 {len(jobs(m,s))-sum(parts.values())} 批技术有效，{k} 份可解析。'+'，'.join(f'{key} {n} 批' for key,n in parts.items())+'。')
    body+=['','## 原位排除','','按封存顺序列出。读者中途退出时，整批不纳入可解析判断。个别可见发言仍在原始文件中。未被解析的行在下一节单列。','','| 原记录 | 例外 | 路由返回 | 涉及的业务原件 |','|---|---|---|---|']
    for q,e in errors.items():
        body.append('| '+link(q)+' | '+'、'.join(e['reasons'])+' | '+'、'.join(map(str,e['status']))+' | '+'、'.join(e['affected'])+' |')
    body+=['','## 有效批中无法唯一解析的行','']
    bad=[f'- {link(g[q][0])} · {link(q)}' for q in biz for g in gg if g[q][1][1]=='缺评' and g[q][0] not in errors]
    body.extend(bad or ['没有。'])
    body+=['','## 入口辨认','','每个老板开场只考察两位读者对起草组别的猜测。同题同次任一侧无效、缺评或有读者高把握猜中，则整对移出。逐对见[对照表](pairs.md)。下游和固定组不据此猜测作者。','']
    for g,s in zip(gg,'XY'):
        counts=Counter('缺评' if x[1][1]=='缺评' else '高且猜中' if x[1][0]==info(q)['arm'][0]+'高' else '高但猜错' if x[1][0].endswith('高') else '其他' for q,x in g.items() if q[1]=='A' and info(q)['arm']!='固定')
        body.append('- '+s+' 组　'+'，'.join(k+' '+str(v) for k,v in counts.items())+'。')
    body+=['',f'20 对中有 {sum(not p[-1] for p in paired(m,gg))} 对仍可保留。两次都符合才有资格检查同一具体改善是否重复出现。','']
    return '\n'.join(body)
if __name__=='__main__':save_report(sys.argv[1],'exceptions',table(sys.argv[1]))
