"""离线汇总逐字回放。python3 -B build.py"""
import csv,json
from pathlib import Path
import study as s
D=s.D
data={}
title={'press':'印厂连续五轮','quote':'只贴厂长问卷','owner':'老板也认可','late':'签收超时','early':'按时签收','check':'只让核实','allow':'符合可约','inn':'只贴师傅原话','innYes':'民宿老板也认可'}
label={'plain':'直接聊天','current':'信息条件版 1.0','short':'精简稿','omit':'精简稿删一段','replace':'精简稿换一段'}
def collect(folder,n,cases):
    notes={r[0]:r[1:] for r in list(csv.reader((folder/'blind.tsv').open(),delimiter='\t'))[1:]}
    for q,(c,g,j) in s.load(folder/'key.json').items():
        f=folder/f'raw/{q}.json'
        row=s.load(f)
        seq=[s.answer(step) if step['ok'] else None for step in row['steps']]
        key=n+' · '+title[c]
        item=data.setdefault(key,dict(inputs=cases[c],groups={}))
        item['groups'].setdefault(label[g],{})[str(j)]=dict(code=q,answers=seq,notes=notes[q],file=str(f.relative_to(D)))
    assert len(notes)==len(s.load(folder/'key.json'))
collect(D,'首轮',s.CASES)
from follow import compare
collect(D/'follow','复查',compare.cases)
order=['首轮 · '+title[k] for k in ('press','quote','owner','late','early','check','allow')]+['复查 · '+title[k] for k in ('quote','owner','inn','innYes')]
data={k:data[k] for k in order}
lines=['# 逐场复核','', '每个链接含全部可见回复、输入指纹、模型、工具事件和转发状态。逐轮业务来话见[首轮题本](cases.py)和[复查题本](follow/compare.py)。只按有效可见回复计算字符，含标点、空格与格式符号。两轮各自编号，互不混用。','']
for key,case in data.items():
    lines+=['## '+key,'','| 组别与原件 | 各轮字符数 | 独立初判 | 代价或疑点 | 猜组 |','|---|---|---|---|---|']
    for g in label.values():
        if g not in case['groups']:continue
        for j in ('1','2'):
            r=case['groups'][g][j]
            count='、'.join('无效' if a is None else str(len(a)) for a in r['answers'])
            lines.append('| '+' | '.join([f"[{g} · 第{j}遍 · {r['code']}]({r['file']})",count,*r['notes']])+' |')
    lines+=['']
(D/'index.md').write_text('\n'.join(lines).rstrip()+'\n')
page=(D/'page.in').read_text().replace('@@DATA@@',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
(D/'逐轮对照.html').write_text(page)
