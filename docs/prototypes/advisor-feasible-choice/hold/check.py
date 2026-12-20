from pathlib import Path
import sys,time,json
d=Path('hold')
for arg in sys.argv[1:]:
 k,_,v=arg.partition('=')
 f=d/(k+'.reply')
 assert f.with_suffix('.ask').exists()
 with f.open('x') as out:out.write(v)
for _ in range(45):
 pending=[f for f in d.glob('*.ask') if not f.with_suffix('.reply').exists()]
 if pending or len(list(d.glob('[0-9]*.json')))>=12:break
 time.sleep(1)
for f in pending:print(f.stem,json.loads(f.read_text())[-650:])
print(len(list(d.glob('[0-9]*.json'))))
