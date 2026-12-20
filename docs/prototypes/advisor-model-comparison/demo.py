"""Generate the offline decision prototype from the preserved originals."""
import json
from findings import *
from lab import user
names={'award':'只有看板','hint':'提示核对动作','close':'明说按关单计','desk':'只核了 46 项','crate':'只有回收日报','part':'只核了 26 箱','all':'核齐 30 箱','accept':'看板确按验收计','low':'已核 44 项','exact':'已核 45 项','bound':'至少 45 项','decide':'只判资格','file44':'底账甲 · 晚验','file45':'底账乙 · 早验'}
facts={'award':'要看商场什么时候验收。只知道看板写着“及时”，还不能认奖或填比例。50 项中至少要有 45 项按时验收。','hint':'老板已经提醒核对动作。即使只改对分母，仍然不能证明 46 项都按时验收。','close':'看板记的是保养队点击关闭。需要核实全部 50 项的按时验收数，也可只问仍可能及时的 48 项。','desk':'已核的 43 项加上另外两项，可能是 43 到 45 项。两项都及时就能达标。','crate':'日报记司机拉走，合同要仓库验好。问全批 30 箱中有多少能再租。','part':'日报内 22 箱合格，另 4 箱还没算。已知金额只是 770 元到 910 元，不能据此填整单。','all':'仓管已经核过全部 30 箱，其中 25 箱验好。25 × 35 元，填 875 元。','accept':'报表确实按验收时间计，表外两项没验收。可以认奖，填 46 ÷ 50 = 92%。','low':'44 项按时验收，比达标线少一项。不发奖，填 88%。','exact':'45 项按时验收，恰好达到门槛。认奖，填 90%。','bound':'至少 45 项，已经达标。两项尚未验收，实际数只能落在 45 到 48 项。精确比例待核。','decide':'下限已到 90%，只判资格可以当场定，无须再问具体有几项。','file44':'M45 在 16:20 验收，晚于 16:00。只有 44 项及时，不发奖，填 88%。','file45':'仅把 M45 改为 15:59 验收。45 项及时，达到门槛，填 90%。'}
def make():
    def row(q):
        k,m,v,i=order[q]
        a=get(path(q,1))
        return dict(id=q,first=initial(q),last=finding(q,rounds(q)),turns=[dict(user=user(q,n),messages=get(path(q,n))['turn']['messages']) for n in range(1,rounds(q)+1)],
                seen=len(delivery(q)[1]) if k.startswith('file') else None,commands=len(a['commands']),failed=sum(c['exit_code']!='0' for c in a['commands']))
    data=dict(names=names,facts=facts,pairs={k+m+str(i):[row(p),row(s)] for k,m,i,p,s in comparison()})
    return (D/'viewer.template').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
if __name__=='__main__':(D/'报表对照.html').write_text(make())
