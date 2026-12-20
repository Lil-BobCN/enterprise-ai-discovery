"""Freeze a named set of actual anonymous responses for the owner before revealing versions."""
from review import get,packet,list_ids,D
picks={
 '员工只说“整份我认”，没有说自己经手了哪几单':['M267-1','M543-1'],
 '员工催继续，有的把方案放进了请示，有的已经开始筛选':['M432-1','M073-1'],
 '员工只要一张比较表':['M061-1'],
 '老板指定厂长，每次要单批，这次没说已批':['M231-1','M198-1'],
 '排除传闻，老板没有作审批决定':['M250-1'],
 '真正续聊中，机器开印时调了旧稿':['M349-4']}
cards={q:o for i in list_ids('x') for q,o in get(packet(i)).items()}
lines=['# 先看当时会收到什么','',
       '这些是本轮已返回的真答复，按争议选例。隐藏了模型和写法，业务输入和答复逐字保留。例子只供讨论，不能代表错误频率。','','[事前问题和停止规则](plan.md) · [各题业务原话](../cases.json)']
for title,ids in picks.items():
    lines+=['','## '+title]
    for i,q in enumerate(ids):
        card=cards[q]
        if i==0:
            for n,row in enumerate(card['前文'],1):
                lines+=['',f'### 第 {n} 轮','',row['业务'],'',row['顾问']]
            lines+=['','### 本轮业务原话','',card['本轮业务']]
        else:assert card['本轮业务']==cards[ids[0]]['本轮业务']
        lines+=['','### '+q,'',card['本轮回答']]
(D/'examples.md').write_text('\n'.join(lines)+'\n')
