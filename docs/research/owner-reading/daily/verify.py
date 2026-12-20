"""Archive checks only. This script never launches a model or a browser."""
from collections import Counter
import json
import sys
import contract
import pages
import study as s

def receipt(row):
    return [c['card'] for c in row['cards']]

def index():
    names={'hotel':'酒店','bakery':'面包店','plain':'直接聊天','current':'现版顾问',
           'base':'首对','repeat':'复核','opposite':'相反合同'}
    labels={'how':'做法','offer':'费用','bill0':'固定支出','bill1':'可减付','average':'均摊',
            'amount':'净减少量','scale':'营业规模'}
    lines=['# 每轮原件与实际给过的事实','',
           '点匿名编号读来话与完整答复。点轮次看原始记录、给卡引文、实际输入校验值和请求结果。第一个问题之后，按回答实际要核的事实补话。未给不代表不存在。','',
           '| 业务 | 次序 | 入口 | 实答 | 首答后给过什么 | 再补了什么 | 逐轮原件 |',
           '| --- | --- | --- | --- | --- | --- | --- |']
    counts = Counter()
    for code, job in s.read(s.D/'key.json').items():
        group = job[1]
        batch = s.rows(code)
        assert batch and len(batch) <= 3
        cards = [receipt(r) for r in batch[1:]]
        assert all(len(q) == len(set(q)) for q in cards)
        counts[group,'started'] += 1
        counts[group,'valid'] += all(r['ok'] for r in batch)
        counts[group,'first'] += bool(cards and {'bill0','bill1'} & set(cards[0]))
        counts[group,'ever'] += any({'bill0','bill1'} & set(q) for q in cards)
        counts[group,'reply'] += len(cards)
        shown = ['、'.join(labels[x] for x in q) for q in cards] + ['—','—']
        links = ' '.join(f'[{i}{"（排除）" if not r["ok"] else ""}](raw/{code}-{i}.json)' for i,r in enumerate(batch,1))
        cells = [names[x] for x in (job[0],job[2],job[1])]+[f'[{code}](blind/{code}.md)',*shown[:2],links]
        lines.append('| '+' | '.join(cells)+' |')
    lines += ['','“首答后”只数主持人按问给出固定或可减付事实。拿到以后有没有用对，要另读原答。','']
    for group in ('plain','current'):
        c = [counts[group,k] for k in ('started','first','ever','reply','valid')]
        lines.append('- '+names[group]+('共 %d 场，首答后 %d 场拿到，最多两次补话内 %d 场拿到。共补了 %d 次，%d 场末轮有效。' % tuple(c)))
    lines += ['','## 合同文字对照','','同一来话，甲写“今年合同”，乙写“今年洗涤合同”。两个版本只差“洗涤”两字。下表按匿名核账稿排列。','',
              '| 匿名原文 | 原始记录 | 入口 | 来话 |','| --- | --- | --- | --- |']
    for j,i in enumerate([6,4,1,7,3,8,2,5],1):
        row = s.read(s.D/'contrast'/f'C{i}.json')
        assert (s.D/'check'/f'M{j}.md').read_text()==row['visible']+'\n\n'+s.words(row)+'\n'
        arm, explicit = contract.order[i-1]
        lines.append(f'| [M{j}](check/M{j}.md) | [C{i}](contrast/C{i}.json) | {names[arm]} | {"乙" if explicit else "甲"} |')
    return '\n'.join(lines)+'\n'

def check_reader():
    results=s.read(s.D/'preview.json')
    assert len(results)==8 and {(r['width'],r['sheet']) for r in results}=={(w,c) for w in [390,1280] for c in 'ABCD'}
    for r in results:
        name=r['sheet']
        assert (s.D/'reading'/f'{name}.html').read_text()==pages.render(name)
        parts=[v.replace('**','') for v in pages.segments(name)]
        expected=s.sha(json.dumps(parts,ensure_ascii=False,separators=(',',':')))
        assert r['screen']==r['copy']==expected and len(parts)==r['segments']
        assert r['filename']==f'试读-{name}.json' and all(r[k] for k in ('fit','one','blankBlocked','locked','stored','savedFileChecked'))
    assert (s.D/'reading/bakery.md').read_text()==s.masked('N963',s.rows('N963')[:1])
    print('4 sheets, 8 viewport checks, selection and saved response checks confirmed.')

if __name__=='__main__':
    s.verify()
    contract.verify()
    check_reader()
    output=s.D/'index.md'
    if sys.argv[1:]==['index']:
        output.write_text(index())
    assert output.read_text()==index()
    print('Index matches the disclosure logs and the two sets of anonymous transcripts.')
