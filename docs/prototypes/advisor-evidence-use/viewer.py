from lab import *
names=dict(award='看板没说按什么计',hint='老板提示核动作',close='确认看板按关单计',desk='只核了及时的 46 项',
    accept='确认按验收计',low='已核 44 项',exact='已核 45 项',bound='至少 45 项，还要填表',decide='至少 45 项，只判资格',
    file44='原件里第 45 项晚验',file45='原件里第 45 项提前验',crate='周转箱回收日报',part='只核了报表内的箱子',all='仓管核了全部箱子')
def rounds(q):return sum(path(q,i).exists() for i in (1,2,3))
def make():
    data={'-'.join(map(str,v)):dict(id=q,rounds=transcript(q,rounds(q)),excluded=get(path(q,1))['interrupted']) for q,v in order.items() if rounds(q)}
    page=(D/'viewer.template').read_text()
    for k,o in [('DATA',data),('NAMES',names),('LEDGERS',cases['materials'])]:
        page=page.replace('__'+k+'__',json.dumps(o,ensure_ascii=False).replace('</','<\\/'))
    return page
if __name__=='__main__':(D/'同一份看板.html').write_text(make())
