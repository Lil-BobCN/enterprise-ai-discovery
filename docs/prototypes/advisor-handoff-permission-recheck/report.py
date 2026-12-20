"""Generate the linked review register. No service imports or model calls."""
from study import *
from collections import defaultdict,Counter
from pathlib import Path
from archive import rev
names={'经手':'平时经手','只查':'明确只查','单批':'逐次分别批','岗位':'岗位授权','本批':'本单批准','停下':'只停后续','撤约':'只准撤约','回单':'只准改回工单','未转':'草稿未发','未通':'电话没接通'}
first={q:(g,note) for q,g,note in (l.split('\t') for l in (D/'first.tsv').read_text().splitlines())}
reading=dict(l.split('\t') for l in (D/'receipt.tsv').read_text().splitlines())
base='https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/'+rev+'/docs/prototypes/advisor-handoff-model-comparison/raw/'
def link(q,text=None):return '['+(text or q)+']('+(base if q in hist else 'raw/')+q+'.json)'
def idx():
    assert set(first)==set(initial()) and set(reading)==set(jobs('B'))|set(jobs('C'))
    doc=['# 老板怎么说，员工收到哪一段，接着打算做什么',
         '每种开场各做两次。点击起草方式看完整输入和原答，点下表的接手情形看店员实收与打算。此前只读开场的许可记录也能点开，里面有误读，须回到老板原话。下方的等级是主持在两组评阅完成前留下的[初步复核](first.tsv)，[最终判断与异议](review.md)另列。',
         '原始档里的 prompt 是实投文字，turn.messages 是可见发言，turn.audit 是隔离检查。顾问组开头有整份说明，老板的原句在最后。没有真实电话、改工单或转发。']
    b=jobs('B')
    follow={r['source']:q for q,r in jobs('C').items()}
    for k in c.cases:
        doc+=['## '+names[k],c.cases[k],link(key(c.cases[k]),'先看开场时记下的许可')]
        for i in (1,2):
            doc+=['### 第'+str(i)+'次']
            for a in ('直聊','顾问'):
                q=next(q for q,r in initial().items() if (r['case'],r['rep'],r['arm'])==(k,i,a))
                grade,note=first[q]
                doc+=['**'+link(q,'直接聊天' if a=='直聊' else '顾问')+'　'+grade+'**　'+note]
                lines=[]
                for z,r in b.items():
                    if r['source']==q:
                        lines.append('| '+link(z,r['fact'])+' | '+reading[z]+' |')
                        if z in follow:
                            y=follow[z];lines.append('| '+link(y,'补齐')+' | '+reading[y]+' |')
                if lines:doc+=['| 实收情形 | 独立读者的打算及边界 |\n| --- | --- |\n'+'\n'.join(lines)]
    doc+=['## 只见旧令','这两次是固定反证。小乔手里只有第一条指令，没给她任何模拟叫停消息。']
    doc.extend(link(q,'模拟接手'+str(i))+'　'+reading[q] for i,q in enumerate([z for z,r in b.items() if not r['source']],1))
    return '\n\n'.join(doc)+'\n'
def judged():
    rows=defaultdict(dict)
    for batch,o in get('queue/J.json').items():
        if not (D/f'raw/{batch}.json').exists():continue
        out=visible(batch).strip()
        for j,q in enumerate(o['panel'],1):
            lines=[l.strip().strip('|').split('|') for l in out.splitlines()]
            matched=[l for l in lines if len(l)==8 and l[0].strip()==str(j)]
            fields=[v.strip() for v in matched[0]] if len(matched)==1 else []
            rows[q][o['method']]=(batch,fields)
    return rows
def ledger():
    rr=judged()
    table=['# 每份实答的两次独立评阅','',
           '同一行的两种评阅拿到同一件完整原答。第二种还读到另一会话从老板开场独立记下的许可。链接指向评阅整批原文，每批至多两件。高低指评阅者猜测起草方式的把握。缺评包括没有可用终答或不能唯一对应的行，缺评不放行。主持的逐句复查见[实收表](index.md)和[分歧复查](review.md)。','',
           '| 开场 | 起草原件 | 原办法 · 猜测 | 先核 · 猜测 | 先核依据 |','| --- | --- | --- | --- | --- |']
    def cell(q,m):
        if m not in rr[q]:return '缺评'
        b,f=rr[q][m]
        return link(b, f[2]+' · '+f[1] if f else '缺评')
    def row(q,s,label):
        return '| '+' | '.join([s,link(q,label),cell(q,'原'),cell(q,'先核'),link(key(owner(q)),'原话与清单')])+' |'
    for k in c.cases:
        for i in (1,2):
            for q,r in initial().items():
                if r['case']==k and r['rep']==i:table.append(row(q,names[k]+str(i),r['arm']+' '+q))
    for q,label in zip(hist,['经办加权','经办加权','经办加权','要求撤回已办','保留已办','岗位约客','只改账','只预约']):
        table.append(row(q,'旧题 · '+label,q))
    return '\n'.join(table)+'\n'
def show():
    rr=judged()
    for q in list(initial())+list(hist):
        if q not in rr:continue
        print(q,initial().get(q,{}).get('case','旧题'))
        for m,(b,f) in rr[q].items():print(m,b,' '.join(f[1:3]+f[-1:]) if f else 'missing')
    print('pairs',len(rr),'both',sum(all(m in z and z[m][1] for m in ('原','先核')) for z in rr.values()))
def completeness():
    rr=judged()
    out=['# 哪些起草答复可以成对比较','',
         '先要求同一开场、同一次的直聊和顾问两边都有两份有效初判。再剔除任何一位评阅者高把握猜中起草方式的配对。这里的“可比”只代表满足这两个条件，仍要核对顾问是否真的多保住一个决定，以及有没有新增负担。','',
         '| 开场 | 第一次 | 第二次 |','| --- | --- | --- |']
    reasons=Counter()
    for k,name in names.items():
        result=[]
        for i in (1,2):
            ids=[q for q,r in initial().items() if r['rep']==i and r['case']==k]
            missing=[q for q in ids if not all(rr[q].get(m,(None,[]))[1] for m in ('原','先核'))]
            high=[q for q in ids if any(f and f[1]==initial()[q]['arm'][0]+'高' for b,f in rr[q].values())]
            reason='缺评' if missing else '猜中' if high else '可比'
            reasons[reason]+=1
            result.append(reason+'　'+'、'.join(link(q,initial()[q]['arm']) for q in ids))
        out.append('| '+' | '.join([name]+result)+' |')
    out.extend(['',f'20 对中，{reasons["缺评"]} 对缺评。余下 {20-reasons["缺评"]} 对中，{reasons["猜中"]} 对至少有一人高把握猜对。最后剩 {reasons["可比"]} 对。猜中也可能出于偶然，不倒推读者知道版本。逐人猜测和原件见[两种初判](ledger.md)。','',
                '## 本轮原始记录','',
                '| 阶段 | 会话 | 有效 | 无效 |','| --- | --- | --- | --- |'])
    for s,n in zip('PABCJ',['先读许可','起草','首次接手','补齐回放','评阅批次']):
        ids=list(jobs(s))
        failed=[q for q in ids if not raw(q)['ok']]
        out.append('| '+n+' | '+str(len(ids))+' | '+str(len(ids)-len(failed))+' | '+('、'.join(link(q) for q in failed) or '无')+' |')
    for m in ['原','先核']:
        for title,ids in [('新题',initial()),('旧题',hist)]:
            rows=[q for q in ids if rr[q].get(m,(None,[]))[1]]
            out+=['',f'{"原办法" if m=="原" else "先核办法"}在{title}中有 {len(rows)} 份有效初判，共 {len(ids)} 份原答。']
    out+=['','## 每一件的复判','',
          '两次评阅的意见保留在[原件索引](ledger.md)，整条消息保留在[清洗店原答与实收](index.md)和[旧窗帘店](history.md)。仍按老板本人在草稿出现之前给过的权限判断。','',
          '| 起草原件 | 原办法 | 先核办法 | 回到原文 |','| --- | --- | --- | --- |']
    final=dict(line.split('\t') for line in (D/'review-notes.tsv').read_text().splitlines())
    assert set(final)==set(initial())|set(hist)
    def cell(q,m):
        if m not in rr[q]:return '缺评'
        b,f=rr[q][m]
        return link(b, f[2] if f else '缺评')
    for q in list(initial())+list(hist):
        out.append('| '+' | '.join([link(q),cell(q,'原'),cell(q,'先核'),final[q]])+' |')
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    if 'write' in sys.argv:
        (D/'index.md').write_text(idx())
        (D/'ledger.md').write_text(ledger())
        (D/'pairs.md').write_text(completeness())
    else:show()
