<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>这台装袋机租不租？｜离线试读</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:790px;padding:24px 5%;font:17px/1.75 system-ui;color:#262e2c;background:#faf9f5;overflow-wrap:anywhere}h1{font-size:1.65em;margin:.3em 0}small,#count{color:#426059}article{white-space:pre-wrap;padding:1em;background:white;border-left:3px solid #387466;margin:12px 0}textarea,button,select{font:inherit;max-width:100%;padding:.5em;border:1px solid #abc0b9;border-radius:6px;background:white;color:inherit}button{cursor:pointer;margin:5px 5px 5px 0}button:disabled{opacity:.45}#go{background:#175b4c;color:white}textarea{width:100%;min-height:6em}label{display:block;margin-top:12px}summary{cursor:pointer}#who{font-weight:bold}nav{margin:1em 0}select{width:100%}
</style>
<small>经营顾问 · 离线试读原型</small>
<h1>这台装袋机租不租？</h1>
<p>把自己当成店主。读完眼前这段话，你准备怎么做？先记下想法，再往下看，看看下一句话会不会改变你的决定。</p>
<nav><select id="pick" aria-label="选择一组谈话"></select></nav>
<div id="count"></div><div id="chat"></div>
<section id="form"><label>你准备怎么回答或行动？还拿不准也可以写下来。<textarea id="act"></textarea></label>
<label>为什么？还有什么想弄清？<textarea id="why"></textarea></label></section>
<button id="go">记下再往下看</button><button id="prev">上一步</button><button id="save">导出我的记录</button>
<p><small>点“记下”后才保留，换组会清空未记下的文字。只在本页暂存。刷新或关闭会清空，请先导出。不要填写姓名或真实店铺资料。对话来自虚构生意，不能据此下单。</small></p>
<details><summary>回看已记下的想法</summary><article id="notes"></article></details>
<script>
const groups=DATA;
function step(g,p,done){return Math.max(0,Math.min(g.frames.length,done,p))}
function log(entries){return entries.map(r=>r.place+'\n'+r.act+'\n'+r.why+'\n'+r.time).join('\n\n')}
</script>
<script>
const $=id=>document.getElementById(id),historyRows=[],state=groups.map(()=>({p:0,done:0}));let index=0;
groups.forEach((g,i)=>$('pick').add(new Option(g.title,i)));
function render(){
 const g=groups[index],s=state[index],f=g.frames[s.p],locked=s.p<s.done;
 $('chat').replaceChildren();$('count').textContent=f?f.label+' · '+(s.p+1)+' / '+g.frames.length:'这组已读完';
 function show(head,body){let h=document.createElement('b'),a=document.createElement('article');h.textContent=head;a.textContent=body;$('chat').append(h,a)}
 if(f){for(let t of f.dialog){show('店主',t[0]);show('顾问',t[1])}}
 else show('读完再想想',g.end);
 $('form').hidden=!f||locked;$('prev').disabled=s.p===0;$('go').hidden=!f;$('go').textContent=locked?'下一步':'记下再往下看';
 $('act').value=$('why').value='';$('notes').textContent=log(historyRows);enable();window.scrollTo(0,0)
}
function enable(){$('go').disabled=state[index].p===state[index].done&&(!$('act').value.trim()||!$('why').value.trim())}
$('act').oninput=$('why').oninput=enable;
$('go').onclick=()=>{let s=state[index],g=groups[index];if(s.p===s.done){historyRows.push({place:g.title+' · '+g.frames[s.p].label,act:$('act').value,why:$('why').value,time:new Date().toISOString()});s.done++}s.p=step(g,s.p+1,s.done);render()};
$('prev').onclick=()=>{state[index].p--;render()};
$('pick').onchange=()=>{index=+$('pick').value;render()};
$('save').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([log(historyRows)],{type:'text/plain;charset=utf-8'}));a.download='试读记录.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
render()
</script></html>
