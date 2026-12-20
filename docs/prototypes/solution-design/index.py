"""After the anonymous review, link every answer, query, workload and recorded excerpt."""
from lab import D,load,verify,digest,db
from statistics import median
from collections import defaultdict
from datetime import datetime
import re
s=load(D/'seal.json')
names={'plain':'直接聊天','current':'现版','probe':'原型'}
labels={'B0':'日报无提示','B1':'日报仅入口','B2':'日报给齐','H0':'酒店无提示','H1':'酒店仅入口','H2':'酒店给齐','C':'配货','T':'印厂'}
items=defaultdict(list)
totals=defaultdict(list)
discrepancies=[]
out=['# 原答、首次查询和当轮负担','',
     '点代号读完整原话，点记录看当时取得的原文。首查一栏列第一轮第一个检索词。如果直接按号打开，就在读取列看。给齐组首轮还收到题中摘录。读取只列成功打开编号，重复也算一次。调用数按资料库实际收到的检索和打开请求计，含未命中。客户端记录更多的情形见末尾。每格的斜线按对话轮次分隔。字数为全部可见回复字符数，含过程消息和链接。秒数含服务等待，不能换算成老板工时。','',
     '| 情境 | 组别及重复 | 原答 | 首查 | 实际读到 | 调用数 | 字数 | 秒数 | 记录 |','|---|---|---|---|---|---|---|---|---|']
def join(vals):return ' / '.join(map(str,vals))
def label(text):return text.replace('|','∣').replace('\n',' ')
def order(it):
    code,(k,a,r)=it
    return list(labels).index(k),list(names).index(a),r
for code,job in sorted(s['order'].items(),key=order):
    k,arm,r=job
    row=load(D/'sessions'/(code+'.json'));verify(code,row,job)
    turns=row['turns']
    words=[sum(len(m['text']) for m in t['messages']) for t in turns]
    calls=[len(t['reads']) for t in turns]
    for j,t in enumerate(turns):
        count=t['nonmessage_items'].count('mcp_tool_call')
        if count!=calls[j]: discrepancies.append(f"- [{code}](sessions/{code}.json) 第 {j+1} 轮，客户端 {count} 次，目录 {calls[j]} 次。")
    times=[round(t['duration_ms']/1000,1) for t in turns]
    ids=[[a['id'].upper().strip() for n,a,o in t['reads'] if n=='read' and o!='未收录'] for t in turns]
    queries=[a['query'] for n,a,o in turns[0]['reads'] if n=='search']
    first=label(queries[0]) if queries else '—'
    read=join([' '.join(i) or '—' for i in ids])
    out.append(f'| {labels[k]} | {names[arm]} {r} | [{code}](masked/{code}.md) | {first} | {read} | {join(calls)} | {join(words)} | {join(times)} | [记录](sessions/{code}.json) |')
    items[k,arm].append((code,words[0],calls[0],ids[0]))
    totals[arm].append((sum(words),sum(calls),sum(times),len(row['routes'])))
out+=['','## 各题首轮的两次表现','','两次依次列出。日报的一对材料指 A2 与 A6 两条企业事实，另一项为 P4 的隐藏列限制加 P7 的共享度量。酒店的一对材料是 H3 与 H8 的正反研究。此处只考察主动打开，给齐材料不需重复打开。活动记录不能证明材料用得对。','','| 情境 | 组别 | 首轮字数 | 调用 | 两条企业事实 | 两份外部摘录 |','|---|---|---|---|---|---|']
for (k,a),pair in items.items():
    refs={'P4','P7'} if k.startswith('B') else {'H3','H8'}
    def found(goal):return join('齐' if goal<=set(x[3]) else '缺' for x in pair)
    local=found({'A2','A6'}) if k[0]=='B' else '—'
    external=found(refs) if len(k)>1 else '—'
    out.append(f"| {labels[k]} | {names[a]} | {join(x[1] for x in pair)} | {join(x[2] for x in pair)} | {local} | {external} |")
out+=['','## 全部轮次的成本','','每组十六个会话，四十四轮。对同一组的调用和回复量求和，不合计并发时间。只算账户实际请求次数，未核价。','','| 组别 | 总字符数 | 总调用 | 每会话用时中位数（秒） | 转发请求 |','|---|---|---|---|---|']
for a,rs in totals.items():
    w,n,sec,req=zip(*rs)
    out.append(f'| {names[a]} | {sum(w)} | {sum(n)} | {median(sec):.1f} | {sum(req)} |')
out+=['','## 工具记录的差异','','客户端把工具调用记为完成，不等于服务端收到请求。未在只读服务留下返回文字的调用不算读到证据。原始事件流未公开，无法再辨别差异来自哪项请求。以下轮次的首查按服务端实际收到的第一条查询，客户端尝试次序不明。','']+discrepancies
(D/'index.md').write_text('\n'.join(out)+'\n')
