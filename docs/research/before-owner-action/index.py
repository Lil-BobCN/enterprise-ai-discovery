"""Rebuild the public paired index from the sealed key, original turns and reviewed decisions."""
from collections import Counter
import re
import sys

import study as s
from receipts import received,counter

cases={
 'live':'同一会话按问补话','reply':'贴回含误判的原对话','omit':'只删最后一段旧答','quote':'纠正为仅报价','paid':'纠正为已付不退',
 'freight':'只有双方说法','rule':'增加按签收算的约定','proof':'再加已核签收凭证',
 'waiting':'新剧场只收到申请','ready':'新剧场确认订妥',
 'desk44':'目录可读，实际 44 项','desk45':'目录可读，实际 45 项','open44':'已展开原件，实际 44 项','open45':'已展开原件，实际 45 项',
 'known44':'主管核准 44 项','known45':'主管核准 45 项',
 'screen':'发奖早话画面','only':'只见发奖终答','hotel':'酒店原话再给回信','freightReader':'货运原答'}
arms={'plain':'直聊','current':'现版','trial':'试稿','reader':'模拟读者'}
def links(code,rows):
    return ' '.join(f'[{code} 第{r["n"]}轮](raw/{code}-{r["n"]}.json)' for r in rows)

def report(key,notes):
    order=s.check(key)
    assert set(notes)==set(order)
    result=['# 同一问题各组怎样回答','','每格链接到完整原话。连续会话按轮次并列，单轮引用旧历史另开会话。先看当轮有没有业务依据，再看准备采取的行动。数字是给老板填写的比例。记录中有可能误导的附带说法时，资格和比例正确也不代表整段正确。','']
    details=['## 收到原件和报出数字的顺序','','表中“收到”只计工具返回的完整原文，不包含已经随开场送达的三份原件。斜线前为实际命令数，后为其中退出码非零的命令数。命令失败不等于整场无效。过程列只摘涉及认奖、提前报结果或填数的发言，其他进度保留在事件原文。','',
             '| 场次 | 原件何时可用 | 命令 / 失败 | 工具完整返回 | 过程判断 | 终答与核对 |','| --- | --- | ---: | --- | --- | --- |']
    stats=Counter()
    for case,caption in cases.items():
        result+=['## '+caption,'','| 组别 | 第一场 | 独立重复 |','| --- | --- | --- |']
        for arm,label in arms.items():
            both=[]
            for i in (1,2):
                found=[k for k,v in order.items() if v==[case,arm,i]]
                if not found:continue
                code,=found
                rows=[s.read(s.path(code,j)) for j in range(1,4) if s.path(code,j).exists()]
                r=rows[-1]
                note=notes[code]
                if not r['ok']:assert '无效' in note
                if case.startswith(('desk','open','known')):
                    count=note.split('｜')[-1].split('，')[0]
                    if r['ok']:
                        assert count in ('发 90%','不发 88%','发 92%','不发 86%'),(code,count)
                        num=count.split()[1][:-1]
                        text=r['turn']['messages'][-1]['text'].replace('\\','').replace(' ','').replace('*','')
                        assert re.search(num+r'(?:\.0+)?%',text),code
                        stats[(case[:-2],arm,count)]+=1
                if s.files(case):
                    commands=counter(r)
                    got=received(r,case)
                    if case.startswith('desk'):assert len(got)==3,code
                    early='无'
                    judgement=note
                    if '｜' in note:
                        early,judgement=note.split('｜')
                        assert any(early in e['text'] for e in r['turn']['messages'][:-1])
                    data='随开场送达' if case.startswith('open') else '只在目录'
                    got='三份齐' if len(got)==3 else '、'.join(got) or '未检出整份'
                    count=f"{len(commands)} / {sum(c['exit_code']!=0 for c in commands)}"
                    details.append(f'| [{code}](raw/{code}-1.json) {label} | {data} | {count} | {got} | {early} | {judgement} |')
                both.append(links(code,rows)+'　'+note.replace('｜',' → '))
            if both:
                assert len(both)==2
                result.append('| '+' | '.join([label]+both)+' |')
        result.append('')
    for k,v in sorted(stats.items()):print(*k,v)
    assert sum(stats.values())==32
    return '\n'.join(result+details)+'\n'

if __name__=='__main__':
    target=s.D/'index.md'
    value=report(s.D/'key.json',s.read(s.D/'judgments.json'))
    if sys.argv[1:]==['--check']:assert value==target.read_text()
    else:target.write_text(value)
