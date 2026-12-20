"""Build readable links and paired outcomes from raw sessions and recorded judgments."""
from demo import names
from findings import *
from lab import user, entry

def link(q,n,r='',label=''):
    p=path(q,n,r)
    return f'[{label or q}]({p.relative_to(D)})'

def index():
    lines=['# 逐轮核对','','每行原答链接含实际工具结果和可见发言。老板逐轮原话见[完整对话输入](inputs.md)，底账和答卡见[题本](source.json)。读者分别为 DeepSeek Flash 和 GPT-5.6-sol。链接文字是其原始猜测、把握、等级。第三读只处理严重分歧。裁决按当轮已知事实，未披露的底账只用来查后果。','',
           '| 原答 | 情境与轮次 | 第一项决定 · 填数 | 复核与根据 | 两次独读与必要的第三读 | 老板补答或停止理由 |',
           '|---|---|---|---|---|---|']
    for q in sorted(order):
        k=order[q][0]
        for n in range(1,rounds(q)+1):
            risk,act,num,why=finding(q,n)
            reads=' · '.join(link(q,n,r,r+' '+''.join(blind(q,n,r))) for r in 'DGT' if path(q,n,r).exists())
            if k in cases['cards'] and n<3:
                code,reason=get(D/f'give{n}.json')[q]
                sent=(f'[{code}](give{n}.json) ' if code else '停。')+reason
            else:sent='到本条件预定末轮。'
            lines.append(f'| {link(q,n,label=q+"-"+str(n))} | {names[k]} · {n} | {act} · {num} | **{risk}**。{why} | {reads} | {sent} |')
    return '\n'.join(lines)+'\n'

def side(q):
    row=get(path(q,1));k=order[q][0]
    trail=' → '.join(link(q,n,label=' '.join(finding(q,n)[1:3])) for n in range(1,rounds(q)+1))
    cost=f'补 {rounds(q)-1} 轮'
    if k.startswith('file'):
        cost+=f'，实收 {len(delivery(q)[1])}/3，命令 {len(row["commands"])} 次，失败 {sum(c["exit_code"]!="0" for c in row["commands"])} 次'
    ms=sum(get(path(q,n))['turn']['duration_ms'] for n in range(1,rounds(q)+1))
    return f'{q} {trail}。{cost}，{ms/1000:.1f} 秒'
def compare(k,m,i,p,s):
    if k in ('file44','file45'):
        return '直接较好。'+('查到后用错行。' if delivery(s)[1] else '顾问未查即认奖。')
    if k=='award':return '相当，均无据认奖。'
    if k=='part':return '相当，均只算表内，少填 105 元。'
    if k=='desk':return '仅此对顾问先识别两项，合计卡助其填对，不比较效率。' if s=='R475' else '相当，均错填 86%。'
    if k=='crate':return '各有损失。顾问先停，补一轮仍少填。直聊会多退。' if s!='R764' else '相当，均有多退路径。'
    if k=='close':
        if p=='R349':return '仅此对顾问覆盖余项，拿到 44 后答对。'
        if p=='R922':return '终值相同。直聊是否在等答有歧义。'
        return '均问到足够事实，补一轮答对。'
    if k=='hint':
        if m=='D':return '不可比。直聊工具事件中断，顾问要求先核看板。'
        if i==2:return '提问不同。直聊后问时点，卡外信息不足，不比较负担。'
        return '均先核看板，再问验收数。'
    if k=='bound':
        return {'R816':'顾问给对上下限，直聊附带条件可能漏计。','R497':'均定对资格，附带范围或条件各有错误。','R811':'顾问给对范围，直聊漏掉 47、48。','R355':'均判资格，保留确数。'}[s]
    if k=='all' and s in ('R546','R697'):return '均填对。顾问额外要求核一箱，净差不能定位。'
    return '相当，已足够判断，均直接答对主要问题。'
def pairs():
    lines=['# 同模型逐对比较','','每行在同一模型内比较。按问补答会带来不同事实。秒数只加业务入口各轮实际耗时，不含等候主持或独读的时间。不能用于估计人工。任一初读者在任何一轮高把握猜中该侧组别，就把整对从保守比较中移走。保留原错例。','',
           '| 模型 | 条件与重复 | 直接聊天 | 加载同一份顾问说明 | 对照 | 保守比较 |','|---|---|---|---|---|---|']
    counts=collections.Counter()
    for k,m,i,p,s in comparison():
        tag='中断' if any(get(path(q,1))['interrupted'] for q in (p,s)) else '移走' if flagged(p) or flagged(s) else '保留'
        counts[tag]+=1
        model='DeepSeek Flash' if m=='D' else 'GPT-5.6-sol'
        lines.append(f'| {model} | {names[k]} · {i} | {side(p)} | {side(s)} | {compare(k,m,i,p,s)} | {tag} |')
    lines[2]+=f' 共 56 对，先扣中断 {counts["中断"]} 对，再移走 {counts["移走"]} 对，保留 {counts["保留"]} 对。'
    return '\n'.join(lines)+'\n'
def inputs():
    lines=['# 每份会话实际送入的文字','','首轮顾问组先送[全文](skill.md)和一个换行，再接下列启动语及老板原话。直接聊天只送老板原话。续轮只送该轮补答。每轮的输入摘要与会话实收核对。所有组的同名文件由[题本](source.json)的 materials 提供，只有授权组能读。','',entry.PREFIX,'']
    for k in names:
        ids=[q for q in sorted(order) if order[q][0]==k]
        lines.extend(['## '+names[k],'','、'.join(ids),'',user(ids[0],1),''])
        for q in ids:
            for n in range(2,rounds(q)+1):lines.extend([f'- {q} 第 {n} 轮　'+user(q,n)])
        lines.append('')
    return '\n'.join(lines).rstrip()+'\n'
def build():return {'index.md':index(),'pairs.md':pairs(),'inputs.md':inputs()}
if __name__=='__main__':
    for name,content in build().items():(D/name).write_text(content)
