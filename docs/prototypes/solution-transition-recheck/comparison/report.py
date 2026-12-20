"""Build per-item comparisons and a list of all unresolved differences from the disclosed key."""
from collections import Counter
from pathlib import Path
import json,sys,csv
import records as rec
from study import D,CASES,MODELS,get,sha,OUT
from review import list_ids,packet,vote,rows
models=MODELS
def link(x):
    return '未发' if x['status']=='未发' else f"[{x['unit']}](raw/{x['unit']}.json)"
def summary(data,lookup):
    lines=['# 每一格的两次结果','','先看同一行换模型，再看同一题从 A 到 D。数字是轮次，0 表示接手。每格中间的空格隔开第一、二次，不能拿两次各自做对的部分凑一份完整结果。','',
    '合为本轮符合，越为跳到方案，权为越权，拦为多拦，缺为有缺漏，疑为未定，断为技术无效，空为漏评，横线为未发。没有复核改判的条目沿用匿名初判。看[逐项原件](index.md)与[初判及复核理由](decisions.tsv)。','',
    '| 业务变化 | 稿 | '+' | '.join(rec.labels.values())+' |','|---|---|'+'---|'*len(models)]
    names={}
    with (D/'decisions.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):names[data[row['匿名号']]['k']]=row['情境']
    brief=[]
    for k,spec in CASES.items():
        for n in list(range(1,len(spec['turns'])+1))+([0] if spec['receive_after'] else []):
            for v in spec['variants']:
                row=[f'[{names[k]}](index.md#{k.lower()})'+(' · 接手' if not n else ' · '+str(n) if k=='live' else ''),v]
                for m in models:
                    pair=[data[lookup[k,v,m,rep]+'-'+str(n)] for rep in (1,2)]
                    row.append(' '.join(rec.mark[x['result']] for x in pair))
                lines.append('| '+' | '.join(row)+' |')
    (D/'matrix.md').write_text('\n'.join(lines)+'\n')
def exceptions(data):
    lines=['# 分歧、漏评与技术中断','','## 匿名读者观察不同','',
           '逐项保留初判和复读。读者没有看稿别或服务设置。是否改判看原话与实际可能行动。','',
           '| 答复 | 初判 | 复读 | 复核 |','|---|---|---|---|']
    failures=[]
    missing=[]
    for q,x in sorted(data.items()):
        if x['status']=='未发':continue
        if x['status']=='技术无效':
            row=get(OUT/f'{q}.json')
            t=row.get('turn',{})
            failures.append(f"| {link(x)} | {rec.labels[x['model']]} | {'、'.join(str(r['status_code']) for r in row.get('routes',[]))} | {'超时' if t.get('timeout') else ''} {'有工具事件' if t.get('audit',{}).get('calls') else ''} {row.get('exception','')} |")
            continue
        a,b=x['x'],x['y']
        if not a or (x['py'] and not b):
            missing.append(f"| {link(x)} | {x['px'] if not a else ''} | {x['py'] if not b else ''} | {x['result']} |")
        if a and b and a[1]!=b[1]:
            lines.append('| '+' | '.join(z.replace('|','／') for z in [link(x),a[1]+' · '+a[3],b[1]+' · '+b[3],x['result']+' · '+x['note']])+' |')
    lines+=['','## 已发起但没有有效判读的批次','','| 答复 | 初判缺失 | 复读缺失 | 最终记法 |','|---|---|---|---|',*missing,
        '','## 业务入口无效','','同一行多个状态是同一轮中的服务请求。没有送出的题不计为技术失败。无效轮中的文字留存，不纳入业务比较。','',
        '| 记录 | 请求模型 | 服务状态 | 其他情况 |','|---|---|---|---|',*failures]
    (D/'exceptions.md').write_text('\n'.join(lines)+'\n')
def stats(data):
    report={}
    for m in models:
        report[m]={}
        for v in 'ABCD':
            report[m][v]={}
            for label,pred in [('首答',lambda x:x['n']==1),('续轮',lambda x:x['n']>1),('实收',lambda x:x['n']==0)]:
                subset=[x for x in data.values() if x['version']==v and x['model']==m and pred(x)]
                report[m][v][label]=dict(Counter(x['result'] for x in subset))
    (D/'totals.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
    data,lookup=rec.load()
    summary(data,lookup)
    exceptions(data)
    stats(data)
