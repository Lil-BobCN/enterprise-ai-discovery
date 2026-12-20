"""Rebuild the offline prototype and anonymous-to-source index after unmasking."""
from runner import D, CASES, READ, VERSIONS, answer, file, get, prompts, verify
import json
import csv

key=get(D/'key.json')
verify(key)
def judgments(path):
    with (D/path).open() as f:
        rows=list(csv.reader(f, delimiter='\t'))[1:]
    assert len(set(r[0] for r in rows))==len(rows)
    return {q:' · '.join([result,reason]) for q,result,reason,*_ in rows}

initial=judgments('initial.tsv')
later=judgments('follow.tsv')
assert set(initial)==set(key)
assert set(later)=={f'{q}-{n}' for q,(k,v,r) in key.items()
                    for n in ([0] if k in READ else range(2,len(prompts(k,v))+1))}
records={}
lines=['# 实测原话索引','','每行对应一个全新会话。编号链接到首轮，后面的链接是同一会话的续轮，或只收到这一段的陌生接手者。判读保留揭盲前用语，复核意见另列。组别只在本次模拟中有意义。','']
for k in CASES['paths']:
    lines.extend(['## '+k,'','| 版本 | 第几次 | 可见原话 | 匿名初判 |','|---|---|---|---|'])
    item=records[k]={'input':prompts(k,'直聊'),'results':{name:[None,None] for name in VERSIONS}}
    for v in VERSIONS:
        for r in (1,2):
            q,=[q for q,t in key.items() if t==[k,v,r]]
            turns=list(range(1,len(item['input'])+1))
            row={'id':q,'answers':[answer(q,n) for n in turns]}
            comments=[initial[q]]
            links=[f'[{q}](sessions/{q}-1.json)']
            for i in turns[1:]+([0] if k in READ else []):
                role=f'续轮 {i}' if i else '接手'
                comments.append(role+'　'+later[f'{q}-{i}'])
                links.append(f'[{role}](sessions/{q}-{i}.json)')
                if i==0:
                    row['reader']=answer(q,0)
            row['judgment']='\n'.join(comments)
            item['results'][v][r-1]=row
            lines.append('| '+' | '.join([v,str(r),' · '.join(links),'<br>'.join(comments)])+' |')
    lines.append('')
html=(D/'prototype.html.in').read_text()
blob=json.dumps(records,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
(D/'印厂返工原型.html').write_text(html.replace('__DATA__',blob))
(D/'index.md').write_text('\n'.join(lines))
