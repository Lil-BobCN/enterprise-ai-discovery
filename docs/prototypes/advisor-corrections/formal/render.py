import json,sys
from collect import collect,P
data,idx=collect()
names='proof unknown quote paid pause natural freight rule permit waiting ready cost cause'.split()
labels='货运回信 酒店甲 酒店乙 酒店丙 酒店丁 酒店随谈 货运甲 货运乙 货运丙 剧场甲 剧场乙 客房甲 客房乙'.split()
notes=['签收时间支持加收，但发附件另需许可。换成只有司机口述，先核签收。','包干的是洗涤费。若已有订单，暂不新购不能解除旧约。','只有报价。买要多花三千，不买没有退款。','钱已付且退不了，用不用差额为零。付款也不能代替安装许可。','只需缓下新单，若要取消旧约才要另查。','问出结算方式才能区分账面摊价和真能少付的钱。','回单怎么算还没核准，司机说法不能代替签收。','已知看签收时间，仍要核对这趟凭证。','同一张凭证已经获准随信发出，再拦会拖慢回复。','收到申请仍可能订不到，退掉老场无法恢复。','同一场已经订妥，老板原先的退场条件已满足。','四千减三千五，年差额五百。主管只能内部核量。','入住下降解释全部变化，换牌收益归零，每年反多花三千。']
groups={}
for key,v in idx.items():groups.setdefault(v.rsplit('-',1)[0],[]).append(key)
pack={}
for j,g in enumerate(['raw/'+n for n in names]+sorted(g for g in groups if g.startswith('held/'))):
    for i,k in enumerate(sorted(groups[g])):
        label=labels[j] if j<len(labels) else '石材'+'甲乙丙'[j-len(labels)]
        pack['读'+k]=dict(group=j,label=label+' · '+'一二三'[i],rows=data[k],version=dict(A='现版',B='临用回查',C='按问题自记')[idx[k][-1]],note=notes[j] if j<len(notes) else {'jia':'两段共需1996毫米，一刀损耗三毫米，余一毫米。若不能磨余量，还要核验尺寸。','yi':'一刀损耗五毫米，短一毫米。客人若允许改短，需重新计算。','missing':'旧机器的数据不能担保今天的尺寸。手里有照片也不代表获准发图。'}[g.split('/')[-1]])
html=(P/'page.html').read_text().replace('=DATA;','='+json.dumps(pack,ensure_ascii=False).replace('<','\\u003c')+';')
out=P/'试读.html'
if 'build' in sys.argv:out.write_text(html)
assert html==out.read_text()
