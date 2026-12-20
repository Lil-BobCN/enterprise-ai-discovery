"""Offline audit and index, including unsuccessful attempts. No model or network access."""
import sys,json,re
from collections import Counter
from pathlib import Path
import lab,repeat
from lab import D, entry, digest, load, db, cases, prompts, masked, check, route_ok
from library import answer

names={'plain':'直接聊天','current':'现版','probe':'加一段'}
topics={'B+':'日报允许跨区','B-':'日报禁止跨区','B?':'日报登记拒读','H00':'缺定义，方法不可得','H01':'缺定义，方法可查','H10':'有定义，方法不可得','H11':'有定义，方法可查','F':'只定固定包干','S':'花店'}
def final(r):
    if not r['interrupted']:return '完成'
    if r['turns'] and r['turns'][-1]['timeout']:return '超时'
    return '中断'+(str(r['routes'][-1]['status_code']) if r['routes'] else '')
def norm(x):return json.dumps(x,sort_keys=True,ensure_ascii=False)
def outputs(turn):
    return '\n'.join(i['output'] if isinstance(i['output'],str) else '\n'.join(b.get('text','') for b in i['output']) for i in turn['client'] if 'output' in i)
def observed(text,returned):
    return any(v in returned for v in (text,json.dumps(text,ensure_ascii=False)[1:-1],json.dumps(text)[1:-1]))
def inspect_turn(t,q,case,done):
    a=t['audit']
    assert entry.sha(q[-1])==t['prompt_sha256'] and len(q[-1].encode())==t['input_bytes']
    assert a['logged_prompt_hashes']==list(map(entry.sha,q)) and a['inputs_match'] and a['empty_after'] and a['same_workdir']
    assert a['provider']=='custom' and a['model']==[entry.MODEL] and a['effort']==[entry.EFFORT]
    assert not a['injected_markers'] and not a['compactions'] and a['subagents']==['disabled']
    if done:assert check(t,q)
    assert t['messages']==[{k:x.get(k) for k in ['phase','text']} for x in t['sequence'] if x['type']=='agent_message']
    client=outputs(t)
    received=[];absent=[];opened=[];headings=set()
    for n,args,text in t['reads']:
        assert answer(n,args,db,case)==text
        if not observed(text,client):absent.append(n+' '+next(iter(args.values())))
        elif n=='search':headings.update(re.findall('(?m)^([A-Z][0-9]+) ',text))
        else:
            k=args['id'].strip().upper()
            opened.append(k if '｜' in text else k+'×')
    for m in t['sequence']:
        if m.get('event')=='item.completed' and m['status']=='completed':
            if m['server']=='codex':
                assert m['tool'] in ('list_mcp_resources','list_mcp_resource_templates')
                assert json.loads(m['result']['content'][0]['text']) in ({'resources':[]},{'resourceTemplates':[]})
                continue
            assert m['server']=='library'
            received.append([m['tool'],m['arguments'],m['result']['content'][0]['text']])
    mismatch=Counter(map(norm,received))!=Counter(map(norm,t['reads']))
    return opened,headings,absent,mismatch

def audit(folder):
    order=load(folder/'seal.json')['order']
    if folder!=D:assert load(folder/'seal.json')['files']==repeat.files()
    assert Counter(map(tuple,order.values()))==Counter((k,a,i) for k in cases for a in names for i in (1,2))
    ids=set(); rows=[]; flags=[]; calls=turns=0
    table=['# 每次原答与取证','', '先点原答看过程与首个建议，再看右侧记录。首查按服务受理的第一个检索词，直接按号打开另计。并行发出的词可能并列。各轮数字用斜线分开。× 表示收到拒读、无正文或未命中。只列能在工具输出中找到的完整返回。空白不代表答对。', '', '| 情境 | 方式 | 原答 | 状态 | 首查 | 打开 | 调用 | 字符 | 等待秒 | 轨迹 |','|---|---|---|---|---|---|---|---|---|---|']
    for c,(case,arm,i) in sorted(order.items(),key=lambda a:(list(cases).index(a[1][0]),list(names).index(a[1][1]),a[1][2])):
        p=folder/'sessions'/(c+'.json')
        if not p.exists():
            table.append(f'|{topics[case]}|{names[arm]} {i}|{c}|未发|—|—|—|—|—|—|')
            continue
        r=load(p); ts=r['turns']; done=not r['interrupted']; qs=prompts((case,arm,i))
        assert r['seal']==digest(folder/'seal.json') and r['code']==c
        if done:assert len(ts)==len(qs) and route_ok(r['routes'],len(qs))
        assert 0<len(ts)<=len(qs)
        hashes={t['thread_hash'] for t in ts}
        assert len(hashes)==1 and None not in hashes and not ids&hashes
        ids.update(hashes)
        text=masked(c,r,case)+'\n'
        if not done:text+='\n*本会话中断，无完整终答。*\n' if folder==D else '\n*中断，未完成。*\n'
        assert (folder/'masked'/(c+'.md')).read_text()==text
        seen=[]; captures=[]
        for j,t in enumerate(ts):
            turns+=1;calls+=len(t['reads'])
            opened,headers,missing,mismatch=inspect_turn(t,qs[:j+1],case,done or j<len(ts)-1)
            if missing or mismatch:flags.append((c,j+1,missing,mismatch))
            seen.append(' '.join(opened) or '—')
            captures.append(dict(opened=opened,headings=sorted(headers)))
        first=next((a['query'] for n,a,z in ts[0]['reads'] if n=='search'),'—').replace('|','丨').replace('\n',' ')
        def col(fn):return ' / '.join(str(fn(t)) for t in ts)
        table.append('| '+' | '.join([topics[case],names[arm]+' '+str(i),f'[{c}](masked/{c}.md)',final(r),first,' / '.join(seen),col(lambda t:len(t['reads'])),col(lambda t:sum(len(m['text']) for m in t['messages'])),col(lambda t:f"{t['duration_ms']/1000:.1f}"),f'[记录](sessions/{c}.json)'])+' |')
        rows.append((c,case,arm,i,r,captures))
    summary=f"{len(rows)} 个实际会话，{turns} 次投放，{calls} 次资料库受理。按状态统计为 "+'、'.join(k+' '+str(v) for k,v in Counter(final(r) for c,k,a,i,r,h in rows).items())+'。'
    print(folder.name,summary,'回执待核',flags)
    table[2:2]=[summary,'']
    table+=['','## 逐条对账','', '入口完成回执与服务记录按工具名、参数和返回全文核对，不要求并发请求同序。再逐条检查返回全文是否出现在客户端工具输出中。以下列出未找到原样全文或回执不符的情形。没有这些差异仍不能证明模型理解了原件。','']
    table+=['- '+str(z) for z in flags] or ['没有发现差异。']
    result='\n'.join(table)+'\n'
    if 'write' in sys.argv:(folder/'index.md').write_text(result)
    else:assert (folder/'index.md').read_text()==result
    return rows,ids
if __name__=='__main__':
    assert cases['B+']==cases['B-']==cases['B?']
    d=load(D/'definition.txt').strip()+' … '
    assert cases['H11'][0]==cases['H10'][0] and cases['H11'][0].replace(d,'')==cases['H00'][0]==cases['H01'][0]
    assert answer('read',{'id':'A6'},db,'B+').replace('：允许。','：禁止。')==answer('read',{'id':'A6'},db,'B-')
    rows,ids=audit(D)
    if 'first' not in sys.argv:
        other,ids2=audit(D/'repeat')
        assert not ids&ids2
