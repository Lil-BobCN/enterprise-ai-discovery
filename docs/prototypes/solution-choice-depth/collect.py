import pathlib,sys,json,zipfile,shutil,time
D=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]/'advisor-review'))
import entry as e
def jobs():
    for name,(start,low,high,yes,no) in json.loads((D/'cases.json').read_text()).items():
        known=start.replace('我这批的档位还没拿到，只有管苗的能从批次卡上确认。','管苗的刚给了我这批的卡，写的是暗处最多连放八天。').replace('单子在店长手里，我记不清是哪套了。','我手里店长给的这张单写着竖6米横5米。')
        for i,seq in enumerate([[start,low,yes],[start,low,no],[start,high],[known,low]]):
            yield name+str(i+1),seq
def prompts(seq):
    skill=zipfile.ZipFile(next((D.parents[2]/'trial').glob('*.zip'))).read('enterprise-discovery/SKILL.md').decode()
    return [skill+'\n'+e.PREFIX+seq[0],*seq[1:]]
def valid(t):
    a=t['audit']
    return (t['exit']==0 and t['messages'] and not t['errors'] and a['found'] and a['inputs_match'] and a['same_workdir'] and a['empty_after'] and not a['calls'] and not a['injected_markers'] and not a['compactions'] and a['subagents']==['disabled'] and a['model']==[e.MODEL] and a['effort']==[e.EFFORT] and any(x['model']=='deepseek-flash' and x['status_code']==200 for x in t['route']))
def collect(job):
    import run
    key,seq=job
    root=e.new_space()
    dest=D/'raw'/(key+'.json')
    assert not dest.exists()
    thread=None
    data={'input':seq,'turns':[]}
    try:
        texts=prompts(seq)
        for i,p in enumerate(texts):
            tid,t=e.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],p,texts[:i],root/f'p{i}',thread,timeout=150)
            data['turns'].append(t)
            time.sleep(.5)
            t['route']=[{k:r[k] for k in ['model','status_code','created_at']} for r in run.routes(tid)] if tid else []
            if not tid or (thread and thread!=tid) or not valid(t):
                data['stop']=i+1
                break
            thread=tid
    except Exception as err:data['error']=type(err).__name__
    finally:
        run.write(dest,data)
        shutil.rmtree(root)
        print(key,len(data['turns']),data.get('stop'),data.get('error'),flush=True)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    (D/'raw').mkdir()
    with ThreadPoolExecutor(2) as pool:list(pool.map(collect,jobs()))
