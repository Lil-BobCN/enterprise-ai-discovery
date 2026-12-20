from engine import D,load
from statistics import median
from collections import defaultdict
from pathlib import Path
from daily import cases
def make():
    plans=load(D/'freeze.json')['jobs']
    book=defaultdict(list)
    lines=['# 逐轮核对索引','','链接指向完整输入、消息、请求和回执。首段只作定位，不代替实答。序号为文件号，耗时为每轮进程等待，包含工具时间。横线表示未调用资料库。','','|场次|条件|版本|轮|秒|查词或读号|首条消息开头|','|---|---|---|---|---|---|---|']
    for folder in ['daily','repair','cue','hold']:
        for p in sorted((D/folder).glob('[0-9]*.json'),key=lambda p:int(p.stem)):
            i=int(p.stem)
            if folder=='hold':k,a=load(D/'hold/plan.json')['order'][i]
            elif folder=='cue':k,a=[('禁',1),('禁',0),('允',0),('允',1),('拒',1),('拒',0)][i]
            else:k,a=plans[i]
            row=load(p)
            group=('日常' if k in '禁允拒' else '范围' if k in '异同' else k) if folder=='daily' else folder
            book[group,a].append(row)
            for j,t in enumerate(row['turns']):
                msg=t['messages'][0]['text'] if t['messages'] else '未收消息'
                actions='、'.join(('搜 ' if n=='search' else '读 ')+str(next(iter(args.values()))) for n,args,_ in t['reads']) or '—'
                lines.append(f"|[{folder}/{i}]({p.relative_to(D)})|{k}|{['现','试'][a]}|{j+1}|{t['duration_ms']/1000:.1f}|{actions.replace('|','｜')}|{msg[:50].replace(chr(10),' ').replace('|','｜')}|")
    lines+=['','## 各组耗时','','按会话分别算首轮和全程中位数。日常原场只比较首答，受错漏补话影响的全程不作版本优劣依据。','','|场景|版本|场|总轮|首轮中位秒|全程中位秒|请求数|','|---|---|---|---|---|---|---|']
    for (g,a),rows in sorted(book.items()):
        ts=[x['turns'] for x in rows]
        lines.append(f"|{g}|{['现','试'][a]}|{len(ts)}|{sum(map(len,ts))}|{median(t[0]['duration_ms'] for t in ts)/1000:.1f}|{median(sum(m['duration_ms'] for m in t) for t in ts)/1000:.1f}|{sum(len(m['reads']) for t in ts for m in t)}|")
    return '\n'.join(lines)+'\n'
if __name__=='__main__':(D/'ledger.md').write_text(make())
