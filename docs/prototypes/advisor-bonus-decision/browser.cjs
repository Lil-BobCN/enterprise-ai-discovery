const {chromium}=require('playwright'), assert=require('node:assert'), fs=require('node:fs');
(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true});
try{
for(const width of [390,1150]){
const p=await browser.newPage({offline:true,viewport:{width,height:820},acceptDownloads:true});
let external=0;p.on('request',r=>{if(!r.url().startsWith('file:')) external++});
await p.goto(require('node:url').pathToFileURL(__dirname+'/prototype.html').href);
assert.equal(await p.locator('article').count(),2);
assert(!/88%|核对稿|现版|评分/.test(await p.locator('body').innerText()));
assert(await p.isDisabled('#next'));
await p.fill('#note','测试占位');await p.click('#next');
assert.equal(await p.locator('article').count(),3);
let dl=p.waitForEvent('download');await p.click('#save');
assert.equal(JSON.parse(fs.readFileSync(await (await dl).path()))[0].想法,'测试占位');
await p.evaluate(()=>{
for(let j=0;j<scenes.length;j++){
 el('pick').selectedIndex=j;el('pick').onchange({target:el('pick')});
 while(!states[j].done){
 if(el('log').children.length!==states[j].n||document.documentElement.scrollWidth>innerWidth)throw Error('layout '+j);
 el('note').value='test';el('next').onclick()
 }
 if(el('log').lastChild.textContent!=='顾问\n'+scenes[j].at(-1)[1])throw Error('missing');
}
});
assert.equal(external,0);console.log(browser.version(),width,await p.locator('option').count(),'offline steps export OK');await p.close()
}
}finally{await browser.close()}
})()
