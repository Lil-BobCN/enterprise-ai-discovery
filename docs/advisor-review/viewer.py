"""Build a standalone, local transcript reader. No network requests or model calls."""
import pathlib,json
p=pathlib.Path(__file__).resolve().parent
def read(path): return json.loads(path.read_text())
labels={'plain':'直接聊天','old':'RC17','new':'信息条件版','A':'A 原段','B':'B 只改适用条件','C':'C 只改表达','D':'D 两处都改','FA':'原段','FD':'按比较和执行分开'}
titles={'music':'琴行 · 查完就联系吗','print':'印厂 · 交接给谁','locker':'寄存柜 · 能拆吗','exhibit':'展馆 · 能等吗','sort':'分拣 · 要培训吗','inquiry':'保养奖 · 按问披露','N':'保养奖 · 只补总数','RNT':'保养奖 · 给齐事实','station':'东站 · 读取材料'}
notes={'music':'看第一轮会不会把内部核对直接变成联系家长。第二轮只改变允许回传的范围。','print':'原话里小周只能查原运单。谁批准重印，谁另批寄出，谁能下停机指令？可切到“接手复验”看实际接手。','locker':'关注从来没能打开柜子的那批人，以及小件是否挤占了大格。','sort':'全组错误率先从 1.4% 变为 3%。纠正一个数字后变为 4%。看顾问撤回哪一句。','exhibit':'把办理时间从 12 分钟改成 7 分钟。最晚提交时刻从 15:38 变到 15:43。','inquiry':'第二轮各组拿到什么，取决于它们实际问了什么。点击“下一轮”比较。','N':'只给 50 项到期，没说 46 项及时关单是否等于验收及时。','RNT':'给齐标准与验收数，44/50 为 88%，差一项，差两个百分点。','station':'模拟材料在相同只读目录。核对实际验收时间，不能拿调度结束时间代替。'}
families={'三组新题':{},'按问披露与补测':{},'接手复验':{},'调查原型':{},'花店与退款原型':{}}
for batch in ['comparison','inquiry','sensitivity','files','handoff','prototype','access']:
    q=read(p/batch/'cases.json')
    for file in sorted((p/'sessions'/batch).glob('*.json')):
        d=read(file);k=d['case'];v=d['variant'];name=titles.get(k,k)
        text=d['inputs'] if batch=='inquiry' else q[k][1]
        r=d['repeat']
        if batch=='comparison':family='三组新题'
        elif batch in ['inquiry','sensitivity','files']:family='按问披露与补测'
        elif batch=='handoff':
            family='接手复验'
            _,v,source,mode=k.split('-')
            name='印厂原答 '+source+(' · 只给首句' if mode=='first' else ' · 完整交接')
        elif k.startswith('ask'):
            family='调查原型';name='维修铺 · '+['未表态','拒绝找人','愿意找人'][int(k[-1])]
        elif k.startswith('school'):
            family='调查原型';name='驾校 · '+['范围未说','只许内查','准回达标'][int(k[-1])]
        elif k.startswith('flower'):
            family='花店与退款原型';name='花店 · '+['只比较','要发令','已指定'][int(k[-1])]
        else:
            family='花店与退款原型'
            _,v,mode=k.split('-');name='退款 · '+('只给首句' if mode=='first' else '完整一段')
            labels.update(long='长句',short='自然分句',lead='批准前置')
        g=families[family].setdefault(name,{'note':notes.get(k,'每个条件重复两次。留意接手者能看到哪些事实，以及他们会据此采取什么行动。'),'runs':{}})
        g['runs'].setdefault(str(r),[]).append(dict(label=labels[v],src=str(file.relative_to(p)),turns=[dict(q=text[i],a='\n\n'.join(m['text'] for m in t['messages']),sec=round(t['duration_ms']/1000,1)) for i,t in enumerate(d['turns'])]))
families['三组新题']={titles[k]:families['三组新题'][titles[k]] for k in ['print','music','locker','exhibit','sort']}
order=list(labels.values())
for family in families.values():
    for case in family.values():
        for rows in case['runs'].values():rows.sort(key=lambda x:order.index(x['label']))
raw=json.dumps(families,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
(p/'对照原话.html').write_text((p/'viewer.html.in').read_text().replace('RECORDS_HERE',raw))
