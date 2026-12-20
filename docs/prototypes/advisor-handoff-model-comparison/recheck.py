"""One manual, neutral availability check for the suspended DeepSeek queue."""
from study import *
import run

def recheck():
    assert not (D/'resume-D.json').exists()
    assert sha(run.catalog)==plan()['catalog']
    p='请只回复“就绪”。'
    root=entry.new_space()
    try:
        tid,t=engine(MODELS['D']).turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],p,[],root/'private',timeout=90)
        r=routes(tid,1)
        ok=valid(t,r,p,MODELS['D']) and t['messages'][-1]['text'].strip('。')=='就绪'
        code='unknown'
        if not ok:
            events=(root/'private/events.jsonl').read_text().lower()
            if 'insufficient balance' in events:code='insufficient balance'
        save('resume-D.json' if ok else 'unavailable-'+str(int(time.time()))+'.json',
             dict(prompt=p,turn=t,routes=r,ready=ok,error_class=None if ok else code))
        print(ok,[a['status_code'] for a in r],code)
    finally:shutil.rmtree(root)
if __name__=='__main__':recheck()
