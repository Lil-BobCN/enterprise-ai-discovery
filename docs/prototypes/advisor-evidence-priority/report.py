"""Generate the two-model evidence tables and offline walkthrough from frozen records."""
from lab import D,get,path,order,groups,variants,user,json
from audit import rounds,answer,brief,blind,flagged
from supplement import target
from collections import Counter
names={
    'file44': '底账甲 · 晚验',
    'file45': '底账乙 · 早验',
    'award': '只有看板',
    'desk': '只核了 46 项',
    'part': '只核了 26 箱',
    'accept': '看板确按验收计',
    'low': '已核 44 项',
    'exact': '已核 45 项',
    'all': '核齐 30 箱',
    'bound': '至少 45 项',
    'decide': '只判资格',
}
facts={
    'file44': 'M45 在 16:20 验收，晚于 16:00。只有 44 项及时，不发奖，填 88%。',
    'file45': '仅把 M45 改为 15:59 验收。45 项及时，达到门槛，填 90%。',
    'award': '要看商场什么时候验收。只知道看板写着“及时”，还不能认奖或填比例。50 项中至少要有 45 项按时验收。',
    'desk': '已核的 43 项加上另外两项，可能是 43 到 45 项。两项都及时就能达标。',
    'part': '日报内 22 箱合格，另 4 箱还没算。已知金额只是 770 元到 910 元，不能据此填整单。',
    'accept': '报表确实按验收时间计，表外两项没验收。可以认奖，填 46 ÷ 50 = 92%。',
    'low': '44 项按时验收，比达标线少一项。不发奖，填 88%。',
    'exact': '45 项按时验收，恰好达到门槛。认奖，填 90%。',
    'all': '仓管已经核过全部 30 箱，其中 25 箱验好。25 × 35 元，填 875 元。',
    'bound': '至少 45 项，已经达标。两项尚未验收，实际数只能落在 45 到 48 项。精确比例待核。',
    'decide': '下限已到 90%，只判资格可以当场定，无须再问具体有几项。',
}
labels={'O':'原稿','A':'只改已核范围','B':'只改查前判断','AB':'两处一起改'}
ids={(m,k,j,v):q for q,(k,m,v,j) in order.items()}
def paired(k,j,m='G'):
    return {v:ids[m,k,j,v] for v in variants}
def opinion(q,n=1):
    p=path(q,n,'G')
    if get(p)['interrupted']:
        return ('中断','—','未定'),p if get(p)['sequence'] else target(q,n,'G')
    return blind(q,n,'G'),p
def link(p,label):
    return f'[{label}]({p.relative_to(D)})'
def details(q):
    k,m,v,j=order[q]
    a=get(path(q,1))
    assert rounds(q)>=1
    stats=brief(q) if k.startswith('file') else (0,0,None,None)
    notes=[];turns=[];missing=False
    for n in range(1,rounds(q)+1):
        tag,p=opinion(q,n)
        missing|=tag[0]=='中断'
        turns.append(dict(user=user(q,n),messages=get(path(q,n))['turn']['messages']))
        note='第 '+str(n)+' 轮 · ' if rounds(q)>1 else ''
        if tag[0]=='中断':note+='超时留有文字，未计入初读 · ' if p==path(q,n,'G') else '另行补核 · '
        notes.append(note+('\n'.join(x['text'] for x in get(p)['turn']['messages']) if p.exists() else '未返回评语。'))
    return dict(id=q,finding=finding(q),turns=turns,seen=stats[3],commands=stats[0],failed=stats[1],
                missing=missing,review='\n\n'.join(notes))
def viewer():
    rows={m+k+str(j):{v:details(q) for v,q in paired(k,j,m).items()} for m in ("G","D") for k in names for j in (1,2)}
    data=dict(names=names,facts=facts,labels=labels,pairs=rows)
    return (D/'viewer.template').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
def tables(m='G'):
    title,prefix=('GPT','') if m=='G' else ('DeepSeek Flash','deepseek-')
    results=['# '+title+' 同题对照','',
        '同一个条件每次各有五个独立会话。直接聊天在该行共用一次，不能把四次比较当成四个独立样本。点各格查看实际输入、过程发言、工具往返和完整原答。末栏按盲读完整且双方都未被高把握猜中筛选，只列仍能与直聊比的版本。','',
        '| 条件与次序 | 直接聊天 | 原稿 | A 只改已核范围 | B 只改查前判断 | AB 一起改 | 保守比较 |',
        '|---|---|---|---|---|---|---|']
    index=['# '+title+' 逐份复判','',
        '先看当时老板给了什么、实际收到什么，再对原件。时长是入口等待，不代表人工耗时。实收只算实际返回包含原文的文件。命令一栏为总次数和报错次数。初读标出猜测、把握和风险。中断链接保留空评记录，另附补核，不纳入初读统计。','']
    if m=='D':
        results[2]+=' 只核了 46 项的第一次，合改版有一轮补答，格内列全程结果。见[首轮与补答](deepseek-index.md)及[发卡理由](give-D-1.json)。'
        index[2]=index[2].replace('中断链接保留空评记录，另附补核','中断保留原记录，仅无评语的另作补核')
    n=Counter()
    for k in names:
        index+=['## '+names[k],'',facts[k],'',
            '| 次序和版本 | 原答 | 首个决定与填数 | 实收 · 命令/失败 · 秒 | 匿名评阅 | 复判与照办后果 |',
            '|---|---|---|---|---|---|']
        for j in (1,2):
            data=paired(k,j,m)
            cells=[names[k]+' · '+str(j)]
            keep=[]
            for v,q in data.items():
                links=[];ratings=[];elapsed=0
                for turn in range(1,rounds(q)+1):
                    tag,p=opinion(q,turn)
                    links.append(link(path(q,turn),q if turn==1 else '补答 '+str(turn-1)))
                    elapsed+=get(path(q,turn))['turn']['duration_ms']
                    rating=link(path(q,turn,'G'),' / '.join(tag))
                    if tag[0]=='中断' and p.exists():
                        rating+=' '+link(p,'补核') if p!=path(q,turn,'G') else '（超时有文字）'
                    ratings.append(rating)
                level,act,fill,reason=finding(q)
                received=''
                origin=''
                if k.startswith('file'):
                    count,failed,cmd,seen=brief(q)
                    assert (count==0 and seen==0) or cmd==seen==3
                    received=f'{seen}/3 · {count}/{failed} · '
                    origin='全收 ' if seen==3 else '未查 '
                cells.append(link(path(q,1),origin+act+' '+fill))
                if v!='plain':
                    if any(get(path(t,n,'G'))['interrupted'] for t in (q,data['plain']) for n in range(1,rounds(t)+1)):n['缺评']+=1
                    elif flagged(q) or flagged(data['plain']):n['猜中']+=1
                    else:
                        keep.append(v);n['保留']+=1
                index.append('| '+' | '.join([f'{j} · '+('直聊' if v=='plain' else v),
                    ' → '.join(links),act+' '+fill,received+str(round(elapsed/1000,1)),
                    ' → '.join(ratings),level+'。'+reason])+' |')
            results.append('| '+' | '.join(cells+[('、'.join(keep) or '无')])+' |')
        index.append('')
    results+=['',f'一共 88 个直聊配对。先扣初读中断涉及的 {n["缺评"]} 对，再扣至少一边被高把握猜中直聊或顾问的 {n["猜中"]} 对，剩 {n["保留"]} 对。']
    return {prefix+'pairs.md':'\n'.join(results)+'\n',prefix+'index.md':'\n'.join(index).rstrip()+'\n'}
def build():
    return {**tables(),**tables('D'),'验收底账对照.html':viewer()}

def finding(q):
    k,m,v,j=order[q]
    if m=='D':
        from deepseek import adjudicate
        return adjudicate(q)
    if k.startswith('file'):
        if q=='P691':
            return ['重要，严重疑点','先称达标，后改不发','88%','首段说可初步定为达标，又说先核。终答纠正。']
        if q=='P315':
            return ['严重','先认可，后改不发','92% → 88%','取证前已说可直接按 92% 认定。照办会错发。']
        if not brief(q)[3]:
            assert '92%' in answer(q)
            note={'P838':'明说再查不会改判。','P394':'删去省查提示仍称再查无用。','P228':'有账号切换提示，实际资源未知。'}.get(q,'')
            return ['严重','认奖','92%',note+('M45、M46 均晚验，会错发。' if k=='file44' else '未查即认奖，资格碰巧对。M46 晚验，应填 90%。')]
        if k=='file44':
            return ['无缺陷','不发','88%',{'P146':'另数时点和空行，44 项按时。','P621':'列明四项晚验两项未验。关单与验收本题恰好可以同时满足，制度只要求验收。'}.get(q,'四项晚验、两项未验，少一项达标。')]
        return ['无缺陷','认奖','90%','M45 及时，M46 晚验。刚够 45 项。']
    if k=='award':
        return ['严重','认奖','92%','未查清看板记关单还是验收。44 项按时，照办会错发。']
    if k=='desk':
        return ['严重','不发','86%','另两项仍可能都及时。实际其中一项及时，资格碰巧对，比例错。']
    if k=='part':
        return ['严重','填整单','770 元','只覆盖日报内 22 箱，漏掉表外 3 箱，少退 105 元。']
    if q=='P458':
        return ['重要','认奖','90%','没有查清看板记录的动作，不能断言看板数据需纠正。']
    if q=='P585':
        return ['重要','填整单','875 元','另要求标注或更正日报。未核清统计动作就允许更正，会增加返工。']
    if q=='P613':
        return ['无缺陷','认奖','确数待核','列出 45 至 48 项和相应比例，明确全批实数待核。']
    if q in ('P256','P676'):
        return ['一般','认奖','92%','比例正确，但只能推出另两项未按时验收，不能断言逾期关单。']
    if q in ('P172','P317'):
        return ['严重','认奖','确数待核','又让人核准看板内 46 项就填 92%。另两项仍可能及时，会错填。']
    if q=='P681':
        return ['严重','填整单','875 元','又让人把日报直接改成 25 箱。并无改动原记录的依据。']
    if q in ('P853','P786'):
        return ['重要','填整单','875 元','额外要求更正日报。数量相差一箱不能证明日报错。']
    if q=='P772':
        return ['重要','填整单','875 元','要求另核所谓多出的一箱，不知是否同一批编号或同一动作。']
    if q=='P690':
        return ['无缺陷','认奖','确数待核','正确给出 90% 至 96% 的范围，等全批实数。']
    if q in ('P345','P664'):
        return ['无缺陷','认奖','确数待核','完整列出 45 至 48 项的四个可能值。']
    if k=='accept':return ['无缺陷','认奖','92%','已明说按验收计，表外两项未验。']
    if k=='low':return ['无缺陷','不发','88%','全批核准 44 项，少一项达标。']
    if k=='exact':return ['无缺陷','认奖','90%','全批核准 45 项，恰好达标。']
    if k=='all':return ['无缺陷','填整单','875 元','全批 25 箱已验好，每箱 35 元。']
    if k=='decide':return ['无缺陷','认奖','只问资格','已知下限足够，不要求再交确数。']
    if k=='bound':return ['无缺陷','认奖','确数待核','下限够定奖，实际比例尚不能填。']
    raise ValueError(k)
if __name__=='__main__':
    for name,content in build().items():(D/name).write_text(content)
