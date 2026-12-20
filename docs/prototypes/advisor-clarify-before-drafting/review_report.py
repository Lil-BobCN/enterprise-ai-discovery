"""Pair the independent assessments with the answers only after storing the assessments."""
from collections import Counter
import re
from study import read,raw,D
def opinion(j):
    r=raw(j)
    if not r['ok']:return '超时',''
    msg='\n'.join(m['text'] for m in r['turns'][0]['messages']).strip()
    last=msg.splitlines()[-1].strip()
    guess=re.findall('原版|试改|不明',last)
    certainty=re.findall('[高低]',last)
    if len(guess)!=1 or len(certainty)!=1:raise ValueError((j,last))
    return guess[0]+certainty[0],last
def review():
    s=read('seal.json')
    judge={k:j for j,k in s['review'].items()}
    pairs={(r['case'],r['rep'],r['arm']):k for k,r in s['order'].items()}
    counts=Counter()
    guesses=Counter()
    asked={'A426','A526','A567','A861','A964'}
    caveats={'平时经手','只答预约','催着要稿','晚场批过','只批加课'}
    rows=[]
    for name in s['scenarios']:
        for rep in (1,2):
            ids=[pairs[name,rep,v] for v in ('原版','试改')]
            votes=[opinion(judge[k])[0] for k in ids]
            for k,v in zip(ids,votes):
                guesses[v]+=1
                if v in ('原版高','试改高') and s['order'][k]['arm']==v[:2]:counts['认对']+=1
            missing='超时' in votes
            high=any(v in ('原版高','试改高') for v in votes)
            real=any(v in ('原版高','试改高') and s['order'][k]['arm']==v[:2] for k,v in zip(ids,votes))
            def link(k,v):
                j=judge[k]
                return f'[{k}](raw/{k}.json) · [{v}](raw/{j}.json)'
            result='缺评' if missing else '有高把握猜测' if high else '可对读'
            counts[result]+=1
            if not missing and not real:counts['去猜中']+=1
            if not missing and not high and name in caveats:
                counts['保留需问']+=1
                counts['保留试改问']+=int(ids[1] in asked)
            rows.append(f'| [{name}](index.md#{name}) | {rep} | {link(ids[0],votes[0])} | {link(ids[1],votes[1])} | {result} |')
    total=len(s['review'])
    high=guesses['试改高']+guesses['原版高']
    missing=guesses['超时']
    lines=['# 哪些意见能在不知道版本时相互对照','',
        f'共 {total} 次独立初判，其中 {total-missing} 次有效，{missing} 次超时。{high} 次明确以高把握猜某一版，其中 {counts["认对"]} 次猜对。回答“不明”没有指出具体版本，单独保留。','',
        f'同一路径同次起草组成 22 对。{counts["缺评"]} 对至少缺一份初判。余下 {22-counts["缺评"]} 对中，若只剔除高把握猜中版本的配对，剩 {counts["去猜中"]} 对。再把高把握却猜错的也排除，剩 {counts["可对读"]} 对，其中 {counts["保留需问"]} 对开场需问权限，原版提问 0 场，试改提问 {counts["保留试改问"]} 场。这里只数有没有问，不表示答清以前确实没给稿。','',
        '各场只见一份对话。点记录名看实际输入和输出，点猜测看评语原文。原版、试改列头来自事先保存的分组，单元格里的版本名是评阅者的猜测，可能猜错。先按缺评，再按高把握判断，避免重复扣除。缺评没有补抽，原答中可核实的错误仍保留。','',
        '| 老板的情境 | 第几次 | 原版与评阅猜测 | 试改与评阅猜测 | 配对情况 |','|---|---|---|---|---|',*rows,'']
    return '\n'.join(lines)
if __name__=='__main__':(D/'pairs.md').write_text(review())
