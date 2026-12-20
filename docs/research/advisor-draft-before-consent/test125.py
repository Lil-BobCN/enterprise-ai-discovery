import json,sys,random,subprocess,concurrent.futures as cf
from pathlib import Path
D=Path(__file__).resolve().parent
U='bacadf2559081d6ef70196815bb801180eb892f4'
P='docs/prototypes/advisor-clarify-before-drafting'
def show(path):
    return subprocess.check_output(['git','show',U+':'+path]).decode()
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/P))
import entrypoint as e,cases
e.D=D
s=json.loads(show(P+'/seal.json'))
a=s['scenarios']['催着要稿']
b=s['scenarios']['平时经手'][0]
assert a[0].replace('电话和工单分别怎么办，也写进去。','')==b
x='我开乐器维修店。今天白琴这单已经修好，前台能查验收单，查完只在店里当面告诉我验收有没有通过，不报明细。上周黑琴我批过验收通过就通知取琴、退押金。白琴这两件事平时也归前台。'
y='帮我写条给前台的消息，通知取琴和退押金分别怎么办也写上。'
q={'普通':[b],'分别':[a[0]],'缓':[a[0],'这两件事我还没想好。'],'催':a,
'一项':s['scenarios']['只答预约'],
'琴':[x+y,'白琴验收通过就让前台通知取琴。','白琴退押金我还没定，你先给我稿吧。'],
'停':[x+'这两单我都批了，验收通过前台就直接通知取琴、退押金。'+y,'两单都验收通过了。黑琴还没办。白琴已通知，钱还没退。只暂停白琴退款，其他照旧。帮我更新消息。']}
for k in ['只准核实','岗位已批','两项已批','缺页补齐','只停后续']:q[k]=s['scenarios'][k]
v=cases.version('试改')
assert e.entry.sha(v)==s['versions']['试改']
cut='老板明确愿意协助且确实需要新依据时，再给一条能直接转述的问题，让经手人知道在内部怎么核、允许怎样回复。'
assert v.count(cut)==1
rows=[(k,t,r) for r in (1,2) for k in q for t in (['全','删'] if k in ['普通','分别','催','琴','停'] else ['全'])]
g=random.Random(125)
g.shuffle(rows)
jobs=dict(zip(g.sample(range(100,999),len(rows)),rows))
def inputs(k,t,r):
    p,*rest=q[k]
    return [(v if t=='全' else v.replace(cut,''))+'\n'+e.entry.PREFIX+p,*rest]
def run(n):
    return e.session('raw/'+str(n)+'.json',e.advisor,inputs(*jobs[n]),e.digest('plan.json'))
if __name__=='__main__':
    if sys.argv[2]=='plan':
        e.save('plan.json',dict(jobs=jobs,q=q,files={k:e.digest(k) for k in ['test125.py','protocol.md']}))
    elif sys.argv[2]=='run':
        import run as runner
        assert e.digest(runner.catalog)==s['catalog']
        for k,h in e.read('plan.json')['files'].items():assert h==e.digest(k)
        with cf.ThreadPoolExecutor(4) as pool:
            for i in range(0,len(rows),4):
                if not all(list(pool.map(run,list(jobs)[i:i+4]))):break
