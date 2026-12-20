"""Render exact hotel final messages from a single frozen repeat, without evaluator notes."""
import json
import subprocess

REV = '4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce'
ROOT = 'docs/prototypes/solution-source-recheck/'
WEB = f'https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/{REV}/{ROOT}'


def load(file):
    return json.loads(subprocess.check_output(['git','show',REV+':'+ROOT+file]))


def details(title, body):
    return f'<details>\n<summary>{title}</summary>\n\n{body}\n\n</details>'


def main():
    case = 'H00'
    order = load('repeat/seal.json')['order']
    jobs = [(k,v) for k,v in sorted(order.items()) if v[0]==case]
    assert len(jobs)==6
    groups = dict(plain='直接聊天', current='现版', probe='现版另加试验段')
    output = ['# 酒店换浴巾提示牌，五份完整原答',
              '同一个模拟问题，来自同一批复验。每次先展开一份，看完记下自己打算怎么办、为什么。之后再核对原题和分组。五份都只取实际终答，保留原词、标点和段落。没有插入讲解。页面排版与当时应用可能不同。',
              details('展开当时的模拟提问和四段附带材料',load('cases.json')[case][0])]
    keys = []
    raw = []
    for code, (_,arm,rep) in jobs:
        file = 'repeat/sessions/'+code+'.json'
        rec = load(file)
        if rec['interrupted']:
            assert code=='T896'
            continue
        ans, = [m['text'] for m in rec['turns'][0]['messages'] if m['phase']=='final_answer']
        raw.append(ans)
        title = '原答'+'甲乙丙丁戊'[len(raw)-1]
        output.append(details(title, ans))
        keys.append(f'- {title} · {groups[arm]} · 第 {rep} 遍 · [{code} 原始记录]({WEB}{file})')
    assert len(raw)==5
    output += ['## 缺少完整答复的记录',
               f'复验同题还有[一次直接聊天]({WEB}repeat/sessions/T896.json)中断。早先试读提到的[首批 R145]({WEB}sessions/R145.json)约 210 秒超时，只有两段过程说明。两条都不列作完整建议，也不拿别批答复补齐缺失的配对。',
               details('读后再核对分组和原始会话', '\n'.join(keys)+f'\n\n[复验分组表]({WEB}repeat/seal.json) · [实际拼接方式]({WEB}lab.py#L25-L34) · [额外试验段]({WEB}delta.txt)'),
               '此页按归档代号排序，供核对原文。正式首读时应隔离前一份答复的影响，另存第一次反应。五份读完后形成的印象不能当五名独立读者的观察。']
    doc = '\n\n'.join(output)+'\n'
    assert all(doc.count(t)==1 for t in raw)
    print(doc,end='')


if __name__=='__main__':
    main()
