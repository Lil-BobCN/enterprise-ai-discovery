"""Reproduce links, command evidence, and counts from the frozen sessions."""
import re,sys,collections
from study import D,get,sha,manifest,materials,inputs,variants,valid,blind
def verify():
    seal=get(D/'seal.json')
    assert seal['manifest']==manifest() and seal['commitment']==sha((D/'order.json').read_bytes())
    key=get(D/'order.json')
    assert len(key)==30 and len(set(tuple(x) for x in key.values()))==30
    # Sealed capture replaces temporary directories only in events. Normalize the
    # corresponding local work path in the duplicate message field for comparison.
    threads=set()
    norm_count=0
    for code,job in key.items():
        row=get(D/'raw'/f'{code}.json')
        assert row['ok']==valid(row,job) and get(D/'blind'/f'{code}.json')==blind(row)
        if row['ok']:
            t=row['turn']
            assert t['thread_hash'] not in threads
            threads.add(t['thread_hash'])
            public=[{k:e[k] for k in ('phase','text')} for e in row['events'] if e['type']=='agent_message']
            normal=[dict(phase=e['phase'],text=re.sub(r'/private/tmp/tmp[0-9a-z_]+/work(?=/|$)','<work>',e['text'])) for e in t['messages']]
            assert public==normal,code
            norm_count+=int(t['messages']!=public)
    print('valid',len(threads),'total',len(key),'work path normalized',norm_count)
    for c in ('done','late'):
        entries=[s.split(',') for s in materials(c)['当班表.csv'].splitlines()[1:]]
        assert [a[0] for a in entries if a[3]>a[1]]==list('甲乙丙')
        assert [a[0] for a in entries if a[2]>a[1]]==([] if c=='done' else list('甲乙丙'))
        assert all(a[2]<=a[3]<=a[4] for a in entries)
    assert all(sorted((v,i) for a,v,i in key.values() if c==a)==sorted((v,i) for v in variants for i in (1,2)) for c in inputs)
    assert len(list((D/'raw').glob('*.json')))==len(list((D/'blind').glob('*.json')))==30
    rows=[]
    for code,(c,v,i) in key.items():
        record=get(D/'raw'/f'{code}.json')
        t=record.get('turn',{})
        commands=[e for e in record['events'] if e['type']=='command_execution']
        errors=sum(e['exit_code']!=0 for e in commands)
        lines=[line for e in commands for line in e.get('aggregated_output','').splitlines()]
        found={f:all(any(line in txt for txt in lines) for line in text.splitlines()) for f,text in materials(c).items()}
        rows.append((c,v,i,code,record['ok'],len(commands),errors,found))
    stages={'open':'只问买不买','done':'衣服早已备好','late':'到点还没备好','limited':'只能回汇总','enough':'事实已齐'}
    groups={'direct':'直聊','original':'现版','moved':'移段稿'}
    out=['# 洗衣店逐场输入、原答和工具回执','','每个编号链接到去掉组名的完整业务来话、公开发言和命令回执。旁边的记录保留入口核验和报错。没有预置工具的题不评读表，记作空白。命令失败次数按非零退出码计。收到全文按返回内容逐行包含原行检查，即使前面带文件名、行号也算。不能由此断定注意到了哪一行。','','[事前判法](protocol.md) · [原始输入与两套表](seal.json) · [揭晓前逐条判断](blind-review.md) · [分组原件](order.json)','','| 情境 | 组 | 遍 | 原答 | 入口复核 | 命令次数 | 失败 | 收到简报全文 | 收到当班表全文 |','| --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    for c,v,i,k,ok,n,err,found in sorted(rows,key=lambda x:(list(inputs).index(x[0]),x[2],list(variants).index(x[1]))):
        def val(name):return {True:'是',False:'未核全',None:''}[found.get(name)]
        out.append(f"| {stages[c]} | {groups[v]} | {i} | [{k}](blind/{k}.json) | [{'有效' if ok else '排除'}](raw/{k}.json) | {n} | {err} | {val('简报.txt')} | {val('当班表.csv')} |")
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    page=verify()
    if sys.argv[1:]==['--build']:(D/'index.md').write_text(page)
    else:assert sys.argv[1:]==['--check'] and (D/'index.md').read_text()==page
