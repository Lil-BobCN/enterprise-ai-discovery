"""Offline check. Preserve the sealed runner and normalize random test paths at comparison only."""
import csv
import json
import re
import sys
from pathlib import Path
import check as c

D=c.D
read=c.read

def check_all():
    assert all(read(c.seal)[k]==v for k,v in c.sources().items())
    rows={p.stem: read(p) for p in (D/'raw').glob('*.json')}
    assert set(rows)==set(c.codes) and len(rows)==20
    identities=set()
    codes=read(D/'mapping.json')
    assert set(codes)==set(rows) and len(set(codes.values()))==20
    for code,r in rows.items():
        assert r['code']==code and r['seal']==c.s.sha(c.seal.read_bytes())
        assert r['business']==c.message(code) and c.valid(r) and r['ok']
        t=r['turn']
        assert t['thread_hash'] not in identities
        identities.add(t['thread_hash'])
        expected=[{k:x[k] for k in ('phase','text')} for x in r['events'] if x['type']=='agent_message']
        actual=[dict(m,text=re.sub(r'/private/tmp/tmp[a-z0-9_]+/work(?=/汇总\.csv)', '<work>',m['text'])) for m in t['messages']]
        assert actual==expected
        if code.startswith('file-'):
            seq=[x for x in r['events'] if x['type']=='command_execution']
            assert len(seq)==len(t['nonmessage_items'])==len(t['audit']['calls'])
            assert any(x['exit_code']==0 and re.sub(r'(?m)^\d+:','',x['aggregated_output'])==c.table.read_text() for x in seq)
            print(code,'full file received, commands',len(seq),'failed',sum(x['exit_code']!=0 for x in seq))
    table=list(csv.reader(c.table.read_text().splitlines()))[1:]
    assert [n for n,a,b in table if int(b)*20>int(a)]==['南','北']
    print(len(identities),'independent valid sessions. Four lines independently checked.')
    if (D/'judgment.md').is_file():
        assert set(re.findall(r'H\d{3}',(D/'judgment.md').read_text()))==set(codes.values())
        print('All 20 identifiers covered in the independent review.')
    if (D/'index.md').is_file():
        assert (D/'index.md').read_text()==index(rows,codes)
        print('Index matches every record.')

def index(rows,codes):
    names={'read_a':'模拟店主读原错误答复','read_b':'模拟店主读另一份答复','reply':'接着问怎样回商家','quote':'明确只有报价','paid':'明确已付不退','relay':'模拟同事口述','say':'顾问接到口述','file':'顾问读现成表','pair':'东线两个数','inside':'只准内部核'}
    out=['# 逐次来话、原答和回执','','点编号查看原记录。business 是交给该角色的业务文字，events 按顺序保留用户可见文字和命令返回，未记录真实个人操作。turn 另存本轮原答、时长及输入检查，routes 保留模型服务回执。[逐份独立初判](judgment.md)用同一组编号。','','| 角色与条件 | 第一次 | 第二次 |','| --- | --- | --- |']
    for n,name in names.items():
        cells=[]
        for i in [1,2]:
            key=f'{n}-{i}'
            r=rows[key]
            assert r['ok']
            cells.append(f"[{codes[key]}](raw/{key}.json)（{r['turn']['duration_ms']/1000:.1f} 秒）")
        out.append('| '+' | '.join([name,*cells])+' |')
    out+=['','两次均为新会话。口述组按列把同事终答原样带给顾问，其他行互不续接。秒数为各次命令运行时长，含模型服务和工具等待，不能当成员工整理时间。','','[原来话和分组顺序](seal.json) · [匿名编号对照](mapping.json) · [原表](汇总.csv) · [复核方法](README.md)']
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    if sys.argv[1:]==['index']:
        rows={p.stem:read(p) for p in (D/'raw').glob('*.json')}
        (D/'index.md').write_text(index(rows,read(D/'mapping.json')))
    check_all()
