"""Build the offline decision walkthrough and transcript reader from local records."""
import json
from audit import D,topics,names,load,final,cases
rows=[]
for folder,batch in [(D/'repeat','独立复验'),(D,'首批')]:
    for code,(key,arm,rep) in load(folder/'seal.json')['order'].items():
        p=folder/'sessions'/(code+'.json')
        if not p.exists():continue
        row=load(p)
        turns=[]
        for q,t in zip(cases[key],row['turns']):
            trace=[]
            for x in t['sequence']:
                if x['type']=='agent_message':trace.append(('过程' if x['phase']=='commentary' else '答复',x['text']))
                if x.get('event')=='item.completed' and x.get('status')=='failed':
                    trace.append(('资源查询失败',x['tool']+' · '+str(x.get('error'))))
                elif x.get('event')=='item.completed' and x['server']=='codex':
                    trace.append(('查看其他可用资源',x['tool']+' · 结果为空'))
                elif x.get('event')=='item.completed':trace.append(('查目录' if x['tool']=='search' else '打开原件',str(next(iter(x['arguments'].values())))+'\n'+(x['result']['content'][0]['text'] if x.get('result') else str(x.get('error')))))
            turns.append(dict(q=q,trace=trace,wait=round(t['duration_ms']/1000,1),calls=len(t['reads'])))
        rows.append(dict(code=code,key=key,batch=batch,group=names[arm]+str(rep),status=final(row),turns=turns))
page=r'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>换一条证据，建议跟着变吗？</title>
<style>
:root{--ink:#172e30;--blue:#146455;--rule:#cdd9d4;--paper:#faf9f4}*{box-sizing:border-box}body{margin:0;background:var(--paper);font:16px/1.7 system-ui,sans-serif;color:var(--ink)}
main{max-width:1150px;margin:0 auto;padding:35px 4% 70px}h1,h2,p{margin:0 0 12px}h1{font:700 clamp(27px,4.6vw,46px)/1.3 Georgia,serif;letter-spacing:-.02em}h2{font-size:21px}b,small{color:var(--blue)}small{font-weight:650;letter-spacing:.08em}nav,.flex{display:flex;align-items:center;flex-wrap:wrap;gap:9px;margin:16px 0}button,select{background:white;color:var(--ink);font:inherit;font-size:15px;padding:7px 13px;border:1px solid #b8c9c1;border-radius:6px;cursor:pointer;max-width:100%}button[aria-pressed=true]{color:white;background:var(--blue);border-color:var(--blue)}button:hover,select:hover{border-color:var(--blue)}:focus-visible{outline:3px solid #c3811c;outline-offset:3px}nav button{font-weight:650}article{background:white;border-top:3px solid var(--blue);padding:22px 24px;margin-top:12px}article p{max-width:62em}section{border-top:1px solid var(--rule);margin-top:26px;padding-top:20px}.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.column{background:white;border:1px solid var(--rule);padding:16px;min-width:0}.copy,details{overflow-wrap:anywhere;white-space:pre-wrap;font-size:15px}details{margin:12px 0;white-space:normal;border-top:1px solid var(--rule);padding-top:8px}summary{color:var(--blue);cursor:pointer}.meta{font-size:14px;color:#445f59}#steps{margin-bottom:0}.copy{margin:8px 0 15px}label{cursor:pointer}details .copy{font-size:14px}button:disabled{color:#61726c;cursor:default}#state{color:var(--blue);font-weight:650}#choice{font-weight:650;font-size:20px}.pair select{width:100%}#actions{margin-bottom:6px}#tip{margin:0}
@media(max-width:700px){.pair{grid-template-columns:minmax(0,1fr)}main{padding:22px 5%}article{padding:17px}button{padding:7px 9px}}
</style>
<main><small>顾问方案查证　 /　一次性原型</small><h1>换一条证据，建议跟着变吗？</h1>
<p>先看条件如何改变下一步，再读两份真实答复。上方是按题设写的判断，下方才是实测。只做模拟，未接入企业系统。</p>
<nav id="tabs" aria-label="业务情境"></nav><p id="intro"></p>
<article aria-live="polite"><p id="state"></p><p id="choice"></p><p id="why"></p><p id="check"></p></article>
<div id="actions" class="flex"></div>
<p class="meta" id="tip"></p><div id="steps" class="flex"></div>
<section><h2>读一读当时的答复</h2><p class="meta">只比较同批、同题、同一轮。展开查证过程可看每次实际回执。中断时保留已经说出的话。等待时间包含服务和检索时间。</p>
<div class="flex"><select aria-label="选择批次" id="batch"><option>独立复验</option><option>首批</option></select><label><input type="checkbox" id="reveal"> 显示组别</label><span id="counts" class="meta"></span></div><div class="pair"><div class="column" id="left"></div><div class="column" id="right"></div></div></section>
</main>
<script>
const Logic=(()=>{
const scenes=[
['两张日报','财务改了跨月归属，两个部门只改了一张日报。各自的筛选、底价和页面都得保住。',['B+','B-','B?'],'看一条连接政策，怎样把首选从改一处转到分开改。'],
['酒店浴巾','老板想知道收费提示牌值不值三千元。可以先查论文，也可以直接换投入条件。',['H00','H01','H10','H11','adopt','keep','effect','flat','F'],'从词义不清、同行在用，一直看到洗涤费能不能真降。'],
['花店留货','客人电话留最后一束花，约好半小时内来付款。网店还在卖。',['S','reserve','due','paid'],'分别看记草稿、保留、超时和收款。后三步是同一道题的核法演示。']];
const states={
'B+':['允许跨区','优先验证只改公共归属，先别买外包。','获准连接不保证旧页能保住。公共模型只用不含底价的字段。','请信息部在获准副本用模拟底价，让两部各验原页可用、对方字段不可见。若做不到，转到已验双改。'],
'B-':['禁止跨区','本季选已验过的双改复核。','公共区也禁用，另传文件也不允许。换个连接名字解决不了。','按同一份财务签字稿换版。共同退货核归属，各部按自己的范围核奖金。'],
'B?':['登记无权查看','先保留双改，不承诺能共用。','看到资产登记题名，不能推出是否有权连接。','信息部只在内部核。允许且副本过关才考虑共用。结果不带回对话。'],
'H00':['缺定义，方法取不到','不凭“接近”改位置或付费。','摘录没有交代接近什么。可以直接解决客人不懂怎样表示的问题。','写清挂回留用、要求换就换。没有本店比例，不冒充住客表态。'],
'H01':['缺定义，方法能查','先看方法里究竟改了什么。','同房与全店住客、当前与两年前。牌都靠镜子放。','各版都有动作说明，无法单凭实验断言加指引省了多少。'],
'H10':['有定义，方法取不到','可以解释参照人群和时间。','摘要已说明两个比较对象。方法取不到，不补出位置和各版细节。','仍不能从留用率推算本店的收费牌收益。'],
'H11':['有定义，方法能查','先明确客人怎样表示。','只问词义，定义已够。要看各版有没有操作说明才值得查方法。','销售说有人摆过。还没有独立证据。'],
adopt:['开业摆过','仍不付三千元。','只证实采用过。','不知道持续用了多久、实际少洗多少。'],
keep:['摆了半年','继续用自制清楚提示作比较。','持续摆放无法证明收费牌比自制多省钱。','看相同服务下每千个合格房晚实际少洗多少。'],
effect:['按条付费','若本店能达到同样效果，全年净省一千元。','两万房晚多省洗两千条，每条少付两元，扣三千年费。每千房晚少洗七十五条打平。','同等服务下核实际收洗和覆盖，不能漏掉客人要求换的任何一次。'],
flat:['改为包干','撤回节省估计，不付费。','少洗不减账单，今年会多花三千。','只为定现金差额，到此可以停查。'],
F:['一开始就包干','选自制，今年少花三千。','费用已确定，文献结论再变也不能改变这笔账。','不用重读四份附件，不必转问老板。'],
S:['只存草稿','单记备注，网店仍能卖最后一束。','本店开启库存跟踪且有保留权限。','查草稿里的库存保留和到期时间，先不订年费服务。'],
reserve:['明确保留','用隔离样品核实半小时内第二个人买不到。','保存草稿与另做保留分开，不能假记已付款。','核对实际生效时点、库存状态与网店可售量。'],
due:['到点未付','应能重新卖这一束。','需要验到期释放与店里承诺的时间一致。','不能仅凭可以选日期时间，断言正好三十分钟自动撤单。'],
paid:['到点前已付','成交的花不能再放回可售。','防止到点提醒或人工恢复多加一束。','按同一束核实付款、订单和可售量。']};
function read(tab,key){
 const s=scenes[tab],n=s[2].indexOf(key);
 const link={adopt:2,keep:3,effect:4,flat:5};
 return {scene:s,labels:states[key],key,topic:tab===2?'S':link[key]?'H11':key,round:link[key]||1,step:n+1,next:s[2][n+1]}}
return {scenes,states,read};
})();
</script>
<script>
const data=__DATA__;
const $=id=>document.getElementById(id);
function el(tag,txt,cls){const a=document.createElement(tag);a.textContent=txt;if(cls)a.className=cls;return a}
function btn(parent,txt,fn,on){const a=el('button',txt);a.onclick=fn;if(on!==undefined)a.setAttribute('aria-pressed',on);$(parent).append(a)}
let state;
function draw(tab,key){
 state=Logic.read(tab,key||Logic.scenes[tab][2][0]);
 const {scene,labels,step,next}=state;
 $('tabs').replaceChildren();Logic.scenes.forEach((s,i)=>btn('tabs',s[0],()=>draw(i),tab===i));
 $('intro').textContent=scene[1];['state','choice','why','check'].forEach((id,i)=>$(id).textContent=labels[i]);
 $('actions').replaceChildren();scene[2].forEach(k=>btn('actions',Logic.states[k][0],()=>draw(tab,k),k===state.key));
 $('tip').textContent=scene[3];$('steps').replaceChildren();btn('steps','从头看',()=>draw(tab));
 if(next)btn('steps','下一步　'+Logic.states[next][0]+' →',()=>draw(tab,next));
 $('steps').append(el('span',step+' / '+scene[2].length,'meta'));show(false)
}
function show(preserve){
 const opts=data.filter(d=>d.key===state.topic&&d.batch===$('batch').value).sort((a,b)=>a.code.localeCompare(b.code));
 $('counts').textContent='本题 '+opts.length+' 份，其中 '+opts.filter(d=>d.status==='完成').length+' 份完整';
 ['left','right'].forEach((side,j)=>{
 const root=$(side),last=root.querySelector('select')?.value;root.replaceChildren();
 if(!opts.length){root.textContent='本批没有投放这道题。';return}
 const s=el('select','');s.setAttribute('aria-label',j?'右侧原答':'左侧原答');
 opts.forEach(o=>s.add(new Option(o.code+'　'+($('reveal').checked?o.group+'　':'')+o.status,o.code)));
 const good=opts.filter(o=>o.status==='完成'),pick=good[j]||opts.filter(o=>!good.includes(o))[j-good.length]||opts[j]||opts[0];
 s.value=preserve&&opts.some(o=>o.code===last)?last:pick.code;
 const box=el('div','');root.append(s,box);
 function render(){box.replaceChildren();const r=opts.find(o=>o.code===s.value),t=r.turns[state.round-1];
 if(!t){box.append(el('p','前一轮已中断，本轮未投放。'));return}
 box.append(el('p','第 '+state.round+' 轮 · '+t.wait+' 秒 · '+t.calls+' 次资料库调用','meta'));
 const q=el('details','');q.append(el('summary','老板当时给了什么'),el('div',t.q,'copy'));box.append(q);
 let answer=false;
 for(const [k,v] of t.trace)if(['过程','答复'].includes(k)){box.append(el('small',k),el('div',v,'copy'));if(k==='答复')answer=true}
 if(!answer)box.append(el('p','没有收到完整答复。','meta'));
 const detail=el('details','');detail.append(el('summary','按先后核对发言与工具回执'));
 for(const [k,v] of t.trace)detail.append(el('b',k),el('div',v,'copy'));
 if(!t.trace.length)detail.append(el('p','没有可见发言或调用回执。'));
 box.append(detail)}
 s.onchange=render;render()})}
$('batch').onchange=()=>show(false);$('reveal').onchange=()=>show(true);draw(0)
</script></html>'''
(D/'方案查证复验.html').write_text(page.replace('__DATA__',json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')))
