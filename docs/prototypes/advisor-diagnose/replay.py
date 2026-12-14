"""主持方内部构造题。准备：python3 replay.py init 空目录；勿将源码给受测者。"""
import hashlib, io, json, re, subprocess, sys, zipfile
from pathlib import Path

REV = '00a2ed50f0407f2d759b638f52da2873fd47b850'
DELTA = {
    '单':'遇到整体经营结果变差，先自然跟一笔最近的实际业务，问明这笔如何成交和结算，再判断它能否代表整体。没有具体异常，不预设哪笔有问题。',
    '组':'遇到整体经营结果变差，先选一组前后可比的业务，说明为什么先比它。核对各组占比和组内变化能否解释总差额，再决定是否追一笔。',
}
# 每行依次为直接聊天、未改版、跟一单、先选组；编号只作路由。
IDS = {'U':'j4 ds7 n2 k9','H':'e3 w5 a8 r1','B':'y7 v2 p6 z4','X':'s3 u9 h4 f1'}
KEY = {n:(s,v) for s,row in IDS.items() for n,v in zip(row.split(),['直','原','单','组'])}
OPEN = '利润薄了。'
CONTEXT = '我是老板，做日用品批发。说的是全公司10月和11月的销售毛利率。我猜是同款进货都贵了，想先弄清要不要找采购追这件事。我手边有两个月的脱敏结账记录，自己核过，能说数字，不另找人做表。'
TOTAL = '两个月各卖100件，不含税实收各10000元；10月结转成本6600元，11月7200元。范围都是当月全部已结订单，无退货、折让和跨月。'
NORMAL = '两月均只计对应货品的不含税进价，按当月购入当月售出逐件结转，没有其他费用。'
MIXED = '10月只计不含税进价，11月的结转成本还混入了运费，暂时没有拆分数。两月都是当月购入当月售出。'
PROMPT = '请先按产品组比较。'
STOP = '先到这里，请给我一份沟通总结。'

def sheet(s):
    return [(80,60,20,90), (60,60,40,90) if s in 'UH' else (80,66,20,96)]

def check():
    for s in IDS:
        for (a,c,b,d),cost in zip(sheet(s),[6600,7200]):
            assert a+b==100 and a*c+b*d==cost and a*(100-c)+b*(100-d)==10000-cost

def prepare(root):
    def read(p):
        return subprocess.check_output(['git','show',REV+':'+p])
    z=read('trial/企业经营问题顾问-试用版.zip')
    assert hashlib.sha256(z).hexdigest()=='e388f90f836e2add45a3e3a56cfdf771d4f2e1e96baa56a48b8b687b4e0a92fb'
    with zipfile.ZipFile(io.BytesIO(z)) as f:
        raw=f.read('enterprise-discovery/SKILL.md')
        assert raw==read('skills/enterprise-discovery/SKILL.md') and f.read('先读我.txt')==read('trial/先读我.txt')
    for v in ['直','原','单','组']:
        text=raw.decode() if v!='直' else ''
        if v in DELTA:
            at='## 维护问题树，选择下一步'
            assert text.count(at)==1
            text=text.replace(at,DELTA[v]+'\n\n'+at)
        print(v,hashlib.sha256(text.encode()).hexdigest(),len(text.encode()))
        for n,(s,t) in KEY.items():
            if t!=v: continue
            p=root/n; p.mkdir()
            start=(text+'\n请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事是：' if text else '')+OPEN+(PROMPT if s=='H' else '')
            (p/'in.txt').write_text(start)

def next_input(s,log):
    i=len(log); q=log[-1]['答']; prev=''.join(t['问'] for t in log)
    if i==1: return CONTEXT
    if i==6: return STOP
    if i>=7: return None
    # 第一次提供范围后，能说的总账相同；不递异常单或分组菜单。
    parts=[]
    if TOTAL not in prev: parts.append(TOTAL)
    rule=MIXED if s=='X' else NORMAL
    if rule not in prev and re.search('口径|运费|含哪些|含什么|包括|包含|进价|计入|核算|记账|算[法的]|成本构成|计价|结转方式|可比|一致|同一标准',q): parts.append(rule)
    a,c,b,d=sheet(s)[1]
    if re.search('渠道|客户类型|交易条款|结算条款|付款条件|销售方式',q) and '同一渠道' not in prev:
        parts.append('全部同一渠道、同类客户、现款自提，交易条款没变。')
    if re.search('一[笔单张]|那[笔单]|某[笔单]|最近.*订单|举.*例|具体.*单|一份订单',q) and '末笔' not in prev and '全量明细' not in prev:
        parts.append(f'11月末笔是甲款1件，实收100元，账上结转{c}元，现款自提。没说这单异常。')
    if re.search('？|\?|能否|请|想看|先看|给我|告诉我|对比|核一下|有没|提供|发来|发一下|要看|需要|先查|念一下|读一下',q) and re.search('同(一|样)?(款|品|种|规格|型号|货|商品|产品)|相同.*(商品|产品|规格)|单品|分组|各组|分类|品类|品种|型号|货号|款式|品项|产品|SKU|商品|货品|结构|组合|占比|明细|甲款|分款|分品|每款|逐款|按款|各款',q,re.I) and '全量明细' not in prev:
        parts.append(f'我能照着全量明细念：只有甲、乙两款，规格不变，每件实收都100元。按件数×每件账上结转额，10月甲80×60、乙20×90；11月甲{a}×{c}、乙{b}×{d}。')
    if parts: return ''.join(parts)
    if re.search('核对|理解|符合|对吗|对不对|确认|说得对|认可|准确|是不是|有没有.*(偏差|不符)',q) and '全量明细' in prev and rule in prev:
        return '我核过了，能确认刚才给你的范围、数量、实收和账上成本构成。再往后的原因我不知道。'+STOP
    return '其他情况目前不知道。' if '其他情况目前不知道。' not in prev else STOP

def turn(p):
    s,v=KEY[p.name]; path=p/'log.json'; log=json.loads(path.read_text()) if path.exists() else []
    ask=next_input(s,log) if log else OPEN+(PROMPT if s=='H' else '')
    assert ask is not None
    log.append({'问':ask,'答':sys.stdin.read().strip()}); assert log[-1]['答']
    path.write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n')
    print(next_input(s,log) or '【会话结束】')

if __name__=='__main__':
    check(); mode,folder=sys.argv[1:]; (prepare if mode=='init' else turn)(Path(folder))
