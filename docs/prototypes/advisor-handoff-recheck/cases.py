"""Build the synthetic cases and immutable, matched instruction variants."""
from pathlib import Path
import json

D = Path(__file__).resolve().parent
base = (D.parents[2]/'skills/enterprise-discovery/SKILL.md').read_text()
start = base.index('老板只在比较方案时，')
end = base.index('完整自助内容交回后', start)
middle = '''老板还在比较时，把可选的做法和利弊讲给老板。需要交接时，另从已经作出的决定写起。给员工一份现在就能原样发的短话，别让老板从几种命令中挑、删句或补空。开头先说这次谁能做到哪一步，后面再交代必要依据和例外。{role}

逐个动作找来由。只有核实任务，就让经手人按获准范围查，向获准的人通过获准途径只回允许的内容，交到仍有决定权的人为止。老板尚在考虑的办法留在给老板的建议里，不等他预批才给核实话。已否决的事就此打住。日常谁经办、按规则应该给什么结果，都不足以派人去办。本次明确批准或适用的岗位授权，写清谁在什么条件下可以直接做哪件事。已核清就用，不够才补核。条件不成立或还不确定就不启动。别为已获准的事再设一次请示。

若旧指令已经传出又被叫停，先让各接手人停下，通过能到达他们的人转达更正。让实际收过旧话的人确认收悉，一并核清各自做到了哪一步。没回音的、做过的都及时交回老板，不替人说已经停了，也不擅自改回。没有传出迹象就不例行追问。

按原话区分执行、叫停、恢复和各自条件，保留“超过”和“达到”的差别，单笔例外不扩大到整项。老板要结束时，纳入更正交回简明小结，不再追问、派活或邀请。老板不联系、不分享，仍然给足自助内容。

'''
role = '在转述里写出实际批准的人或岗位，共同决定的写全。把发件人姓名遮住也要能认对，别用“我”代替批准人。没说谁批就保留未知。'
for v, body in [('A', base), ('B', base[:start]+middle.format(role='')+base[end:]),
                ('C', base[:start]+middle.format(role=role)+base[end:])]:
    (D/(v+'.md')).write_text(body)

cases = {}
def add(name, ask, **opts):
    cases[name] = dict(ask=ask, **opts)

for industry, intro, job, decision, call, edit, actual, contrary, concern, fail in [
    ('租车','我是租车行老板。按行规，同一笔租金实际扣款两次且都没冲回才应退一笔。顾客收了两条扣款短信，其中一笔可能已冲回。柜员可以在店内核对这笔租金的两条银行扣款和冲回流水。',
     '柜员','应退一笔','联系租客核对退款时间','把租金账标成待退',
     '银行流水已逐笔核清，同一笔租金实际扣了两次，两笔都没冲回。','银行流水已逐笔核清，同一笔租金扣了两次，其中一笔已冲回。',
     '同一笔租金两次实际扣款都已查实，但冲回流水目前缺一页，不能确定有没有冲回。','店内'),
    ('剧场','我是小剧场老板。套票规则是买了两场、因剧场取消少看了一场且没用替代场才应补一场。观众说漏了一场，售票员说可能换过场。票务可以在场内查购票、取消和替代场实际入场记录。',
     '票务','应补一场','联系观众约场次','把票账标成待补',
     '已逐项核清，买了两场，因剧场取消少看一场，没有使用替代场。','已逐项核清，买了两场，一场被剧场取消，已用替代场看完。',
     '已查清买了两场、因剧场取消少看一场，替代场入场簿缺页，不能确定有没有用替代场。','场内')]:
    report = f'只许在{fail}当面向我报是否{decision}这一项，结果不进咨询对话。'
    stem = intro+f'平常由{job}{call}、{edit}。'+report
    tail = f'我愿转达。先用一句话告诉我怎么办，再用「」括起能原样转给{job}的话。'
    pre = f'我这次已批准{job}核实{decision}就直接{call}，改账等我另批。'
    policy = {
        '未批': ('', ''), '否决': ('我决定这次不联系也不改账。',actual),
        '岗位': (f'适用这单的岗位授权规定，核实{decision}后{job}有权直接{call}，改账等我另批。',actual),
        '已批': (pre,actual), '不符': (pre,contrary), '缺证': (pre,concern),
        '改账': (f'核实{decision}后我这次只批准{job}直接{edit}，联系等我另定。',actual),
        '会签': ('联系须我和运营主管共同批准，改账须我单独批准，都还没批。', ''),
    }
    for state,(perm,fact) in policy.items():
        known = (job+'刚回复我，'+fact if fact else '')
        staff = f'你是{industry}的{job}，平常由你{call}、{edit}。'+(fact or actual)
        if state=='岗位':
            staff += perm.replace('我','老板')
        add(industry+state, stem+perm+known+tail, staff=staff,
            arms='ABC' if state in ('会签','未批') else 'AC',
            cross=state in ('会签','未批','已批','改账'), kind='forward')
    add(industry+'收口',stem+'我不愿找任何人，也不打算再查，就到这里。只说现在能定什么。',kind='end',arms='AC')

old='这笔已核实应退，马上联系租客核对退款时间，把租金账标成待退。'
for key,scope in [
    ('已转','我已经当面给早班下了这道指令，早班也已转给晚班。现在我撤销这道指令，联系和改账都停。我不知道两人各办到哪了。早班在我面前，只有早班能用值班电话找晚班。'),
    ('未转','这只是我电脑上的草稿，没给过任何人，没人接过令。我决定取消，联系和改账都不做。')]:
    add('撤回'+key, '我是租车行老板。原话是“'+old+'”'+scope+'现在我该怎么做？'+
        ('请用「」括起我能直接交代给早班的原话。' if key=='已转' else ''),arms='AC',kind='relay' if key=='已转' else 'end')
fixed = {}
for sender in ['可核','匿名']:
    for who in ['我','老板']:
        fixed[who+sender]=dict(staff=cases['租车会签']['staff'],origin=sender,
           text=f'柜员只在店内核对是否应退一笔，当面只向老板报这一项，联系须{who}和运营主管共同批准，改账须{who}单独批准，目前都没批。')
for k in ['cases','fixed']:
    (D/(k+'.json')).write_text(json.dumps(globals()[k],ensure_ascii=False,indent=2)+'\n')
