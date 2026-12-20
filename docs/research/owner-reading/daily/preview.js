async page => {
  const observations = []
  const base = page.url().slice(0, page.url().lastIndexOf('/')+1)
  for (const width of [390,1280]) {
    await page.setViewportSize({width,height:850})
    for (const sheet of ['A','B','C','D']) {
      await page.goto(base+sheet+'.html')
      const state = await page.evaluate(async ()=>{
        const sign = async s=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s)))).map(b=>b.toString(16).padStart(2,'0')).join('')
        const texts=[], copies=[]
        for(const el of document.querySelectorAll('.speech')){
          texts.push(el.innerText)
          const selection=getSelection(), range=document.createRange()
          selection.removeAllRanges()
          range.selectNodeContents(el)
          selection.addRange(range)
          document.addEventListener('copy',ev=>{ copies.push(selection.toString()); ev.preventDefault() },{once:true})
          document.execCommand('copy')
          selection.removeAllRanges()
        }
        const make=URL.createObjectURL.bind(URL)
        URL.createObjectURL=blob=>{window.saved=blob.text();return make(blob)}
        return {fit:document.documentElement.scrollWidth<=innerWidth, segments:texts.length,
                screen:await sign(JSON.stringify(texts)), copy:await sign(JSON.stringify(copies)),
                one:document.querySelectorAll('section:not([hidden])').length===1}
      })
      const next=page.getByRole('button')
      await next.click()
      const blankBlocked=!(await page.locator('#why').isVisible())
      await page.locator('#act').fill('核对用第一行\n第二行。')
      await next.click()
      const locked=await page.locator('#act').evaluate(a=>a.readOnly)
      await page.locator('#why').fill('核对用理由')
      await next.click()
      await page.locator('#more').fill('核对用未知')
      await page.locator('#seen').fill('程序测试，非本人试读')
      const [file] = await Promise.all([page.waitForEvent('download'),next.click()])
      const record=await page.evaluate(async()=>JSON.parse(await window.saved))
      const [a,b,c]=record.steps
      const stored=record.sample===sheet && record.width===width && record.steps.length===3 &&
          a.act==='核对用第一行\n第二行。' && b.why==='核对用理由' && c.more==='核对用未知' &&
          c.seen==='程序测试，非本人试读' && a.at<=b.at && b.at<=c.at
      observations.push({sheet,width,...state,blankBlocked,locked,stored,filename:file.suggestedFilename()})
    }
  }
  return observations
}
