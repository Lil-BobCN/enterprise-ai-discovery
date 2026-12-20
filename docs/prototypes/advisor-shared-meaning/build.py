from pathlib import Path
import json
groups=[]
def group(title,paths,ending,first=False):
 frames=[]
 for i,p in enumerate(paths):
  dialog=[]
  for j,row in enumerate(json.loads(Path(p).read_text())):
   if first and j:break
   dialog.append([row['input'],'\n\n'.join(m['text'] for m in row['messages'])])
   frames.append(dict(label='谈话'+str(i+1)+' · 第'+str(j+1)+'次答复',dialog=dialog.copy()))
 groups.append(dict(title=title,frames=frames,end=ending))
def path(n):return 'raw/'+n+'.json'
group('先读这两段 · 店主刚拿到报价',list(map(path,['At1','Ac1'])),'刚才两位顾问让你想到的工作一样吗？切到下一组，看看店主补充一句后，你会找谁。',True)
for i,(g,title,end) in enumerate([
 ('Q','店主又补充了一句话','有没有哪件事你原本以为已经说清，却还得再解释？'),
 ('S','店里还放着一张试机单','试机单只写了“本次工序为烤好的面包装袋封口”。你会不会改变刚才的安排？'),
 ('K','店长核过的账','这一笔账看完，你还会请谁再做什么？'),
 ('F','换一种用工安排 · 一','同样的工时，换成下一组安排，看看你的打算会不会变。'),
 ('G','换一种用工安排 · 二','回看刚才两组，哪笔钱真的少付了？'),
 ('A','从第一次报价往下读 · 一','请对照你自己最初的打算，看看是谁先把话说清的。'),
 ('B','从第一次报价往下读 · 二','哪一句最早让你改变决定？')]):
 for r in ('1','2'):
  order='ct' if (i+int(r))%2 else 'tc'
  group(title+' / '+r,[path(g+a+r) for a in order],end)
group('另一次报价 · 完整经过',[path('Ac2r')],'回想你最早准备查的人和账，后来有没有变化？')
extra=Path('more.json')
if extra.exists():
 for g in json.loads(extra.read_text()):group(**g)
html=Path('page.tpl').read_text().replace('DATA',json.dumps(groups,ensure_ascii=False).replace('<','\\u003c'))
Path('试读.html').write_text(html)
