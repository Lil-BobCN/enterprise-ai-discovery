import engine as e
from pathlib import Path
import sys,time
d=Path('hold').resolve()
e.LIB=d
p=e.load(d/'plan.json')
def play(i):
    c,a=p['order'][i]
    key=str(i)+sys.argv[3]
    def follow(row):
        if len(row['turns'])>=5:return None
        f=d/(key+'-'+str(len(row['turns'])))
        e.write(f.with_suffix('.ask'),row['turns'][-1]['messages'][-1]['text'])
        while not f.with_suffix('.reply').exists():time.sleep(.5)
        return ''.join(p[x] for x in f.with_suffix('.reply').read_text().split()) or None
    e.play(d/(key+'.json'),a,c,p['opening'],follow)
for i in range(int(sys.argv[1]),12,int(sys.argv[2])):play(i)
