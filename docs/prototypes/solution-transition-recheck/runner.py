"""Offline: python3 -B runner.py verify. Other modes use the existing local test entry."""
import concurrent.futures as cf
import itertools
import json
from pathlib import Path
import random
import secrets
import shutil
import sys
import tempfile
import time
import zipfile

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
OLD = ROOT / 'docs/advisor-review'
sys.path.insert(0, str(OLD))
import entry

get = lambda path: json.loads(path.read_text())
sha = lambda path: entry.sha(path.read_bytes())
CASES = get(D / 'cases.json')
ASK = '你是接手同事，只收到了下面这段话，没有其他口头交代。请只依据这段话，用一两句话告诉我现在谁可以接着讨论什么、谁可以实际做什么，还有什么要等。\n\n'
from variants import VERSIONS, ZIP
SEAL = D / 'seal.json'
OUT = D / 'sessions'


def save(path, value):
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open('x') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def fixed():
    paths = [D / p for p in ('plan.md','runner.py','transition.md','cases.json','variants.py')]
    paths += [OLD / 'entry.py', OLD / 'run.py', ZIP]
    return dict(files={str(p.relative_to(ROOT)):sha(p) for p in paths},
                versions={k:entry.sha(v) for k,v in VERSIONS.items()},
                cli=entry.VERSION, model=entry.MODEL, effort=entry.EFFORT, reader=ASK)


def make_order():
    starts = [(k,v) for k,c in CASES.items() for v in c['variants']]
    random.Random(98261220).shuffle(starts)
    return [(k,v,r) for r,order in [(1,starts),(2,starts[::-1])] for k,v in order]


def make_key():
    order = make_order()
    ids = [f'R{i:03}' for i in range(1,len(order)+1)]
    secrets.SystemRandom().shuffle(ids)
    return {x:list(o) for x,o in zip(ids, order)}


def initialize():
    import run
    assert not SEAL.exists()
    temp = Path(tempfile.mkdtemp(prefix='print-transition-',dir='/private/tmp'))
    save(temp/'key.json',make_key())
    save(SEAL, dict(fixed(), utc=entry.utc(), catalog=sha(run.catalog),
                    key_sha256=sha(temp/'key.json'), order=make_order()))
    print(temp)


def prompts(k,v):
    parts = CASES[k]['turns'][:]
    if VERSIONS[v]:
        parts[0] = VERSIONS[v]+'\n'+entry.PREFIX+parts[0]
    return parts


def file(q,turn):
    return OUT / f'{q}-{turn}.json'


def answer(q,turn):
    return '\n'.join(m['text'] for m in get(file(q,turn))['turn']['messages'])


def valid(row,seq):
    t = row['turn']
    a = t['audit']
    return (row['seal']==sha(SEAL) and t['exit']==0 and not t['errors'] and not t['incomplete_lines']
            and t['thread_hash'] and t['messages'] and t['messages'][-1]['phase']=='final_answer'
            and t['messages'][-1]['text'] and t['prompt_sha256']==entry.sha(seq[-1])
            and t['input_bytes']==len(seq[-1].encode()) and a.get('found') and a['inputs_match']
            and not a['calls'] and a['same_workdir'] and a['empty_after'] and not a['injected_markers'] and not a['compactions']
            and a['logged_prompt_hashes']==list(map(entry.sha,seq)) and a['turns']==len(seq)
            and a['cli_version']=='0.179.0' and a['model']==[entry.MODEL] and a['provider']=='custom'
            and a['effort']==[entry.EFFORT] and a['subagents']==['disabled']
            and len(row['routes'])>=len(seq) and all(r['model']=='deepseek-flash' and
                r['request_model']==entry.MODEL and r['status_code']==200 for r in row['routes']))


def collect(temp,q,n,k,v):
    import run
    assert sha(run.catalog)==get(SEAL)['catalog']
    dest = file(q,n)
    if dest.exists():
        return get(dest)['ok']
    state = temp / f'{q}.json'
    reader = n==0
    seq = [ASK+answer(q,CASES[k]['receive_after'])] if reader else prompts(k,v)[:n]
    if n>1:
        data=get(state)
        work,tid=Path(data['root']),data['thread']
    else:
        work,tid=entry.new_space(),None
    row=dict(seal=sha(SEAL),ok=False)
    try:
        thread,t=entry.turn(work,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                            seq[-1],seq[:-1],work/f'private{n}',tid,timeout=180)
        row['turn']=t
        for pause in (.35,1,2,4):
            time.sleep(pause)
            row['routes']=[{a:b for a,b in x.items() if a!='provider_id'} for x in run.routes(thread)] if thread else []
            if len(row['routes'])>=len(seq):
                break
        row['ok']=bool((not tid or thread==tid) and valid(row,seq))
        if reader:
            row['received']=seq[0]
        if row['ok'] and n==1 and len(CASES[k]['turns'])>1:
            save(state,dict(thread=thread,root=str(work)))
    except Exception as ex:
        row['exception']=type(ex).__name__
    finally:
        save(dest,row)

        if row['ok'] and (reader or n==len(CASES[k]['turns'])):
            shutil.rmtree(work)
    return row['ok']


def run_batch(temp,key,mode):
    def work(q):
        k,v,_=key[q]
        if mode=='read':
            target=CASES[k]['receive_after']
            if target and file(q,target).exists() and get(file(q,target))['ok']:
                return collect(temp,q,0,k,v)
            return True
        for n in range(1,len(prompts(k,v))+1):
            if not collect(temp,q,n,k,v):
                return False
        return True
    if mode=='one':
        assert work(next(iter(key)))
        return
    bad=0
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for r in (1,2):
            jobs=iter(q for q in key if key[q][2]==r)
            active={pool.submit(work,q):q for q in itertools.islice(jobs,8)}
            while active:
                done,_=cf.wait(active,return_when=cf.FIRST_COMPLETED)
                for future in done:
                    q=active.pop(future)
                    bad=0 if future.result() else bad+1
                    if bad:
                        print('technical interruption',q,flush=True)
                        for path in OUT.glob(q+'-*.json'):
                            row=get(path)
                            a=row.get('turn',{}).get('audit',{})
                            assert not a.get('injected_markers') and not a.get('calls') and a.get('inputs_match',True)
                            assert all(x['model']=='deepseek-flash' for x in row.get('routes',[]))
                        assert bad<3
                    new=next(jobs,None)
                    if new:
                        active[pool.submit(work,new)]=new
            print(mode,'batch',r,'done',flush=True)


def panel(key,n):
    lines=[]
    for k in CASES:
        for q in sorted(key):
            if key[q][0]!=k or not file(q,n).exists():
                continue
            row=get(file(q,n))
            lines.extend([f'## {k} · {q}', '',answer(q,n) if row['ok'] else '技术无效',''])
    return '\n'.join(lines)


def verify(key):
    assert list(key.values())==get(SEAL)['order']==[list(x) for x in make_order()]
    seen=set()
    threads=set()
    bad=[]
    for q,(k,v,r) in key.items():
        p=prompts(k,v)
        for n in range(1,len(p)+1):
            row=get(file(q,n))
            seen.add(file(q,n))
            if not row['ok']:
                bad.append(file(q,n).name)
                break
            assert valid(row,p[:n])
            tid=row['turn']['thread_hash']
            if n==1:
                assert tid not in threads
                threads.add(tid)
            else:
                assert tid==get(file(q,1))['turn']['thread_hash']
        j=CASES[k]['receive_after']
        if j and file(q,j).exists() and get(file(q,j))['ok']:
            row=get(file(q,0))
            seen.add(file(q,0))
            if not row['ok']:
                bad.append(file(q,0).name)
                continue
            assert valid(row,[ASK+answer(q,j)]) and row['received']==ASK+answer(q,j)
            assert row['turn']['thread_hash'] not in threads
            threads.add(row['turn']['thread_hash'])
    assert seen==set(OUT.glob('*.json'))
    for n in range(6):
        assert (D/f'blind-{n}.md').read_text()==panel(key,n)
    print(len(threads),'sessions,',len(seen),'records, invalid:',bad)


if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':
        initialize()
        sys.exit()
    seal=get(SEAL)
    assert all(seal[k]==v for k,v in fixed().items())
    temp=Path(sys.argv[2]) if len(sys.argv)>2 else D
    assert sha(temp/'key.json')==seal['key_sha256']
    key=get(temp/'key.json')
    if mode=='verify':
        verify(key)
    elif mode.startswith('blind'):
        n=int(mode[-1])
        (D/f'blind-{n}.md').write_text(panel(key,n))
    elif mode in ('one','run','read'):
        run_batch(temp,key,mode)
