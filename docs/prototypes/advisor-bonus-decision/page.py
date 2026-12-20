from mask import *
groups={}
for k,p,r in cards():
    groups.setdefault(p.stem,[]).extend([['老板',r['visible']]]+[['顾问',m['text']] for m in r['turn']['messages']])
order=['desk44A','desk44B']+[t for t in groups if not t.startswith('desk44')]
data=[groups[t] for t in order]
(D/'prototype.html').write_text((D/'template.html').read_text().replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('</','<\\/')))
(D/'order.txt').write_text('\n'.join(f'{i+1} {k}' for i,k in enumerate(order))+'\n')
