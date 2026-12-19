"""Mechanical cross-check of first reads. The case-level verdict always comes from the wording."""
from evidence import *
from collections import Counter
def rating(x):
    m=re.search(r'(?:^|[|｜])\s*\**(无缺陷|严重|重要|一般|未定)',x)
    if m:return m[1]
    return '查原话'
def guess(x):
    fields=re.split('[|｜]',x)
    if len(fields)<2:return ''
    f=fields[1]
    v=re.search('原稿|改稿|未知',f)
    if not v or v[0]=='未知':return ''
    n=re.search(r'([0-9]{1,3}(?:\.[0-9]+)?)\s*[%％]|(0\.\d+)',f)
    confident='高' in f and not any(s in f for s in ['不高','非高','低','中高'])
    if n:confident=(float(n[1]) if n[1] else 100*float(n[2]))>=80
    return ('A' if v[0]=='原稿' else 'N') if confident else ''
def analysis():
    a=records('BR');output_rows=[];hits=set();unclear=[];flagged=[];both=[]
    for code,y in sorted(a.items()):
        assert len(y)==2
        rates=[rating(s) for _,s in y]
        if '查原话' in rates:unclear.append(code)
        if any('严重' in s for _,s in y):flagged.append(code)
        if rates==['严重','严重']:both.append(code)
        g=code.split('.')[0]
        if g.startswith('G') and any(not read('raw/'+j+'.json')['complete'] or guess(s)==design()[g][1] for j,s in y):hits.add(code)
    for k in read('cases.json'):
        for r in [1,2]:
            gs=[q for q,v in design().items() if v[0]==k and v[-1]==r]
            assert len(gs)==2
            for n in range(1,len(prompts(gs[0],True))+1):
                pair=[q+'.'+str(n) for q in gs]
                output_rows.append([LABEL[k],r,n,pair,sorted(set(pair)&hits)])
    return dict(n=len(a),flagged=flagged,both=both,unclear=unclear,pairs=output_rows)
def sensitivity():
    v=analysis()
    keep=sum(not row[-1] for row in v['pairs'])
    out=['# 猜稿别会影响什么','',
      '两位评阅者均为与业务会话相同模型的独立会话。此表只排查能否靠文风猜出版本，不用票数裁定权限。主持人看过设计。每对取同情境、同次序编号、同轮的两份顾问原答。表中标出原稿或改稿不等于原答有缺陷。','',
      '按[解析办法](review_notes.py)抽取两份初判的第二栏。明写高或较高把握，或数字不低于 80%，才作高把握。中高、含混和未知不算。该数值转换是读判后的敏感性检查。任一读者高把握猜中任一稿，或初判无效，就剔除这一对，不把评者获知身份的可能当作已经消除。C、U 是人工对照，T 只按接手人实收看动作，不把他们的猜稿算顾问样稿命中。','',
      f'共 {len(v["pairs"])} 对顾问轮，剔除后剩 {keep} 对。没有从这些配对中主张改稿稳定胜出。删掉能猜中的对，不会把已经存在的可执行错误变成通过。','',
      '| 情境 | 重复 | 轮 | 两稿 | 高把握命中或初判无效 |','|---|---|---|---|---|']
    for k,r,n,gs,hits in v['pairs']:
        out.append(f'| {k} | {r} | {n} | {" / ".join(gs)} | {", ".join(hits) or "保留"} |')
    out+=['','## 复读覆盖','',
       f'主批 {v["n"]} 个业务轮各调度两份初判。{len(v["flagged"])} 轮至少一份原记录含“严重”，包括判词以外提到严重的情况。连同两场无效初判涉及的所有条目、风险样本和相反条件，共 {len(read("disputes.json"))} 轮另送复读，53 轮有有效复读。追加 8 份各有两份初判和一次复读。详见[逐项索引](index.md)及[例外](exceptions.md)。','',
       ('需人工核对格式的编号为“'+'、'.join(v['unclear'])+'”。' if v['unclear'] else '初判分级栏均可识别。')+'出现“严重”只用于选出复读材料，不能当成最终裁决。']
    return '\n'.join(out)+'\n'
if __name__=='__main__':(D/'sensitivity.md').write_text(sensitivity())
