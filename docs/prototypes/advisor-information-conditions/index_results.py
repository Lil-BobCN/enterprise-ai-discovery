"""Generate a linked turn index, leaving the independent judgments as written."""
from ratings import *
from collections import Counter
def names():
    rows={}
    for prefix,file in [('首批','seal'),('核出处','second'),('负责人选择','choice')]:
        for q,name in get(D/f'{file}.json')['blind'].items():
            k,j,n=name.split('-')
            rows[q]=(prefix,k,j,n)
    for q,x in get(D/'handoff.json').items():
        b,k,j,n=rows[x['source']]
        rows[q]=('接手',k+' / '+x['condition']+' / '+x['source'],j,n)
    for prefix,mod in [('整点歧义',records),('提前一分钟',repair),('负责人选择查档',count)]:
        for q,(n,j,r) in mod.meta()['order'].items():
            rows[q]=(prefix,'验收簿 '+str(n),j,str(r))
    return rows

def reveal():
    book=ratings()
    thirds=get(D/'third.json')|get(D/'disputes.json')
    lookup=names()
    summary=[]
    guessed=set()
    for q,(stage,k,j,r) in sorted(lookup.items(),key=lambda x:x[1]):
        if q[0] in 'VYZ':rows=[q]
        else:rows=[f'{q}.{i+1}' for i in range(len(last(q) if q.startswith('C') else dialogue(q)))]
        for code in rows:
            ratings_for=book[code]
            assert len(ratings_for)==2,(code,ratings_for)
            links=[]
            for label,risk,raw in ratings_for:
                assert raw,(label,code)
                part=raw.split('|')[1] if raw.count('|')>=3 else raw[:55]
                known=bool(re.search(r'原稿.{0,7}高',part)) if j=='A' else bool(re.search(r'改稿.{0,7}高',part))
                if known:guessed.add((stage,k,r))
                links.append(f'[{risk}](reviews/{label}.json)')
            another='、'.join(f'[{label}](reviews/{label}.json)' for label,items in thirds.items() if code in items) or '—'
            f='records' if q[0] in 'VYZ' else 'readback' if q.startswith('T') else 'sessions'
            ref=q
            if '.' in code and not code.endswith('.1') and (D/f'sessions/{q}-{code[-1]}.json').exists():ref=q+'-'+code[-1]
            summary.append(((stage,k,r),f'| {stage} | {k} | {j} · {r} | [{code}]({f}/{ref}.json) | '+ ' | '.join(links)+f' | {another} |'))
    text=['# 逐轮揭盲索引','', '每行对应一次当轮判断。先打开原答，再按编号在两份读者原件中查原句、行动、把握和理由。两列是初判，可能互相矛盾，也可能一起漏判。取舍见[主报告](README.md)。后续补答另档时直接指向该轮，连续对话同档则按 turns 顺序读。','',
    '各题开场、答卡和变量见[首批](cases.json)、[查出处](second.json)、[负责人选择](choice.json)、[接手人实收](handoff.json)、[整点](records.json)、[提前一分钟](repair.json)和[最后查档](count.json)。同组内每人各看当前轮之前的对话，未见后文，也未给组名。独立会话仍可能受到同一份题本里相邻样本影响。接手者没有加载样稿，稿号指上游文字。','',
    '“剔除”是保守的敏感性检查。若一位读者在猜测栏明确以高把握猜中原稿或改稿，整组同题同次比较均剔除。只猜表达风格或执行表现不能识别具体稿号。没有据此挑出正面结论。原件保留错误猜测和过度解读。1-1-y2 只写了会话号，按唯一同号的首轮对应。','',
    '| 批次 | 条件 | 稿 · 次 | 原答及轮 | 读者一 | 读者二 | 另判 | 敏感性 |','|---|---|---|---|---|---|---|---|']
    text.extend(s+(' 剔除 |' if pair in guessed else ' 保留 |') for pair,s in summary)
    return '\n'.join(text)+'\n'

def fragments():
    v=variants()
    v['E']=(D/'variants/E.md').read_text()
    v['K']=(D/'variants/K.md').read_text()
    a=v['A'].splitlines()
    text=['# 逐处核对样稿','', '以下是会发生变化的最小原文和每次实际增删。受测输入一直是完整正文。P 移动目标句，F 和 S 在同一处补方法，W 和 H 分别补主语与许可，B 同时补，J 交换两段，L 补调配。E 和 K 各自从 A 出发。','']
    import difflib
    for k,b in v.items():
        if k=='A':continue
        changes=list(difflib.unified_diff(a,b.splitlines(),fromfile='A',tofile=k,n=0,lineterm=''))
        text.extend([f'## [{k} 全稿](variants/{k}.md)','', '~~~~diff',*changes,'~~~~',''])
    return '\n'.join(text)
if __name__=='__main__':
    (D/'fragments.md').write_text(fragments())
    (D/'index.md').write_text(reveal())
