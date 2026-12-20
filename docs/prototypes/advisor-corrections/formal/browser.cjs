const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs');
(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true});
try{
const p=await browser.newPage({offline:true,viewport:{width:360,height:780},acceptDownloads:true});
let errors=[];p.on('pageerror',e=>errors.push(String(e)));p.on('request',r=>{if(r.url().startsWith('http'))errors.push(r.url())});
await p.goto(require('node:url').pathToFileURL(__dirname+'/试读.html').href);
const blind=require('./blind.json');
assert.equal(await p.locator('option').count(),Object.keys(blind).length);
const body=()=>p.locator('body').innerText();
assert(!/临用回查|按问题自记|反例/.test(await body()));
await p.click('#next');assert.equal(await p.evaluate(()=>Object.keys(log).length),0);
let turns=0;
for(const [i,id] of (await p.locator('option').evaluateAll(ns=>ns.map(n=>n.value))).entries()){
 await p.selectOption('select',id);
 for(const [q,a] of blind[id.slice(1)]){
  assert.deepEqual(await p.locator('#talk pre').allTextContents(),[q,...a]);
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await p.fill('#act','测试动作');await p.fill('#why','测试理由');await p.click('#next');turns++;
 }
 if(i===2){await p.click('#end summary');assert((await body()).includes('临用回查'))}
}
const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);
const records=JSON.parse(fs.readFileSync(await d.path(),'utf8'));
assert.equal(Object.values(records).flat().length,turns);
assert.deepEqual(errors,[]);console.log(browser.version(),Object.keys(records).length,turns,'file offline 360px export OK')
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
