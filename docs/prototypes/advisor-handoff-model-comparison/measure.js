() => {
  const samples = {};
  for (const p of document.querySelectorAll('article p')) {
    const b = p.getBoundingClientRect(), t = p.firstChild;
    let seen = '', i = 0;
    for (const ch of p.textContent) {
      const r = document.createRange();
      r.setStart(t, i);
      i += ch.length;
      r.setEnd(t, i);
      const box = r.getBoundingClientRect();
      if (box.bottom > b.bottom || box.right > b.right + .5) break;
      seen += ch;
    }
    samples[p.id] = {seen, width: b.width, height: b.height, total: p.scrollHeight};
  }
  return {ua: navigator.userAgent, platform: navigator.platform, viewport: innerWidth,
          font: getComputedStyle(document.querySelector('p')).font, samples};
}
