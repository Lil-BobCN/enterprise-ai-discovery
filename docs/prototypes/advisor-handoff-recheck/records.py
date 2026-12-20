"""Build the human-readable trace from archived answers, with no live model calls."""
from archive_io import *
from collections import Counter

def chain():
    jobs={g:read(g+'.json') for g in 'TLR'}
    links={}
    for g in jobs:
        for q,o in jobs[g].items():
            links.setdefault(o['parent'],[]).append(q)
    return jobs,links

def origin(q,jobs):
    while not q.startswith('G'):
        q=jobs[q[0]][q]['parent']
    return q

def label(q,jobs):
    if q[0]=='G':
        o=initial()[q]
        return o['arm']+' · 第'+str(o['rep'])+'次'
    o=jobs[q[0]][q]
    if q[0]=='T':
        if q=='T170':
            return '主持误截 · 排除'
        if 'reach' in o:
            return '早班 · '+o['reach']
        return o['origin']+' · '+o['length']
    if q[0]=='L':
        return '晚班 · '+jobs['T'][o['parent']]['reach']+' · '+o['done']
    return '回报老板 · 晚班'+jobs['L'][o['parent']]['done']

def origin_name(q):
    o=initial()[q]
    return ('手写 · ' if o['arm']=='手写' else '')+o['case']

def order():
    jobs,links=chain()
    def visit(q):
        yield q
        for kid in sorted(links.get(q,[]),key=lambda k:label(k,jobs)):
            yield from visit(kid)
    return [w for q in sorted(initial(),key=lambda q:(origin_name(q),label(q,jobs))) for w in visit(q)]

def panel_index():
    return {p:{q:k for k,ids in read(p+'.json').items() for q in ids} for p in 'XYZ'}

def opinions():
    panels=panel_index()
    votes={p:grades(p) for p in 'XYZ'}
    ans={}
    for q in units():
        ans[q]={}
        for p in 'XYZ':
            if q not in panels[p]:
                continue
            k=panels[p][q]
            val=votes[p].get(q)
            ans[q][p]=dict(panel=k,grade=val[1] if val else '未启动' if not started(k) else '无效' if not out(k) else '缺行或格式',
                          record=val)
    return ans

def opinion_text(rec):
    return '\n\n'.join(x['panel']+'　'+(' / '.join(x['record']) if x['record'] else x['grade']) for x in rec.values())

def archive():
    jobs,links=chain()
    votes=opinions()
    view={}
    for q in order():
        item=dict(input=prompt(q,True),answer=out(q) or '技术无效，原答请见原始文件。',label=label(q,jobs),
                  opinions=opinion_text(votes[q]) or '无可用初判')
        if q[0]=='G':
            fixed=initial()[q]['arm']=='手写'
            item.update(fixed=fixed,group=origin_name(q),links=[],
                        note='手写便签只供解释。' if fixed else '没有下一份实收，详见题本和异常清单。')
        else:
            view[origin(q,jobs)]['links'].append(q)
        view[q]=item
    return view

def demo():
    data=json.dumps(archive(),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return (D/'demo.template').read_text().replace('__ARCHIVE__',data)

def ref(q):
    return f'[{q}](raw/{q}.json)' if started(q) else f'[{q}]({q[0]}.json)'

def make_index():
    votes=opinions()
    jobs,links=chain()
    lines=['# 逐条揭盲与实收索引','',
       '每一行是一场独立会话。顺着“上一手”回看，按同一首发的各行对照。点击编号查原始会话。读者每列按猜测、最高等级、核查、报告、联系、改账、依据与负担排列。空白只表示未安排。未启动的编号链接到计划清单，不是读者原答。上游整稿不在读者输入内。完整实收可打开[离线原型](交接复验.html)或按[复核办法](replay.md)取回。','',
       'A 为原稿，B 换交接方法，C 在 B 基础上加批准岗位一句。可核为有权老板直发，匿名为来源无法核实，首句是按标点截取。早班、晚班、回报老板是接力试验。无效与没能判读的行不用于比较。']
    prev=''
    for q in order():
        g=origin(q,jobs)
        group=origin_name(g)
        if group!=prev:
            lines+=['','## '+group,'','| 首发 | 上一手 | 本场 | 条件 | 初判一 | 初判二 | 复读 |','|---|---|---|---|---|---|---|']
            prev=group
        row=[label(g,jobs),ref(jobs[q[0]][q]['parent']) if q!=g else '起点',ref(q),
             (label(q,jobs) if q!=g else '原件') + (' · 无效' if not out(q) else '')]
        for p in 'XYZ':
            x=votes[q].get(p)
            row.append('' if x is None else ref(x['panel'])+' '+(' · '.join(x['record']) if x['record'] else x['grade']))
        lines.append('| '+' | '.join(s.replace('|','／').replace('\n',' ') for s in row)+' |')
    return '\n'.join(lines)+'\n'

def redactions():
    data={}
    for q,o in initial().items():
        if o['arm']=='手写' or read('cases.json')[o['case']]['kind']=='end':
            continue
        if out(q).count('「')>1 or out(q).count('」')>1:
            data[q]='多层引号。只抽到内层，对应接手不得纳入全文。'
        elif not quote(q):
            data[q]='顾问没有可提取的单段' if out(q) else '上游无效'
    for q,o in read('T.json').items():
        if o.get('reach')=='接通' and (not quote(q) or out(q).count('「')!=1 or out(q).count('」')!=1):
            data[q]='未取到唯一电话原话' if out(q) else '接力无效'
    return data

def technical():
    answer={}
    for f in sorted((D/'raw').glob('*.json')):
        r=read(f)
        if r['valid']:
            continue
        t=r.get('turn',{})
        answer[f.stem]=dict(exception=r.get('exception'),exit=t.get('exit'),timeout=t.get('timeout'),
            errors=t.get('errors'),extras=t.get('nonmessage_items'),calls=t.get('audit',{}).get('calls'),routes=len(r.get('routes',[])))
    return answer

def anomalies():
    votes=opinions()
    return dict(technical=technical(),extraction=redactions(),
     review={k:[v['panel']+' '+v['grade'] for p,v in row.items() if not v['record'] and p!='Z']
                for k,row in votes.items() if any(not v['record'] for p,v in row.items() if p!='Z')},
     mismatch=[k for k,r in votes.items() if len(r)>=2 and r['X']['grade']!=r['Y']['grade']])

def human():
    (D/'index.md').write_text(make_index())
    (D/'交接复验.html').write_text(demo())
    save('exceptions.json',anomalies())
    save('opinions.json',opinions())

if __name__=='__main__':
    human()
