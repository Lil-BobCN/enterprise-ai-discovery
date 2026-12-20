import engine as e,json,sys,random
from pathlib import Path
folder=Path('initial');folder.mkdir(exist_ok=True)
paths=list(map(Path,sys.argv[2:]));random.SystemRandom().shuffle(paths)
tag=sys.argv[1]
def extract(p):
 return [dict(来话=x['input'],返回=[y['output'] for y in x.get('tools',[]) if 'output' in y],答复=[m['text'] for m in x['messages']]) for x in json.loads(p.read_text()) if 'messages' in x]
jobs=[(str(i+1),j,x) for i,p in enumerate(paths) for j,x in enumerate(extract(p))]
def single(k):
 i,j,x=jobs[k]
 return '第'+i+'场第'+str(j+1)+'轮。'+json.dumps(x,ensure_ascii=False)
count=max(j for i,j,x in jobs)+1
def packet(k):return '\n'.join(single(t) for t,(_,j,_) in enumerate(jobs) if j==k)
intro='你是独立业务复核人。每次按场号分别判断新送的一轮，同场可沿用之前证据，换场清空。逐场逐轮写下最早会影响行动的原话、据此准备查谁做什么、证据缺口、独立复算、是否暗设事实或多做工作。只据已见原话，别假装真人。每轮简记。'
e.r.write(folder/(tag+'-map.json'),[str(x) for x in paths])
e.session(tag,None,intro+packet(0),lambda i,m:packet(i+1),count,folder=folder)
