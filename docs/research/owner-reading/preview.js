async page => {
  const results=[]
  for (const width of [1280,390]) {
    await page.setViewportSize({width,height:850})
    for (const id of ['R145','T396','T982','T964']) {
      results.push(await page.evaluate(async ({width,id})=>{
        const r=data.find(v=>v.code===id)
        document.querySelector('#batch').value=r.batch
        draw(1,'H00')
        const s=document.querySelector('#left select')
        s.value=id;s.onchange()
        const box=document.querySelector('#left')
        box.querySelector('details').open=true
        let nodes=Array.from(box.querySelectorAll('details:first-of-type .copy, small + .copy'))
        const targets=[r.turns[0].q, ...r.turns[0].trace.filter(t=>['过程','答复'].includes(t[0])).map(t=>t[1])]
        const selected=[]
        for(const node of nodes){
          const sel=getSelection();sel.removeAllRanges()
          const range=document.createRange();range.selectNodeContents(node);sel.addRange(range)
          let observed=null
          document.addEventListener('copy',e=>{ observed=getSelection().toString();e.preventDefault() },{once:true})
          const sent=document.execCommand('copy')
          selected.push([node.innerText===targets[selected.length],sent && observed===targets[selected.length]])
          sel.removeAllRanges()
        }
        return {width,id,status:s.selectedOptions[0].textContent,noFinal:box.innerText.includes('没有收到完整答复'), count:targets.length, selected}
      },{width,id}))
    }
  }
  return results
}
