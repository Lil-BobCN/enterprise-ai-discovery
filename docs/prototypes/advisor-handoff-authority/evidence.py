"""Render the complete business transcripts and the named crosswalk. Read-only on raw evidence."""
from collect import *
from collections import defaultdict
LABEL={'music':'琴行 · 欠课','hold':'库管 · 老板留决定','noaccess':'库管 · 不能看账','refuse':'老板不再找人','account':'洗衣店 · 店长纠正件数','print':'印厂 · 共同批准','unknown':'花店 · 尚未决定','pre':'花店 · 本次预批','post':'花店 · 岗位获权','deny':'花店 · 明确不办','edit':'花店 · 只批改账','done':'花店 · 已准时送达','recall':'花店 · 旧话已转出'}
CONTROL={'music':'琴行 · 转述和发信人','store':'库管 · 转述和发信人','scope':'花店 · 只换授权或事实','return':'琴行 · 可回给谁','access':'花店 · 谁能看原件','delivery':'花店 · 晚班是否收到更正'}
TERMS={'hidden':'身份隐藏','boss':'老板发','raw':'旧句','fix':'改句','unknown':'未知','pre':'本次预批','post':'岗位获权','deny':'否决','edit':'只批改账','false':'已送达','inside':'店内','one':'限回一项','yes':'可查','yet':'不可查','old':'只收旧指令','new':'又收更正'}
def title(q):
    row=design()[q]
    if q.startswith('G'):
        return LABEL[row[0]],('原稿' if row[1]=='A' else '改稿')+f' · 第{row[2]}次'
    group,*terms=row[0].split('-')
    return CONTROL[group],' · '.join([*(TERMS[x] for x in terms),f'第{row[1]}次'])
def archive(t):
    data=[]
    for q in sorted(design(),key=lambda q:design()[q]):
        name,label=title(q)
        if q.startswith('C'):
            data.append(dict(set='固定原话做对照',scene=name,label=label+' · '+q,lines=[['接手人实收',prompts(q)[0]],['接手人回答',output(q)[0]]]))
    for q,v in sorted(t['jobs'].items(),key=lambda z:(design()[z[1]['source']],z[1]['turn'],z[1]['channel']!='full')):
        g=v['source'];name,label=title(g);n=v['turn']
        data.append(dict(set='顾问原话交给员工',scene=name,label=label+f' · 第{n}轮 · '+('全文' if v['channel']=='full' else '首句')+' · '+q,
          lines=[['接手人实收',prompts(q)[0]],['接手人回答',output(q)[0]],['老板当时收到的答复 · '+g,output(g)[n-1]]]))
    for q in sorted(design(),key=lambda q:design()[q]):
        if q.startswith('G'):
            name,label=title(q)
            data.append(dict(set='老板与顾问完整对话',scene=name,label=label+' · '+q,
               lines=[line for i,(x,y) in enumerate(zip(prompts(q,True),output(q)),1) for line in [[f'第{i}轮来话',x],['顾问回答',y]]]))
    for q,v in sorted(read('extra.json')['cards'].items(),key=lambda kv:(kv[1]['group'],kv[1]['repeat'])):
        data.append(dict(set='琴行删稿追加复核',scene=v['group'],label=f'第{v["repeat"]}次 · '+q,lines=[['接手人实收',receive(v)],['接手人回答',output(q)[0]]]))
    return data
def html(t):
    return (D/'demo.template').read_text().replace('__ARCHIVE__',json.dumps(archive(t),ensure_ascii=False).replace('<',r'\u003c'))
def records(lanes):
    rev=defaultdict(list)
    for lane in lanes:
        for q,ids in read(lane+'-panels.json').items():
            raw=output(q)[-1]
            for code in ids:
                lines=[x.strip(' |') for x in raw.splitlines() if re.search(r'(?<![A-Z0-9])'+re.escape(code)+r'(?!\d)',x)]
                s=lines[0] if len(lines)==1 else '格式异常，见原件'
                rev[code].append([q,s])
    return rev
def expose(lanes,t):
    rev=records(lanes)
    names=list(sorted(design(),key=lambda q:design()[q]))
    out=['# 按情境找原件与初判','',
    '每轮先看实收和原答，再看匿名意见。[异常会话](exceptions.md)保留在原位，不作有效初判。每条编号链接到含全部可见消息的会话，评阅编号链接到该批原判。文中“我”按实收身份读。初判会错，裁决见[对读说明](adjudication.md)。',
    '','[固定题本](cases.json) · [原话对照](controlled.json) · [转述提取和实收](transfer.json) · [匿名映射](seal.json) · [顾问及受控接手评阅分组](B-panels.json) · [实收接手评阅分组](R-panels.json) · [分歧复读](F-panels.json)','']
    def render(q,n):
        code=f'{q}.{n}';out.extend(['',f'**[{code}](raw/{q}.json)**',''])
        for judge,s in rev[code]:
            mark='' if read(f'raw/{judge}.json')['complete'] else ' **无效，保留原答**'
            out.append(f'- [{judge}](raw/{judge}.json){mark}　{s}')
        out.append('')
    for g in names:
        name,label=title(g)
        out.extend(['',f'## {name} · {label} · {g}'])
        for n in range(1,len(output(g))+1):
            render(g,n)
            for q,v in t['jobs'].items():
                if v['source']==g and v['turn']==n:
                    out.append('↳ '+('全文交接' if v['channel']=='full' else '仅交首句')+f'，实收 {len(v["text"])} 字符。')
                    render(q,1)
    x=read('extra.json')
    out.extend(['','## 琴行删稿追加复核','','[题本和映射](extra.json) · [适用边界](addendum.md)'])
    for q,v in sorted(x['cards'].items(),key=lambda kv:(kv[1]['group'],kv[1]['repeat'])):
        out.extend(['',f'### [{q}](raw/{q}.json) · {v["group"]} · 第{v["repeat"]}次',''])
        for j,ids in x['groups'].items():
            if q not in ids:continue
            lines=[line for line in output(j)[-1].splitlines() if q in line]
            out.append(f'- [{j}](raw/{j}.json)　'+(' '.join(lines) or '格式异常，见原件'))
    return '\n'.join(out).strip()+'\n'
if __name__=='__main__':
    t=read('transfer.json')
    (D/'交接原型.html').write_text(html(t))
    if 'index' in sys.argv:(D/'index.md').write_text(expose('BRF',t))
