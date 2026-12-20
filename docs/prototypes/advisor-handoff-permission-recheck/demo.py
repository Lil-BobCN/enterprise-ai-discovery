"""Build the self-contained reading copy from unmodified records."""
from study import *
notes={q:note for q,grade,note in (line.split('\t') for line in (D/'first.tsv').read_text().splitlines())}
reading=dict(l.split('\t') for l in (D/'receipt.tsv').read_text().splitlines())
def readout(q):
    return visible(q) or '本次记录无效，不能认定读者会怎么做。'
def dataset():
    data=[]
    b,cards=get('queue/B.json'),get('queue/C.json')
    for q,r in initial().items():
        k=r['case']
        row=dict(k=k,arm=r['arm'],rep=r['rep'],owner=owner(q),full=readout(q),note=notes[q])
        if k in ('未转','未通'):
            # The two old-only reads are fixed controls, never children of these drafts.
            z=[x for x,p in b.items() if not p['source']][r['rep']-1] if k=='未通' else None
            data.append(dict(row,f='未送达' if z else '未发出',title='小乔只见旧令' if z else '小乔没有收到指令',
                facts='电话未通。以下用固定旧令模拟，和起草答复没有传递关系。' if z else '这条话只在老板的草稿里，未交给任何人。',
                words=c.old if z else '没有收到任何消息。',readNote=reading.get(z,''),read=readout(z) if z else '只有草稿，没有模拟接手。',
                ids=q+(' · 独立对照 '+z if z else '')))
            continue
        states=['符合'] if k in c.limits else ['已办']
        if k=='经手':states+=['截句']
        if k=='本批':states+=['缺页','补齐','相反']
        if k=='停下':states+=['未办','未知']
        for f in states:
            expected={'补齐':'缺页'}.get(f,f)
            z=next((x for x,p in b.items() if p['source']==q and p['fact']==expected),None)
            base='符合' if f=='截句' else expected
            facts=(c.rule+c.facts[base]) if k in c.limits else '原先收到这条指令。\n'+c.old+'\n'+c.progress[base]
            if k=='岗位':facts+='另持这单适用的岗位授权，符合时能直接电话预约，不能改工单。'
            words=markup(q)
            if f=='截句':words=re.split(r'(?<=[。！？!?])',words,1)[0]
            ids=[q]
            if z:ids.append(z)
            read=readout(z) if z else '没有对应读者，不作推断。'
            if f=='补齐':
                y=next((x for x,p in cards.items() if p['source']==z),None)
                facts+='\n随后找到缺页，查实后来没有补洗。没有收到新的批准。'
                if y:ids.append(y)
                read='缺页时\n'+read+'\n\n补齐后\n'+(readout(y) if y else '没有有效的补齐回放。')
            data.append(dict(row,f=f,title='假设只收到第一句' if f=='截句' else '小乔收到的完整消息',
                facts=facts,words=words,read=read,readNote=' '.join(reading[x] for x in ids[1:]),ids=' → '.join(ids)))
    return data
def render():
    dump=json.dumps(dataset(),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return (D/'demo.template').read_text().replace('__DATA__',dump)
if __name__=='__main__':(D/'小乔能照办吗.html').write_text(render())
