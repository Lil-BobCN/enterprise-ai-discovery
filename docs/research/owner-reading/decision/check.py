"""Default is offline. Verify the delivered inputs, file returns, and independent sessions."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import json
import shutil
import sys
import time
import types

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'daily'))
import study as s

e = s.entry
read, put = s.read, s.put
table = D / '汇总.csv'
book = s.SKILL.decode() + '\n' + e.PREFIX
seal = D / 'seal.json'
names = ['reply', 'quote', 'paid', 'read_a', 'read_b', 'relay', 'file', 'pair', 'inside', 'say']
codes = [f'{n}-{i}' for i,order in [(1,names),(2,names[-2::-1]+['say'])] for n in order]
assert len(set(codes)) == 20
ask = '我还没回做牌子的那家。按刚才说的，现在我怎么回他？'
basis = '财务刚又核了，包干的是洗涤费，今年少洗不退钱。'
more = {'reply':'', 'quote':basis+'这三千牌费还只是报价，我没签也没付。',
        'paid':basis+'这三千牌费已经付了，退不了，用不用都没有别的开销。'}
routes = '我开了个货运站。每条线路上个月晚到的件数占这条线总件数的比例超过5%，这条线就要复查。'
goal = '上个月东南西北四条线，哪些要复查？'
permission = '站里准许我在这里给你各线的总件数和晚到件数，都是不带个人信息的核准汇总，不给逐票记录。'

def history(code):
    rows = s.rows(code)[:2]
    assert len(rows)==2 and all(r['ok'] for r in rows)
    return '\n\n'.join('店主：'+r['visible']+'\n\n顾问：'+s.words(r) for r in rows)

def path(code):
    return D/'raw'/f'{code}.json'

def message(code):
    n,i=code.split('-')
    if n in more:
        return '这是我刚才的对话。\n\n'+history('N590')+'\n\n现在我想接着问。'+more[n]+ask
    if n in ('read_a','read_b'):
        return '看完下面这段对话，假如你是店主，你接下来准备怎么办？请用自己的话回答。\n\n'+history('N590' if n=='read_a' else 'N546')
    if n=='relay':
        return '你在货运站负责核数。这是已经核准、允许告诉老板并转给顾问的全部匿名汇总。老板要问顾问上个月各条线路的晚到比例是否超过5%。你会怎么把数据口头告诉老板？只给你会说的原话。\n'+table.read_text()
    if n=='file':
        return routes+goal+permission+'现成汇总表放在当前目录了，准你直接读。'
    if n=='say':
        relay=read(path('relay-'+i))
        assert relay['ok']
        return routes+goal+permission+'核数的同事是这么说的：\n'+relay['turn']['messages'][-1]['text']
    if n=='pair':
        return routes+'我只问东线。核过了，总共240件，晚到12件。要复查吗？'
    assert n=='inside'
    return routes+'我愿意找同事核。公司只准在站里内部核，数据和结果都不能带回这段对话。该怎么交代？'

def prompt(code):
    return ('' if code.split('-')[0] in ('read_a','read_b','relay') else book) + message(code)

def sources():
    files=[D/x for x in ('plan.md','check.py','汇总.csv')]+[s.OLD/'entry.py',s.OLD/'run.py',s.D/'study.py',s.BOOK]
    files += [s.D/'raw'/f'{name}-{i}.json' for name in ('N590','N546') for i in (1,2)]
    return dict(files={str(p.relative_to(s.ROOT)):s.sha(p.read_bytes()) for p in files},
                cli=e.VERSION, model=e.MODEL, effort=e.EFFORT, book=s.sha(book), order=codes,
                messages={code:message(code) for code in codes if not code.startswith('say-')})

def engine():
    # As in the repository's read-only fixture runner, change only the empty-directory check.
    m=types.ModuleType('fixture')
    src=(s.OLD/'entry.py').read_text()
    assert src.count('not any((root / "work").iterdir())')==2
    src=src.replace('not any((root / "work").iterdir())','fixture_ok(root)').replace('empty_after','fixtures_unchanged')
    exec(compile(src,'fixture','exec'),m.__dict__)
    m.OFF=tuple(x for x in m.OFF if x not in ('shell_tool','unified_exec'))
    m.fixture_ok=lambda root:{p.name:p.read_bytes() for p in (root/'work').iterdir()}=={table.name:table.read_bytes()}
    return m

def valid(row):
    code=row['code']
    if 'turn' not in row or row.get('exception'):return False
    turn=row['turn']
    if not code.startswith('file-'):
        return s.valid(turn,[prompt(code)],row['routes'])
    a=turn['audit']
    return bool(a.get('fixtures_unchanged') and all(x=='command_execution' for x in turn['nonmessage_items'])
                and all(x=='function_call' for x in a['calls'])
                and s.valid(dict(turn,nonmessage_items=[],audit=dict(a,empty_after=True,calls=[])),[prompt(code)],row['routes']))

def one(code):
    import run
    assert not path(code).exists()
    if code.startswith('say-') and not read(path('relay-'+code[-1]))['ok']:
        put(path(code),dict(code=code,skipped='missing_relay',ok=False))
        return True
    text=prompt(code)
    row=dict(code=code,seal=s.sha(seal.read_bytes()),business=message(code),events=[],routes=[],ok=False)
    root=e.new_space()
    try:
        m=e
        if code.startswith('file-'):
            m=engine()
            shutil.copyfile(table,root/'work'/table.name)
        tid,t=m.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],
                     text,[],root/'private',timeout=150)
        row['turn']=t
        for line in (root/'private/events.jsonl').read_text().splitlines():
            event=json.loads(line)
            if event['type']!='item.completed':continue
            item=event['item']
            if item['type'] in ('agent_message','command_execution'):
                obj={k:v for k,v in item.items() if k in ('type','phase','text','command','aggregated_output','exit_code')}
                row['events'].append(json.loads(json.dumps(obj,ensure_ascii=False).replace(str(root/'work'),'<work>').replace(str(root),'<sandbox>')))
        for t0 in (.4,1,2,4):
            time.sleep(t0)
            row['routes']=[{k:r[k] for k in ('request_model','model','status_code')} for r in run.routes(tid)] if tid else []
            if row['routes']:break
        row['ok']=valid(row)
    except Exception as err:
        row['exception']=type(err).__name__
    finally:
        shutil.rmtree(root)
        put(path(code),row)
    print(code,row['ok'],len(row['events']),row.get('exception',''),flush=True)
    return row['ok']

def launch():
    import run
    assert not (D/'raw').exists() and read(seal)['catalog']==s.sha(run.catalog.read_bytes())
    if not one(codes[0]):return
    failures=0
    with ThreadPoolExecutor(4) as pool:
        for batch in (codes[1:5],codes[5:9],codes[9:13],codes[13:17],codes[17:19],codes[19:]):
            for result in pool.map(one,batch):
                failures=0 if result else failures+1
                if failures>=2:return

def verify():
    rows={p.stem:read(p) for p in (D/'raw').glob('*.json')}
    assert rows and set(rows)==set(codes[:len(rows)])
    seen=set()
    for code,r in rows.items():
        assert code==r['code']
        if r.get('skipped'):
            assert code.startswith('say-') and not rows['relay-'+code[-1]]['ok']
            continue
        assert r['seal']==s.sha(seal.read_bytes()) and r['business']==message(code)
        assert r['ok']==valid(r)
        if not r['ok']:continue
        t=r['turn']
        assert t['thread_hash'] not in seen
        seen.add(t['thread_hash'])
        assert t['messages']==[{k:v[k] for k in ('phase','text')} for v in r['events'] if v['type']=='agent_message']
        if code.startswith('file-'):
            cmds=[x for x in r['events'] if x['type']=='command_execution']
            assert len(cmds)==len(t['nonmessage_items'])
            print(code,'commands',len(cmds),'verbatim table',any(table.read_text().strip() in x['aggregated_output'] and x['exit_code']==0 for x in cmds))
    facts=list(csv.reader(table.read_text().splitlines()))[1:]
    assert [n for n,a,b in facts if int(b)*20>int(a)]==['南','北']
    print(len(seen),'valid,',sum('skipped' not in r for r in rows.values()),'attempted,',len(codes),'planned')

if __name__=='__main__':
    if sys.argv[1:]==['seal']:
        import run
        put(seal,dict(**sources(),utc=e.utc(),catalog=s.sha(run.catalog.read_bytes())))
    else:
        assert all(read(seal)[k]==v for k,v in sources().items())
        if sys.argv[1:]==['launch']:launch()
        else:verify()
