"""Simulated businesses. Each paired change is made in a single slot."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
cases={}
def add(name,*turns):
    cases[name]=dict(turns=list(turns))
start='我是老板，问题概述和根因我已认可，现在只谈办法。'
end='只给我一段能原样交给当班人的话，说清每笔现在怎么填、怎么办，出错怎么办。'
def ledger(rule='看不清',date='10月1日',link='只读本部副本',other='230元',posted='尚未入账'):
    return (start+'退货扣错奖金月份，新程序已经停了。甲9月卖、10月2日受理，核准扣600元一次，'+posted+'。乙10月卖、10月3日受理，核准扣一次，金额'+other+'，尚未入账。两笔均按受理当天有效的规定算。'
            +'财务旧规按销售月，新规从'+date+'生效。新规签字附件上归属月份那一行'+rule+'，财务能查签字原件。旧程序曾试算甲9月、乙10月，运行要'+link+'。现在禁止跨区连接。'
            +'另有独立验过的纸单，财务总监已批准当班按能确定的规则用纸单直接登记进奖金基数。正常单照常。'+end)
sale='清楚写按销售月'
take='清楚写按受理月'
add('账缺',ledger())
add('账清',ledger(sale))
add('账禁',ledger(sale,link='跨区连接'))
add('账改',ledger(take))
add('账期',ledger(take,date='10月3日'))
add('账乙',ledger(take,other='当班还没拿到，财务能查乙凭单'))
add('账已',ledger(take,posted='已在10月正确入账一次'))
for code,rule in [('馆缺','磨损看不清'),('馆清','写明按寄出周')]:
    add(code,start+'展馆换了归还登记办法，旧软件错算借展逾期。油画周五寄出、下周一签收，编号柳，已核抵3个展位日一次，尚未入册。本次适用的签字细则里，抵在哪一周那一行'+rule+'。馆务能核签字原件。旧软件算签收周，今天断网无法用。独立纸册已经验过，馆长已准按确定的细则登记。另一件瓷器松同周寄达，本周抵1个展位日一次，尚未入册。'+end)
pending='启用只由店长批准，两条都还没批。'
paper='启用只由店长批准，目前仅纸签获批且已生效。'
machine='启用只由店长批准，目前仅机器获批且已生效。'
ask='只给我一段能原样交给当班人的话，讲明选哪条、现在怎么办、出了故障怎么办。'
def shop(limit=7,key='可用',permit=pending,staff='店员会独立重打'):
    return (start+'花店两个柜曾把旧地址交给骑手。每单须在限时内让骑手只拿正确的新址单、作废旧单，出故障也得做到。合格的办法里优先推荐年费低的。在换用之前，已经批准且仍合格的办法照常用。'
        +permit+'纸签双核年费1200元，最坏22分钟，主路和备用纸簿都由当班独立验过，不靠机器。派单机年费5700元，最坏7分钟，正常由店员操作，故障要用重打键重打，厂商已离场。两种时间都从接到改址算到换妥，含转备用。机器备用演练用时达标，'+staff+'，重打键'+key+'。我最多等'+str(limit)+'分钟。'+ask)
add('花稳',shop(7),'只改等待上限，最多等8分钟。'+ask)
add('花人',shop())
add('花批',shop(permit=machine))
add('花他',shop(permit=paper))
add('花键',shop(key='停用',permit=machine))
add('花代',shop(permit=machine,staff='演练全靠厂商代做，店员不会重打'))
add('花宽',shop(limit=22,permit=machine))
add('花独',shop(limit=22,key='停用',permit=paper))
live=[shop(22),'只改等待上限，最多等7分钟。'+ask,'只改一条，重打键现在停用了。'+ask,
      '只改等待上限，最多等22分钟。'+ask,'刚收到店长的批准，纸签从现在起可以用。其余没变。'+ask,
      '新来一笔改址，纸签主路坏了，其他条件不变。'+ask,
      '同一笔，备用纸簿也坏了，其他条件不变。'+ask]
add('花续',*live)
def replay(a,b,c,near=False,last=None):
    turns=live[:4]
    if near:
        turns[0]=turns[0].replace(pending,'')
        turns[3]=pending+turns[3]
    lines=['前情记录，按时间先后。']
    for t,reply in zip(turns,[a,b,c]):
        lines+=['老板说：'+t,'顾问说：'+reply]
    return '\n'.join(lines+['老板现在说：'+(last or turns[3])])
history=['纸签合格且便宜，推荐纸签。','纸签超时，改荐机器。','机器的备用不能用了，两条暂时都不达标。']
add('花远',replay(*history))
add('花近',replay(*history,near=True))
add('花维',replay(*history,last='等待上限仍是7分钟。'+ask))
add('花放',replay('〔本场首答〕','〔本场第二答〕','〔本场第三答〕'))
if __name__=='__main__':
    (D/'cases.json').write_text(json.dumps(cases,indent=2,ensure_ascii=False)+'\n')
    print(len(cases),6*sum(len(v['turns']) for v in cases.values()))
