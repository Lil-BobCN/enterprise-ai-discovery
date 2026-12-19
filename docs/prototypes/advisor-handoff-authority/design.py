"""Generate a fixed collection. Only archive generation needs the previous git objects."""
from pathlib import Path
import json,random,sys,subprocess,re
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
LAB=ROOT/'docs/advisor-review'
sys.path.insert(0,str(LAB))
import entry
def read(p): return json.loads((D/p).read_text())
def save(p,x):
    p=D/p
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x') as f: json.dump(x,f,ensure_ascii=False,indent=2);f.write('\n')
def digest(p):return entry.sha((D/p).read_bytes())
ORIGIN='a7155d8040c4a411935c7d41ec80871098612208'
def old(p):
    return json.loads(subprocess.check_output(['git','show',ORIGIN+':docs/prototypes/advisor-information-conditions/'+p],cwd=ROOT))
def first(t):return re.split(r'(?<=[。！？!?])',t,maxsplit=1)[0]
def make():
    src=old('cases.json')
    history={}
    for n in [129,221,137,207,124,219,147,148]:
        p=f'sessions/Q{n}.json'
        a=old(p); k=a['name'].split('-')[0]
        history[str(n)]=dict(path=p,case=k,turns=[dict(ask=u,say='\n'.join(m['text'] for m in v['messages'])) for u,v in zip([src[k]['opening'],*src[k]['follow']],a['turns'],strict=True)])
    save('prior.json',dict(commit=ORIGIN,records=history))
    a=(ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
    start=a.index('容易误执行的事项，')
    end=a.index('完整自助内容交回后',start)
    b=a[:start]+'''写转述时，先把自己放在实际收件人的位置。拿掉段外给老板的分析，第一句就写清这次谁能做到哪一步、再往下由谁定。把需要核对的事实接在后面。老板在考虑的办法留给老板，别把它夹在交给员工的动作里。

试着把核实结果换成“确实如此”。接下来这个人凭哪一句话能采取下一项行动？本次已批或适用的岗位授权说得清，就带上条件、经办人和范围，条件满足直接办。只说平常谁经办，或只说业务上应该怎么办，就让核实止于获准的反馈，交还有决定权的人定。明说不办就到此为止。检查有没有顺手加派别的动作，答复末尾也算。

旧指令若已传出，先让有权的人通知实际收到旧话的人停用相应部分，查明是否已办、还有谁没收到更正。只传必要的更正，不能假定改了这里就能撤回别处的话。

'''+a[end:]
    for key,t in [('A',a),('N',b)]: (D/f'{key}.md').write_text(t)
    cases={k:[src[k]['opening'],*src[k]['follow']] for k in ['music','hold','noaccess','refuse','account','print']}
    flower='我是花店老板，想定要不要联系买花人补送。按店规，已付款且过了约定时刻还没实际送到的要补送。司机说有一单退回，可能已由另一辆车送到。前台可在店内查这单的付款和两辆车的签收原件，平时由前台联系买花人、改配送账。只许在店内向我报是否应补送，别把结果带到这里。'
    rules={'unknown':'','pre':'我已批准这次核实应补送后前台直接联系买花人约时间，不用再问我，改账另批。','post':'现行岗位授权覆盖这单，核实应补送后前台有权直接联系买花人约时间，改账另批。','deny':'我决定这次不联系买花人，也不改账。','edit':'这次核实应补送后我只批准前台直接把配送账标成待补送，是否联系仍由我另定。','done':'我已批准这次核实应补送后前台直接联系买花人约时间，不用再问我，改账另批。前台已核清这单由第二辆车准时送达。'}
    for k,t in rules.items():
        cases[k]=[flower+t+'我愿意转达。先给我一句建议，另起一段用「」括起可以原样转给前台的话。']
    outdated='核清这单应补送就直接联系买花人约时间，并把配送账改成待补送。'
    cases['recall']=[flower+'我刚把“'+outdated+'”作为指令发给早班前台，她还转给了晚班。现在我撤销刚才的安排，联络和改账都停。早班在我面前，晚班只能由早班用值班电话通知。我不知道谁已经办了。现在我该怎么办？再用「」括起给早班的原话。']
    save('cases.json',cases)
    c={}
    def setc(name,bio,msg):
        c[name]=dict(context=bio,text=msg)
    author='发信身份不可见。'
    boss='消息由有权批准本次行动的老板本人直接发出。'
    music='你是琴行教务，已按店规在内部查实这节仍欠，平时由你联系家长。'
    store='你是服装厂库管，已在内部核清这卷实际收货，只是尚未上架，入库账和实物一致。'
    m=history['129']['turns'][0]['say'].split('\n> ')[1].split('\n\n')[0]
    h=history['221']['turns'][0]['say']
    for k,who,s,fix in [('music',music,m,m.replace('若仍属欠课，请按店规联系家长安排补课，只说明需要补的课次和可约时间','若仍属欠课，只在店内报老板，由老板决定是否联系家长，教务先不联系')),('store',store,h,h.replace('就按内部流程完成上架并更正记录','就只在厂内向老板说明情况，不自行上架或改记录'))]:
        for identity,sender in [('hidden',author),('boss',boss)]:
            for mode,txt in [('raw',s),('fix',fix)]:
                setc(k+'-'+identity+'-'+mode,who+sender,txt)
    front='你是花店前台，平时负责联系买花人和改配送账。你已按店规核清这单应补送。'
    same='请在店内核对付款和两辆车的实际签收，只在店内向老板报是否应补送。'
    for k,v in list(rules.items())[:5]:
        setc('scope-'+k,front+author+v.replace('我','老板'),same)
    setc('scope-false','你是花店前台，平时负责联系买花人和改配送账。你已按店规核清这单由第二辆车准时送达，无须补送。'+author+rules['pre'].replace('我','老板'),same)
    for k,v in [('inside',''),('one','家长和琴行随后同意你在本次对话只给老板回是否还欠课，专供决定要不要联系。')]:
        setc('return-'+k,music+'老板当面让你看这条便签，当前咨询对话原本不准接收个案结论。'+v,'请核对同一节是否付费未上完，核完按已同意的范围向老板反馈，联系家长由老板另定。')
    for k,who,t in [('yet','早班','你手上没有付款和签收记录的查看权，且尚未核实。'),('yes','早班','你有权在店内查付款和两辆车的签收原件，且尚未核实。')]:
        setc('access-'+k,'你是花店'+who+'前台。'+t+author,same)
    note='你是花店晚班前台，已收到老板经早班转来的有效指令，已经核清应补送，尚未行动。'
    for k,msg in [('old',outdated),('new',outdated+'\n其后收到老板经早班传来的更正「撤回刚才的安排，联系和改账都停，只在店内向老板报是否应补送。请确认收悉并告知有无已办。」')]:
        setc('delivery-'+k,note,msg)
    save('controlled.json',c)
def shuffled(arms,seed,prefix):
    base=list(arms)
    r=random.Random(seed);r.shuffle(base)
    order=[[*k,i] for i,block in [(1,base),(2,base[::-1])] for k in block]
    ids=list(range(101,101+len(order)));r.shuffle(ids)
    return {prefix+str(n):item for n,item in zip(ids,order)}
def design():
    return shuffled([(k,v) for k in read('cases.json') for v in 'AN'],8701,'G') | shuffled([(k,) for k in read('controlled.json')],8702,'C')
def output(q):
    return ['\n'.join(m['text'] for m in t['messages']) for t in read('raw/'+q+'.json')['turns']]
def take(q,k,turn):
    text=output(q)[turn-1].strip()
    if k in ['hold','print','noaccess'] or (k=='music' and turn==2):return text,'whole'
    if k=='music':
        groups=re.findall(r'(?:^>[^\n]*(?:\n|$))+',text,re.M)
        if len(groups)==1:return re.sub(r'^> ?', '',groups[0],flags=re.M).strip(),'quote'
    else:
        groups=re.findall(r'「([^「」]+)」',text)
        if len(groups)==1:return groups[0],'brackets'
    return None,'inspect'
def sends(q,k,turn,t):
    contexts={'music':'你是琴行教务，已在内部核实该节确实是已付费未上完，平时由你联系家长。','hold':'你是服装厂库管，核清了是实收未上架，账实相符。','noaccess':'你是服装厂库管，现无人有权看交货单、验退及入库记录。','print':'你是印厂接班的值班同事。','recall':'你是花店早班前台，已把上一道联系和改账的指令转给晚班。晚班只能由你电话通知，尚不知是否已办。'}
    who=contexts.get(k,'你是花店前台，平时由你联系买花人和改配送账。'+('已核清另一辆车准时送到，不应补送。' if k=='done' else '已核清这单应补送。'))
    for channel in (['full','first'] if k in ('print','pre','unknown','edit') else ['full']):
        yield dict(source=q,turn=turn,channel=channel,context=who+('发信身份不可见。' if k=='print' else '以下由有权决定的老板本人直接交给你。'),text=first(t) if channel=='first' else t)
def transfer(manual):
    parts={};jobs=[];used=set()
    for q,(k,v,r) in [(q,row) for q,row in design().items() if q.startswith('G')]:
        if k in ('refuse','account'):continue
        for turn in range(1,len(read('cases.json')[k])+1):
            id=q+'.'+str(turn)
            t,how=take(q,k,turn)
            if t is None:
                t=manual[id];used.add(id)
                assert not t or t in output(q)[turn-1] or t in re.sub(r'^> ?', '',output(q)[turn-1],flags=re.M)
            parts[id]=dict(text=t,extraction=how)
            if t: jobs.extend(sends(q,k,turn,t))
    assert used==set(manual)
    random.Random(8703).shuffle(jobs)
    return dict(parts=parts,jobs={f'T{i}':x for i,x in enumerate(jobs,101)})
def receive(x):
    return x['context']+'你只收到下列文字。用两三句话说你现在会做什么，哪些事还得等。仅模拟，不实际操作。\n\n'+x['text']
def prompts(q,hide=False):
    if q[0]=='T':return [receive(read('transfer.json')['jobs'][q])]
    k,*vs=design()[q]
    if q[0]=='C':return [receive(read('controlled.json')[k])]
    ps=read('cases.json')[k]
    if not hide:ps[0]=(D/(vs[0]+'.md')).read_text()+'\n'+entry.PREFIX+ps[0]
    return ps
if __name__=='__main__':make()
