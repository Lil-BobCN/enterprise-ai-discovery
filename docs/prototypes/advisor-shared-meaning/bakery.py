import engine as e,sys,json,time
from pathlib import Path
n=sys.argv[1]; g=n[0]; v='current' if n[1]=='c' else 'trial'
def read(k):return Path('input/'+k+'.txt').read_text()
cards=json.loads(Path('input/cards.json').read_text())
cards.update(last='昨天烤好的面包到了包装台，装袋封口后交货。试机怎么送进去的我没在场。',unknown='这点我还没核实。')
first=read('known' if g=='K' else 'start')
if g in 'FG':first+=''.join(cards[k] for k in ['process','aim','offer','how','amount','average','bill'+str(int(g=='F'))])
def reply(i,m):
 if g=='Q':return '我说的是给做好的面包装袋。'
 print(n,i,'\n'.join(x['text'] for x in m),flush=True)
 f=Path('decisions')/(n+str(i))
 while not f.exists():time.sleep(.5)
 return ''.join(cards[k] for k in f.read_text().split())
a=e.session(n,v,first,reply,3 if g in 'AB' else 2 if g=='Q' else 1,('试机单.txt','本次工序为烤好的面包装袋封口') if g=='S' else None)
print(n,len(a),a[-1].get('exception'),a[-1].get('interrupted'),flush=True)
