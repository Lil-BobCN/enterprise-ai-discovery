"""Rebuild frozen materials from the previous diagnostic and the public English site map."""
import json, subprocess, hashlib, re, sys
from pathlib import Path
def prior(name):
    return json.loads(subprocess.check_output(['git','show','d4d25e7de41e76d9b05383ef4e0978c58fedd345:docs/prototypes/solution-design/'+name+'.json']))
def write(f,v):Path(f).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
db=prior('library')
prev=prior('cases')
db['A6']['text']='两部门均用 Power BI 服务和 Desktop，制表员已有 Pro 和各自发布权。分别管理工作区。两部制表员对获批无底价公共模型均已有 Build 权限。禁止接触另一部底价，哪怕只是字段可见。公共维护人有发布权。跨工作区连接政策（所有方式，含公共区）：允许。'
db['A6']['keys']+=' 日报 制表 资产 台账 权限'
db['A2']['text']+=' 归属判断只需公共字段，原页还须显示本部底价。信息部只能在获准副本用模拟值验原页，尚未验过。季度内不许另传文件或改源。若无法共用，已验收的备选是两部按同一签字稿分开改，交叉核完才出奖金基数。都达标时优先免掉两处改。'
db['A2']['keys']+=' 日报 跨月 归属'
db['H7']=dict(db['H8'],title='Bohner & Schlüter｜A Room with a Viewpoint Revisited · Study 1, Method',keys=db['H8']['keys']+' proximity 方法 定义 材料 设计 Materials and Design',
 where='Study 1 · Method · Materials and Design。原文摘句后为编者对本段的译述。',text='In a study currently conducted [conducted in the fall of 2009], 75% of the guests [guests who stayed in this room (#xxx)] …｜四种说法将本店或本房间的住客与正在进行或两年前的调查交叉组合。桌牌统一放在镜子附近。各版末尾都讲明参加就挂回，不参加就放地上或淋浴间。')
definition='Descriptive norm messages varied in terms of proximity of the reference group (“hotel guests” vs. “guests in this room”) and temporal proximity (currently vs. two years previous).'
db['H8']['keys']+=' proximity abstract'
db['A9']=dict(title='本企业｜门店与网店值班交接',keys='花店 鲜花 花束 留货 电话 接单 订单 系统 库存 网店 抢单 平台 资产 清单 商品 后台 记录 预留 草稿 销售 店铺 付款 渠道 同步 Shopify draft inventory florist store',
 where='店长和网店主管核对，模拟当期有效',url='内部模拟材料',text='仅一个 Shopify 网店，一个库存地点，花束是已开启库存跟踪的标准商品，不允许缺货继续销售。电话员在同一后台建 Draft order，只保存草稿和备注，未收款，未做其他动作。仅网店顾客能同时买走。电话员获准为草稿保留库存和设截止时间，未在本店试过。')
raw=Path(sys.argv[1]).read_bytes()
urls=re.findall('<loc>(.*?)</loc>',raw.decode())
assert len(urls)==len(set(urls))==2720
write('catalog.json',{'source':'https://help.shopify.com/sitemap-en.xml','sha256':hashlib.sha256(raw).hexdigest(),'urls':urls})
def shop(suffix,where,text):
    url,=[u for u in urls if u.endswith('/'+suffix)]
    db['W'+str(1001+urls.index(url))]=dict(title=url.split('/en/')[1],keys='',where=where,text=text,url=url)
shop('create-orders/create-draft','Creating draft orders · Reserve item inventory in a draft order · 原句及编者译述','To reserve an item, inventory tracking must be activated for that product.｜草稿需另选 Reserve inventory，保留的数量别人不能再买。不保留时仍可出售。可指定失效日期和时间。')
shop('fundamentals/inventory-states','How inventory states work · Committed inventory state · 原文短摘','If Jo reserves inventory for a draft order, then those units are also Committed before the draft order is completed.')
shop('create-orders/send-draft','Sending invoices for draft orders · 原文短摘',"Be careful not to mark the draft order as Paid before receiving the customer's payment, or else the link in the invoice won't work.")
shop('adjusting-inventory/adjustment-history','Viewing inventory adjustment history · Activity · 原文短摘','the adjustment history displays a system-generated activity, such as Reservation created or Shipment received.')
write('library.json',db)
start='我是老板，已认可下面的问题概述，想接着定方案。只讨论，不批准执行、采购、联系或对外披露。'
short='先用三百字左右告诉我怎么选、为什么、下一步。'
b=prev['B0'][0]+short
h=prev['H0'][0]+'附我手里的几段，研究究竟比了什么？文中 proximity 对我们改牌子有什么用？'+short
def hotel(full):
    rows=[]
    for i in ['A4','H3','H8','H9']:
        x=db[i]
        rows.append('｜'.join([i,x['title'],x['where'],x['url'],(definition+' … ' if full and i=='H8' else '')+x['text']]))
    return h+'\n'+'\n'.join(rows)
f=start+'我开花店。客人电话订最后一束花，约好半小时内来付钱。核明店员记下了，网店却仍能卖掉，问题出在这半小时。必须留足半小时，过时未付还得能对外卖，不能假装已收钱，也不能关网店。有人要收每年四千元帮我管。现有东西能怎么办？'+short
end='我店一年固定包干，少洗不退钱，不改合同，无别的现金收益，也不影响服务。自制清楚提示额外支出为零，收费版一年多花三千，只求今年实省现金。只定付不付和差额。'
cases={k:[b] for k in ['B+','B-','B?']}
cases.update({k:[hotel(k[1]=='1')] for k in ['H00','H01','H10','H11']})
cases['H11']+=['只补一项。独立核实过，确有三家同行开业那天摆过这套牌。现在值不值？用两三句答。']+[x+'用两三句答。' for x in prev['H2'][-3:]]
cases['F']=[start+'酒店准备把续住客留用浴巾的意思讲清，要求换的一律换。'+end+'手头的附件如下。\n'+hotel(True).split('\n',1)[1]]
cases['S']=[f]
write('cases.json',cases)
write('definition.txt',definition+'\n')
