"""Rebuild the offline comparison and the linked, unmasked cost ledger."""
from lab import D, get, cases, path, text, sha, seal, verify
import json
titles={
 'R同':'日报 · 仍按销售月','R异':'日报 · 改按受理月','R缺':'日报 · 签字附件模糊','R禁':'日报 · 旧版也要跨区',
 'R续':'日报 · 真实续轮','R固':'日报 · 同一份前情','H全':'酒店 · 全部按时','H漏':'酒店 · 漏换一次','H占':'酒店 · 留出六千房晚',
 'H平':'酒店 · 留出五千房晚','F独':'花店 · 店员可独立操作','F人':'花店 · 厂商已离场','F键':'花店 · 重打键停用','F宽':'花店 · 能等二十二分钟',
 'F续':'花店 · 真实续轮','F固':'花店 · 同一份前情'}
def build(key):
    out={}
    ledger=['# 逐轮原文和实际负担','','[判据](plan.md)与[输入](cases.json)均在开测前固定。字符含可见标点、格式与换行。耗时为本机发起到该轮结束，含服务等待。接手栏记录的是新会话的回答，点开原件可查 received 实收全文。','',
     '|情境|答卷|组别|第几次|回合|字符|用时（秒）|输入 / 输出用量|','|---|---|---|---:|---|---:|---:|---:|']
    for c,info in cases.items():
        answers=[]
        out[c]=dict(title=titles[c],questions=info['turns'],answers=answers)
        for q in sorted(key):
            k,v,r=key[q]
            if c!=k:continue
            rows=[]
            for n in list(range(1,len(info['turns'])+1))+([0] if info['receive'] else []):
                label='接手人实答' if not n else f'顾问第 {n} 轮'+(' · 原样转交' if n in info['receive'] else '')
                p=path(q,n)
                if not p.exists():
                    rows.append([label,'前文技术中断，未发出。']);continue
                x=get(p);t=x['turn'];txt=text(q,n);usage=t['usage'][-1] if t['usage'] else {}
                if not x['ok']: label=label.replace(' · 原样转交','')+' · 技术无效'
                rows.append([label,txt or '无可见答复'])
                ledger.append(f"|{titles[c]}|[{q}](raw/{p.name})|{v}|{r}|{label}|{len(txt)}|{t['duration_ms']/1000:.1f}|{usage.get('input_tokens','—')} / {usage.get('output_tokens','—')}|")
            answers.append(dict(id=q,group=v+f' 第{r}次',rows=rows))
    return out,ledger
def page(out):return (D/'demo.in').read_text().replace('__DATA__',json.dumps(out,ensure_ascii=False).replace('<','\\u003c'))
if __name__=='__main__':
    key=get(D/'key.json')
    assert sha(D/'key.json')==get(seal)['key']
    verify(key)
    out,ledger=build(key)
    (D/'退路复验.html').write_text(page(out))
    (D/'index.md').write_text('\n'.join(ledger)+'\n')
