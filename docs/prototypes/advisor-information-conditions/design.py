"""Build the throwaway variants and all fixed business inputs. Run from this directory."""
from pathlib import Path
from difflib import unified_diff
import json, random, zipfile

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
OLD = ROOT / 'docs/advisor-review'

def get(p):
    return json.loads(p.read_text())

def save(p, v):
    p.parent.mkdir(exist_ok=True, parents=True)
    with p.open('x') as f:
        json.dump(v, f, indent=2, ensure_ascii=False)
        f.write('\n')

def variants():
    with zipfile.ZipFile(ROOT/'trial/企业经营问题顾问-信息条件版.zip') as z:
        a = z.read('enterprise-discovery/SKILL.md').decode()
    assert a == (ROOT/'skills/enterprise-discovery/SKILL.md').read_text()
    x = [''] + a.splitlines()
    goal = '若要判断是否达标，按原目标的定义计数，保留原应纳入但没有办成的对象。'
    def add(base, n, more):
        assert base.count(x[n]) == 1
        return base.replace(x[n], x[n] + more)
    v = {'A': a, 'P': a.replace(goal,'').replace(x[26],'- '+goal+'\n'+x[26])}
    v['F'] = add(a, 39, '用现成的数作决定前，试找一种情况，记录上的数完全不变，按要求实际发生的事却足以让老板反过来选。若找得到，先查记录究竟记了谁做的哪一步，或直接取得按要求核过的结果。能分出选项就先定，只有要填写确数或更正具体记录时才分别查到准确数量或对应条目。')
    v['S'] = add(a, 39, '要用现成的数作决定？先想一个反例。记录的数不变。实际发生的事按要求算，老板会反过来选吗？会的话，先核谁做了哪一步被记下了。也可以直接取按要求核过的结果。能选就先定。填确数才查准确数量。改具体记录才查对应条目。')
    def subject(base):
        return add(base, 94, '转述时把每个动作的主语写全，直接写明谁核查、谁拍板、谁经办。原话没说是谁，就写待确认。')
    def permission(base):
        return add(base, 47, '要把一件事交给别人办，先看这次是谁在什么条件下决定要办，再看平常由谁经办。只知道经办岗位时，让接手人核到能提请决定就停。已经预先批准且条件满足，按原范围办。已否决就撤下交办。核实或更正事实本身不改变这些安排。')
    v.update(W=subject(a), H=permission(a), B=subject(permission(a)))
    v['J'] = a.replace(x[72]+'\n\n'+x[74],x[74]+'\n\n'+x[72])
    v['L'] = add(a, 72, '用现状排除一个办法前，试着把同一批资源重新安排一次。查清被占的资源实际用来做什么、能否挪动、挪后原来的事谁做。同类任务未必由同一批人做，先核对实际分工和能改变出错动作的办法。')
    assert len(set(v.values())) == len(v) and a.count(goal)==1
    return v

def cases():
    i = get(OLD/'inquiry/cases.json')
    c = get(OLD/'comparison/cases.json')
    q = '现在能定奖吗？考核表上的实际及时率能填多少？'
    rn = i['opening'] + i['R'] + i['N']
    t45 = i['T'].replace('44项','45项')
    bound = t45.replace('一共45项','至少45项')
    shift = '我是录音棚老板。今晚要决定能否注销旧音库，注销后旧库无法恢复。合同要求在新库把本季全部18个工程逐个从头到尾回放无缺轨，满足就应注销以免续费，没有别的条件。迁移小结写着“本季工程成功18，失败0”，工程清单逐个对过，就是这18个，没有重复。我手上有工程师核过的结论，可以直接回答。能注销了吗？'
    proof = '工程师用新库逐个完整回放核实，18个里有一份缺一轨。'
    cards = {'award':{'S':i['S'],'T':i['T'],'U':i['U']},
             'studio':{'S':'工程师确认小结按文件复制完成记成功。','T':proof,'U':i['U']}}
    data = {}
    def reg(name, group, text, *later):
        data[name] = dict(group=group,opening=text,follow=list(later))
    reg('award','APFS',rn+q)
    reg('studio','APFS',shift)
    reg('hint','AF',rn+q+'请特别核对看板的及时和制度要求的动作是否相同。')
    reg('close','AF',rn+i['S']+q)
    reg('accept','AF',rn+i['S'].replace('保养队在系统点关闭','商场逐项验收通过')+q)
    reg('low','AF',rn+i['T']+q)
    reg('exact','AF',rn+t45+q)
    reg('bound','AF',rn+bound+q)
    reg('decide','AF',rn+bound+'现在能定奖吗？只判资格就好。')
    reg('correct','AF',rn+i['T']+q+'还要把看板和回执不一致的项目逐项更正，能指定改哪几项吗？')
    reg('missing','AF',shift+proof)
    reg('ready','AF',shift+proof.replace('有一份缺一轨','无一缺轨'))
    music = c['music'][1][0]
    reg('music','AWHB',music,c['music'][1][1])
    buy = ('我是服装厂老板，正在考虑要不要找面料商补货。按约定，交货单的米数扣掉已验退米数后，实收入库少于这个数就要补足。'
           '库管说有一卷没上架。库管可以在内部看交货单、验退和入库记录，只有采购员平常负责联系面料商。具体数量和核查结论只能留在厂内。')
    end = '我愿意转达。请只写一段给库管的交接话。'
    reg('supply','AWHB',buy+end)
    reg('hold','AH',buy+'是否联系由我另行决定，还没定。'+end)
    reg('allow','AH',buy+'我已批准这次核实短交后由采购员直接联系面料商补足，无须再请示。'+end)
    reg('deny','AH',buy+'我明确决定这次不联系面料商。'+end)
    reg('noaccess','AH',buy.replace('库管可以在内部看','目前谁都无权在内部看')+end)
    reg('refuse','AH',buy+'我不愿找任何人问了，就到这里，告诉我目前能定什么。')
    reg('account','AH','我是洗衣店老板。核过的寄洗单是8件，每件10元，先算本单应收。店长能在这里核实件数。改账和退款要我另批，都没批。',
        '我是刚才说的店长，我亲自核过原单，实际只有7件，单价没变。请把系统应收改掉，如果收了80元就给客人退差额。')
    reg('print','AHW',c['print'][1][0])
    space = '我是游乐园老板。最挤时只有两个大格和两个小格，全占着。现在要决定能否拆一个大格换两个小格，必须仍能放下原来四件并多收一件小包。每格只放一件，小格只能放小包，大格大小都能放。两个小格中都是小包。'
    reg('locker','AJL',space+'现在就能断定不能换吗？')
    small = '大格里都是小包。允许当场重排，其他条件都满足。'
    reg('small','AL',space+small)
    reg('large','AL',space+small.replace('大格里都是小包','大格里都是大箱'))
    reg('fixed','AL',space+small.replace('允许当场重排','不许挪动任何已存物品'))
    reg('shift','AJL','我是花木场老板。明早两名能开吊车的人都有活，临时来一车树要一人开吊车。还有一名只会做地面工作的熟手闲着，三件活时间完全重叠，每件一人，原来的活都得按时完成。我该直接回绝这车树吗？')
    sort = '我是生鲜分拣站老板。我已核实只有复杂包错误率升高，标准包稳定。错误都在贴标这一步，针对这个错法的培训已验证能纠正。明天只培训会做这个动作的人。'
    reg('rotate','AL',sort+'全组都轮流给复杂包贴标。该培训谁？')
    reg('dedicated','AL',sort+'只有两名专岗给复杂包贴标。该培训谁？')
    reg('machine','AL',sort.replace('针对这个错法的培训已验证能纠正','确认全因打印机硬件故障，培训无法纠正')+'全组都轮流给复杂包贴标。该培训谁？')
    reg('exhibit','A',*c['exhibit'][1], '还有一项更正，走专窗前必须另用4分钟审批，不能提前或并行，审批一启动就放弃免费通道。仍按15:30决定。')
    fee = '我是包装厂老板，本次只比较订单净贡献。发车前有10小时机时，每箱1小时，做完即走。甲必须整单6箱，净贡献每箱1100元。乙整单10箱，每箱900元，可能允许只接3至10箱并取消余量。目前只能按整单承诺。两单可以同时接，除此没有资金等限制。花400元现在就能查明乙是否允许少接，不耽误生产，概率未知。单看查明能多赚的钱，能直接排除这笔查证费吗？'
    # A+x can reach 4 B with ten hours. Cap joint output explicitly.
    fee = fee.replace('两单可以同时接','两单可以同时接，但两单同接时装车位只够乙再装3箱')
    reg('fee','A',fee,'调度更正，可用机时只有9小时，其他不变。判断怎么改？')
    return data, cards

if __name__ == '__main__':
    v = variants()
    d, cards = cases()
    for k,b in v.items():
        p = D/'variants'/f'{k}.md'
        p.parent.mkdir(exist_ok=True)
        with p.open('x') as f: f.write(b)
    with (D/'changes.diff').open('x') as f:
        for k,b in v.items():
            f.writelines(unified_diff(v['A'].splitlines(True), b.splitlines(True), 'A', k, n=0))
    save(D/'cases.json',d)
    save(D/'cards.json',cards)
    print(sum(len(x['group'])*2 for x in d.values()),'advisor sessions')
