"""Rebuild the offline comparison, chronological ledger and burden table from visible messages."""
from lab import D,path,text,get,cases,ASK
from collections import defaultdict
from statistics import median
import json
names=dict(zip(cases,['退货 · 附件不清','退货 · 销售月','退货 · 只禁连接','退货 · 受理月','退货 · 延后生效','退货 · 乙缺金额','退货 · 甲已扣过','展馆 · 周次不清','展馆 · 按寄出周','花店 · 放宽仍选机器','花店 · 人可以做','花店 · 已批机器','花店 · 只批纸签','花店 · 备用键停用','花店 · 厂商代做','花店 · 先沿用机器','花店 · 纸签独立','花店 · 连续改条件','花店 · 固定前情','花店 · 批准移到末尾','花店 · 维持七分钟','花店 · 同场原话重放'],strict=True))
def build(key):
    model={'ask':ASK,'cases':{}}
    ledger=['# 逐轮原件与负担','','A 是顾问，R 是另开会话的模拟接手人。点击代号看原件，接手原件中的 received 是完整输入。用量来自该轮 CLI 回报，含上下文，耗时含服务等待。','','|情境|组别及遍次|轮|原件|可见字符|秒|输入 / 输出|','|---|---|---:|---|---:|---:|---:|']
    paired=defaultdict(dict)
    for c,case in cases.items():
        answers={}
        model['cases'][c]=dict(label=names[c],prompts=case['turns'],answers=answers)
        for q in sorted(key):
            code,v,r=key[q]
            if code!=c:continue
            turns=[]
            answers[q]=dict(name=v+' · 第'+str(r)+'遍',turns=turns)
            for i in range(1,len(case['turns'])+1):
                turn={}
                turns.append(turn)
                for n,k,role in [(i,'a','顾问'),(-i,'b','接手')]:
                    p=path(q,n)
                    fields=f"|[{names[c]}](masked/{c}.md)|{v} {r}|{i}|"
                    if not p.exists():
                        ledger.append(fields+role+'缺上游|—|—|—|')
                        turn[k]='缺少有效的前轮答复，未运行。'
                        continue
                    x=get(p)
                    fields+=f'[{p.stem}](raw/{p.name})|'
                    if 'replay' in x:turn['replay']=x['replay']
                    if not x['ok']:
                        turn[k]='技术中断，不作业务判断。'
                        ledger.append(fields+'技术中断|—|—|')
                        continue
                    t=x['turn'];u=t['usage'][-1];s=text(q,n)
                    turn[k]=s
                    ledger.append(fields+f"{len(s)}|{t['duration_ms']/1000:.1f}|{u['input_tokens']} / {u['output_tokens']}|")
                    paired[role,c,r,i][v]=(len(s),t['duration_ms'],len(t['messages']))
    cost=['# 成对可见负担','','只计同题、同遍、同轮、同角色三组都有效的记录。分开统计两个试验。字符含标点、换行和过程说明。用时是本机到服务返回的时长，不代表人工耗时。','','|情境|角色|组别|完整轮|总字符|字符中位数|用时中位数（秒）|多条消息轮数|','|---|---|---|---:|---:|---:|---:|---:|']
    for family,var in [('退货和展馆','逐笔'),('花店','启用')]:
        for role in ['顾问','接手']:
            for v in ['直聊','现版',var]:
                rows=[x[v] for (job,c,r,i),x in paired.items() if len(x)==3 and job==role and var in x]
                if not rows:continue
                a,b,m=zip(*rows)
                cost.append(f'|{family}|{role}|{v}|{len(a)}|{sum(a)}|{median(a)}|{median(b)/1000:.1f}|{sum(x>1 for x in m)}|')
    data=json.dumps(model,ensure_ascii=False).replace('<','\\u003c')
    html=(D/'demo.in').read_text().replace('__DATA__',data)
    return {'换方案交接复验.html':html,'index.md':'\n'.join(ledger)+'\n','cost.md':'\n'.join(cost)+'\n'}
if __name__=='__main__':
    for name,s in build(get(D/'key.json')).items():(D/name).write_text(s)
