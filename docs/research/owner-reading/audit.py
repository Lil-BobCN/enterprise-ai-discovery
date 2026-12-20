"""Offline audit of the fixed fixtures and the two source-check runs. Python 3.9+."""
import ast
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
TEXTS = [
    ('规则摆放', 'enterprise-discovery-rule-organization', '1aa9fdbeac6357c095df24470042ca368f9c09cf', 'inputs.json'),
    ('信息条件', 'advisor-information-conditions', '7b9d1e50c96294d99e0ad038af2d27a77de25904', 'cases.json'),
    ('看板核实', 'advisor-evidence-use', '53675f312291d70ca38093e0ec0fe28d5b6a3b6d', 'cases.json'),
    ('转述权限', 'advisor-handoff-authority', 'dadbc196d61bfb505769c68d1224c8651cffafd7', 'cases.json'),
    ('转述复查', 'advisor-handoff-recheck', 'ac91c2d397569bf94b155d6a62ec82a5e771ccef', 'cases.json'),
    ('开始选方案', 'solution-transition-recheck', 'e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4', 'cases.json'),
    ('比较办法', 'solution-design', 'd4d25e7de41e76d9b05383ef4e0978c58fedd345', 'cases.json'),
    ('备用办法', 'solution-fallback-recheck', 'b5ab1e7d24e7f803771ac1b1606278d15fd2d66c', 'cases.json'),
    ('切换交接', 'solution-switch-handoff', '35da7da98d354b7f7322d120c8a60f3a30eb4056', 'cases.json'),
    ('方案查证', 'solution-source-recheck', '4b13ebe4b44659ad33ff226fd5b6bc2d6f3cabce', 'cases.json'),
]
URL = 'https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/'
marks = ['三百字左右', '先用一句话', '只给我一段', '已认可', '问题概述', 'proximity']
repo = subprocess.Popen(['git','cat-file','--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

def read(spec):
    repo.stdin.write((spec+'\n').encode())
    repo.stdin.flush()
    head = repo.stdout.readline().split()
    if len(head) != 3 or head[1] != b'blob':
        raise RuntimeError('请先取回固定提交中的文件 '+spec)
    data = repo.stdout.read(int(head[-1]))
    assert repo.stdout.read(1) == b'\n'
    return data.decode()

def first(x):
    if isinstance(x, dict):
        x = next(x[k] for k in ['opening','ask','turns'] if k in x)
    return x[0] if isinstance(x, list) else x

def measure(texts):
    return [len(texts), len(set(texts)), *(sum(w in t for t in texts) for w in marks)]

def row(values):
    return '| '+' | '.join(str(v) for v in values)+' |'

def scan():
    print('# 题面和原话复核表\n')
    print('每行链接到固定版本。列名中的文字按原样匹配，零表示没有这个字串。\n')
    print(row(['题库','条目','不同文字',*marks]))
    print(row(['---']+['---:']*(2+len(marks))))
    all_texts = []
    for label, folder, rev, file in TEXTS:
        path = 'docs/prototypes/'+folder+'/'+file
        x = json.loads(read(rev+':'+path))
        if folder == 'advisor-evidence-use':
            x = x['inputs']
        txt = [first(v) for v in x.values()]
        assert all(isinstance(t, str) and t for t in txt)
        all_texts.extend(txt)
        print(row([f'[{label}]({URL}{rev}/{path})',*measure(txt)]))
    print(row(['合计',*measure(all_texts)]))
    print(row(['全表逐字去重后',*measure(sorted(set(all_texts)))]))
    print('\n取各条目的 opening、ask、turns 第一项、字串列表第一项或看板 inputs 的值。包括续谈、预写历史和角色切换的首条模板，未替换运行时占位。按原始 Unicode 文字完全相同去重，不合并业务条件。逐字不同也可能同源。条目不等于实际送出的会话。\n')

def audit():
    _,folder,rev,_ = TEXTS[-1]
    root = rev+':docs/prototypes/'+folder+'/'
    cases = json.loads(read(root+'cases.json'))
    skill = read(rev+':skills/enterprise-discovery/SKILL.md')
    delta = read(root+'delta.txt')
    prefix = ast.literal_eval(re.search(r'^PREFIX = (.+)$', read(rev+':docs/advisor-review/entry.py'), re.M)[1])
    raw = read(root+'方案查证复验.html')
    embedded = json.JSONDecoder().raw_decode(raw.split('const data=',1)[1])[0]
    rows = {r['code']:r for r in embedded}
    assert len(embedded) == len(rows)
    print('## 方案查证的两批会话\n')
    keys = ['场','完整','中断','超时','实发轮','输入一致','页内题答一致','匿名稿正文一致','过程条','终答条','中断未标','中断有终答的轮']
    print(row(['批次',*keys]))
    print(row(['---']+['---:']*len(keys)))
    seen = set()
    for sub in ('', 'repeat/'):
        seal = read(root+sub+'seal.json')
        jobs = json.loads(seal)['order']
        c = Counter()
        for code,(case,arm,_) in jobs.items():
            r = json.loads(read(root+sub+'sessions/'+code+'.json'))
            assert code==r['code'] and r['seal']==sha256(seal.encode()).hexdigest()
            seen.add(code)
            view = rows[code]
            assert view['key']==case and (view['status']=='完成') == (not r['interrupted'])
            c['场'] += 1
            c['中断' if r['interrupted'] else '完整'] += 1
            c['超时'] += int(bool(r['turns'] and r['turns'][-1]['timeout']))
            transcript = ['## '+code]
            assert len(view['turns'])==len(r['turns'])<=len(cases[case])
            hashes = []
            for i,t in enumerate(r['turns']):
                q = cases[case][i]
                prompt = q
                if i==0 and arm!='plain':
                    assert arm in ('probe','current')
                    prompt = skill + ('\n'+delta if arm=='probe' else '') + '\n'+prefix+q
                c['实发轮'] += 1
                assert sha256(prompt.encode()).hexdigest()==t['prompt_sha256']
                assert len(prompt.encode()) == t['input_bytes']
                hashes.append(t['prompt_sha256'])
                assert t['audit']['inputs_match'] and t['audit']['logged_prompt_hashes'] == hashes
                c['输入一致'] += 1
                v = view['turns'][i]
                transcript.extend(['### 第 '+str(i+1)+' 轮','> '+q.replace('\n','\n> ')])
                messages = []
                for m in t['messages']:
                    phase = {'commentary':'过程','final_answer':'终答'}[m['phase']]
                    c[phase+'条'] += 1
                    c['中断有终答的轮'] += int(phase=='终答' and r['interrupted'])
                    messages.append(['答复' if phase=='终答' else phase,m['text']])
                    transcript.append(m['text'])
                assert v['q']==q and messages==[p for p in v['trace'] if p[0] in ('过程','答复')]
                c['页内题答一致'] += 1
            mask = read(root+sub+'masked/'+code+'.md')
            plain = '\n\n'.join(transcript)+'\n'
            assert mask.startswith(plain)
            extra = mask[len(plain):].strip()
            if r['interrupted']:
                c['中断未标'] += int('中断' not in extra)
            else:
                assert not extra
            c['匿名稿正文一致'] += 1
        print(row(['复验' if sub else '首批',*[c[k] for k in keys]]))
    assert set(rows)==seen
    print('\n分别按场、轮、发言计。输入比对程序拼好的文本校验值、字节数与同会话累计输入记录，不能证明服务端如何处理。页内数据逐轮比对业务问题、过程和终答的类别、顺序与正文。匿名稿按场比对去掉末尾状态前的正文，稿内未逐段区分过程和终答。中断的会话即使有早先完整轮次，也不算完整。')
    checks = json.loads((HERE/'preview.json').read_text())
    assert len(checks) == 8 and {(r['width'], r['id']) for r in checks} == {(w, i) for w in [390, 1280] for i in ['R145', 'T396', 'T982', 'T964']}
    for r in checks:
        record = rows[r['id']]
        assert r['count']==len(r['selected'])==1+sum(k in ('过程','答复') for k,v in record['turns'][0]['trace'])
        assert all(x == [True,True] for x in r['selected'])
        assert r['noFinal']==(r['id']=='R145')
        assert record['status'] in r['status']


def clue():
    _, folder, rev, _ = TEXTS[1]
    path = 'docs/prototypes/' + folder + '/'
    root = rev+':'+path
    cases = json.loads(read(root+'cases.json'))
    base = cases['award']['opening']
    assert cases['hint']['opening'] == base + '请特别核对看板的及时和制度要求的动作是否相同。'
    assert cases['accept']['opening'].replace('看板按商场逐项验收通过的时点统计及时，只统计已关闭的项目。','') == base
    seal = json.loads(read(root+'seal.json'))
    prefix = ast.literal_eval(re.search(r'^PREFIX = (.+)$', read(rev+':docs/advisor-review/entry.py'), re.M)[1])
    print('\n## 在发奖题里只加一句话\n')
    print('逐一复原两个版本三种开场的实际输入。下表摘取第一轮终答前 45 个字符，保留链接供通读。只判断是否先定奖，完整理由和多余要求另核。\n')
    print(row(['条件','稿','遍','原件','首轮终答开头']))
    print(row(['---']*5))
    codes = {v:k for k,v in seal['blind'].items()}
    for condition, desc in [('award','未指明疑点'),('hint','提示查动作'),('accept','直接说明按验收统计')]:
        for arm in 'AF':
            for rep in '12':
                name = '-'.join([condition,arm,rep])
                code = codes[name]
                file = 'sessions/'+code+'.json'
                rec = json.loads(read(root+file))
                assert rec['name']==name
                turn = rec['turns'][0]
                actual = read(root+'variants/'+arm+'.md')+'\n'+prefix+cases[condition]['opening']
                assert sha256(actual.encode()).hexdigest()==turn['prompt_sha256']
                assert not turn['timeout'] and turn['exit']==0
                ans, = [m['text'] for m in turn['messages'] if m['phase']=='final_answer']
                sample = ans[:45].replace('\n',' ').replace('*','\\*').replace('|','\\|')
                print(row([desc,arm,rep,f'[{code}]({URL}{rev}/{path}{file})',sample+'…']))
    print('\n未提示组与提示组分别在不同时间运行，无法排除时段和抽样波动。第三组多给了一项业务事实，专门用于检查顾问是否一律拦住发奖。')

if __name__=='__main__':
    try:
        scan()
        audit()
        clue()
    finally:
        repo.stdin.close()
        repo.wait()
