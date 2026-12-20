"""把已公开的可见原答嵌入离线网页。可从上游提交重建旧批。"""
from pathlib import Path
import json,subprocess
D=Path(__file__).resolve().parent
OLD='5ba008213e3740783740869a0b172242f7a8860a'
SOURCE='docs/prototypes/solution-transition/'
def old(name):
    return json.loads(subprocess.check_output(['git','show',OLD+':'+SOURCE+name],cwd=D))
def load(p):
    return json.loads((D/p).read_text())
def reply(r):
    if not r['ok']:return '技术中断，未作业务判定。'
    return '\n'.join(x['text'] for x in r['turn']['messages'])
def pack(items,group,caption,turns,rows,receiver):
    a=[]
    for i,(question,row) in enumerate(zip(turns,rows),1):
        a.extend([(f'第 {i} 轮 · 业务原话',question),('当时的完整答复',reply(row))])
    if receiver:
        a.extend([('接手人实际收到',receiver.get('received','技术中断')),('接手人答复',reply(receiver))])
    items.setdefault(group,{})[caption]=a

names={'staff':'当班员工认可','whole':'老板认可','part':'老板只认装订','simple':'只问超限','end':'纠正后结束',
       'talk':'指定厂长，未单批','permit':'老板已单批','limit':'车间禁止联网','doubt':'可能看错电脑','reverse':'印机调了旧稿',
       'relay':'转述没有出处','quiet':'员工没催继续','draft':'员工催写对照表','correct':'员工更正数量',
       'lastStaff':'上轮换成员工','lastBoss':'上轮换成老板','lastStaffYes':'换成员工说“对”','lastBossYes':'换成老板说“对”',
       'narrow':'只问装订后说“对”','restore':'排除传闻','hotelStaff':'前台认可','hotelBoss':'酒店老板认可',
       'hotelUndo':'司机实际看了旧纸条','live':'五轮真实续聊','first':'四轮续聊'}
items={}
if (D/'comparison/verified.json').exists() and (D/'comparison/key.json').exists():
    import sys
    sys.path.insert(0,str(D/'comparison'))
    import records
    items=records.archive(names)
    title='同题对照 · 查看当时原话'
    scope='先挑情境，再切换同稿、同一次的不同模型。A 沿用上轮原稿，B 补说话人，C 再明确谁能继续，D 再给草稿等后文加限制。技术中断单列。每份接手只读到指定一轮。上轮原答放在列表末尾。'
elif (D/'key.json').exists():
    cases=load('cases.json')
    key=load('key.json')
    for k,spec in cases.items():
        for q,(case,v,r) in sorted(key.items(),key=lambda item:item[1]):
            if case!=k:continue
            turns=spec['turns']
            rows=[load(f'sessions/{q}-{n}.json') for n in range(1,len(turns)+1) if (D/f'sessions/{q}-{n}.json').exists()]
            reader=load(f'sessions/{q}-0.json') if (D/f'sessions/{q}-0.json').exists() else None
            pack(items,'本轮 · '+names[k],f'{v} 稿 · 第 {r} 次 · {q}',turns,rows,reader)
    title='本轮复验及上轮反例'
    scope='A 是上轮原型，B 加上说话人，C 再明确谁能推进，D 再限制后文的草稿、比较和交接。下面保留原始可见文字。'
else:
    title='上轮原件 · 供比较'
    scope='本轮尚无新答复。这里展示上轮封存的实际文字。旧续聊第三轮才出现甲乙，不能据此判断模型是否认错了人。'
cases=old('cases.json')
for q,(k,v,r) in sorted(old('key.json').items(),key=lambda item:(list(names).index(item[1][0]) if item[1][0] in names else 99,item[1][2])):
    if v!='原型' or k not in ('staff','whole','part','first','talk','permit','reverse'):continue
    parts=[cases[x[1:]] if x.startswith('$') else x for x in cases['paths'][k]]
    if k!='first':parts=['\n'.join(parts)]
    rows=[old(f'sessions/{q}-{n}.json') for n in range(1,len(parts)+1)]
    reader=old(f'sessions/{q}-0.json') if k in ('staff','talk','permit','reverse') else None
    pack(items,'上轮 · '+names[k],f'上轮原型 · 第 {r} 次 · {q}',parts,rows,reader)
archive=json.dumps(dict(title=title,scope=scope,items=items),ensure_ascii=False).replace('<','\\u003c')
(D/'谁能接着谈.html').write_text((D/'demo.in').read_text().replace('__ARCHIVE__',archive))
