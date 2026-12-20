const {chromium}=require('playwright'), assert=require('node:assert'),fs=require('node:fs');
(async()=>{
 const b=await chromium.launch();
 try{
 for(const width of [360,1100]){
 const p=await b.newPage({viewport:{width,height:800},offline:true});
 const net=[],errors=[];p.on('request',r=>{if(/^https?:/.test(r.url()))net.push(r.url())});p.on('pageerror',e=>errors.push(e.message));
 await p.goto(require('node:url').pathToFileURL(process.cwd()+'/试读.html').href);
 assert(await p.locator('#go').isDisabled());
 const body=await p.locator('body').innerText();
 assert(!/现版|试稿|评分|初判|主持|current|trial/.test(body));
 assert(!body.includes(await p.evaluate(()=>groups[0].frames[1].dialog[0][1])));
 const n=await p.locator('option').count();
 let count=0;
 for(let i=0;i<n;i++){
 await p.selectOption('#pick',String(i));
 while(await p.locator('#go').isVisible()){
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 assert(await p.evaluate(()=>JSON.stringify([...document.querySelectorAll('#chat article')].map(a=>a.textContent))===JSON.stringify(groups[index].frames[state[index].p].dialog.flat())));
 await p.fill('#act','浏览器检查');await p.fill('#why','占位');await p.click('#go');count++;
 }
 await p.click('#prev');assert(await p.locator('#form').isHidden());await p.click('#go')
 }
 const [d]=await Promise.all([p.waitForEvent('download'),p.click('#save')]);
 assert.equal(fs.readFileSync(await d.path(),'utf8').split('浏览器检查').length-1,count);
 assert(!net.length&&!errors.length);console.log(b.version(),width,n,count,'offline export and display OK');await p.close();
 }
 }finally{await b.close()}
})()
