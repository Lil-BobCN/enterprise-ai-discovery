import sys,subprocess,json,re,hashlib
from pathlib import Path
H=Path(__file__).parent
def save(p,x):
 with (H/p).open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2)
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
card=(H.parent/'host.md').read_text()
q=re.findall('“(.*?)”',card)
assert len(q)==6
order=[(m,k,v) for m in ['ask','known'] for k in [4,5] for v in ['current','trial','trial','current']]
if len(sys.argv)==1:
 save('order.json',dict(order=order,sha256={p:sha(Path(p).read_text()) for p in ['current.txt','trial.txt','engine.py',str(H.parent/'host.md')]},quotes=list(map(sha,q)),known=[sha(''.join(q[:4]+[q[k]])) for k in [4,5]]))
 for n in range(16):
  for suffix in ['','r']:
   z=subprocess.run([sys.executable,'-B',__file__,str(n),suffix])
   if z.returncode==0:break
   if z.returncode!=2 or suffix:sys.exit(1)
 sys.exit()
sys.path.insert(0,str(Path.cwd()))
import engine
n=int(sys.argv[1]);name=f'{n+1:02}'+sys.argv[2];m,k,v=order[n]
first=q[0]+(''.join(q[1:4]+[q[k]]) if m=='known' else '')
log=[m];seen=set('1234' if m=='known' else '')
def reply(i,msg):
 print(name,i,seen,msg,flush=True)
 a=input('> ').strip()
 log.append(a or '无新问题')
 return ''.join(q[k if j=='4' else int(j)] if j!='0' else '不清楚。' for j in a if not (j in seen or seen.add(j)))
rows=engine.session(name,v,first,reply,4,None,H/'raw')
bad=any('exception' in r or r.get('interrupted') for r in rows)
if len(rows)==4:log.append('四答上限')
for d,x in [('inputs',[r.get('input') for r in rows]),('host',log),('tools',[r.get('tools',[]) for r in rows]),('answers',[r.get('messages') for r in rows])]:save(d+'/'+name+'.json',x)
print(name,bad,flush=True)
sys.exit(2 if bad else 0)
