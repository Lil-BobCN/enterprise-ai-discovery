"""Run one sealed stage at a time. "verify" and "blind" work offline."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import sys
import tempfile
import time
import zipfile

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
OLD = ROOT / 'docs/advisor-review'
sys.path.insert(0, str(OLD))
import entry

BOOK = ROOT / 'trial/企业经营问题顾问-信息条件版.zip'
SKILL = zipfile.ZipFile(BOOK).read('enterprise-discovery/SKILL.md')
assert SKILL == (ROOT / 'skills/enterprise-discovery/SKILL.md').read_bytes()
FACTS = json.loads((D / 'facts.json').read_text())
MODEL = entry.MODEL
ORDER = [(case, arm, phase) for phase in ['base', 'repeat', 'opposite']
         for case in ['hotel', 'bakery']
         for arm in (['plain', 'current'] if (phase == 'repeat') == (case == 'bakery')
                     else ['current', 'plain'])]
sha = entry.sha

def read(p):
    return json.loads(p.read_text())

def put(p, obj):
    p.parent.mkdir(exist_ok=True, parents=True)
    with p.open('x') as f:
        print(json.dumps(obj, ensure_ascii=False, indent=2), file=f)

def files():
    return {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in
            [D / v for v in ['facts.json', 'protocol.md', 'study.py']]
            + [OLD / 'entry.py', OLD / 'run.py', BOOK]}

def seal(model):
    import run
    assert model in [MODEL, 'gpt-5.6-sol']
    private = Path(tempfile.mkdtemp(prefix='business-', dir='/private/tmp'))
    ids = random.SystemRandom().sample(range(100, 1000), len(ORDER))
    key = {f'N{i}': j for i, j in zip(ids, ORDER, strict=True)}
    put(private / 'key.json', key)
    put(D / 'seal.json', dict(files=files(), utc=entry.utc(), key=sha((private/'key.json').read_bytes()),
        cli=entry.VERSION, model=model, effort=entry.EFFORT, prefix=entry.PREFIX,
        skill=sha(SKILL), catalog=sha(run.catalog.read_bytes())))
    print(private)

def check(key):
    s = read(D / 'seal.json')
    assert s['key'] == sha(key.read_bytes()) and s['files'] == files()
    assert entry.VERSION == s['cli'] and entry.PREFIX == s['prefix']
    assert entry.EFFORT == s['effort'] and sha(SKILL) == s['skill']
    assert s['model'] in [MODEL, 'gpt-5.6-sol']
    entry.MODEL = s['model']
    jobs = read(key)
    assert list(map(tuple, jobs.values())) == ORDER
    return jobs

def prompt(job, cards):
    case, arm, phase = job
    if not cards:
        return (SKILL.decode() + '\n' + entry.PREFIX if arm == 'current' else '') + FACTS[case]['start']
    keys = [c['card'] for c in cards]
    assert len(set(keys)) == len(keys) and 'start' not in keys
    bill = 'bill' + str(int((case == 'bakery') != (phase == 'opposite')))
    assert not set(keys) & ({'bill0', 'bill1'} - {bill})
    assert keys == [k for k in list(FACTS[case]) + ['unknown'] if k in keys]
    assert 'unknown' not in keys or len(keys) == 1
    return ''.join(FACTS[case][k] if k != 'unknown' else FACTS[k] for k in keys)

def valid(t, seq, routes):
    a = t['audit']
    return bool(t['thread_hash'] and not t['timeout'] and t['exit'] == 0 and not t['errors']
        and not t['incomplete_lines'] and not t['nonmessage_items'] and len(t['usage']) == 1
        and t['messages'] and t['messages'][-1]['phase'] == 'final_answer'
        and t['messages'][-1]['text'].strip() and t['prompt_sha256'] == sha(seq[-1])
        and t['input_bytes'] == len(seq[-1].encode()) and a.get('found')
        and a['inputs_match'] and a['empty_after'] and a['same_workdir']
        and a['turns'] == len(seq) and a['logged_prompt_hashes'] == list(map(sha, seq))
        and not a['injected_markers'] and not a['calls'] and not a['compactions']
        and a['model'] == [entry.MODEL] and a['provider'] == 'custom'
        and a['cli_version'] == entry.VERSION.split()[-1] and a['effort'] == [entry.EFFORT]
        and a['subagents'] == ['disabled'] and len(routes) >= len(seq)
        and all(r['model'] == entry.MODEL.split('/')[-1] and r['request_model'] == entry.MODEL
                and r['status_code'] == 200 for r in routes))

def rows(code):
    return [read(p) for p in sorted((D/'raw').glob(code+'-*.json'))]

def words(row):
    return '\n\n'.join(m['text'] for m in row['turn']['messages'])

def masked(code, batch):
    lines = ['# ' + code]
    for row in batch:
        lines += ['## 提问', row['visible'], '## 回答' if row['ok'] else '## 本轮无有效终答']
        for m in row['turn']['messages']:
            if m['phase'] != 'final_answer':
                lines += ['（过程文字）']
            lines += [m['text']]
    return '\n\n'.join(lines)+'\n'

def check_cards(cards, batch):
    seen = {c['card'] for row in batch for c in row['cards']}
    for c in cards:
        assert c['card'] not in seen and c['quote'].strip() and c['quote'] in words(batch[-1]), c

def one(private, jobs, code, i):
    import run
    job = jobs[code]
    batch = rows(code)
    assert len(batch) == i-1 and 1 <= i <= 3 and all(r['ok'] for r in batch)
    dest = D / 'raw' / f'{code}-{i}.json'
    assert not dest.exists()
    state = private / (code + '.json')
    cards = []
    if batch:
        cards = read(D / 'host' / f'{code}-{i}.json')
        assert cards
        check_cards(cards, batch)
        st = read(state)
        work, thread, prior = Path(st['work']), st['thread'], st['prior']
        assert sha(thread) == batch[-1]['turn']['thread_hash']
        assert prior == [prompt(job, r['cards']) for r in batch]
    else:
        work, thread, prior = entry.new_space(), None, []
    text = prompt(job, cards)
    tid, t = entry.turn(work, run.catalog, run.provider['base_url'], run.provider['experimental_bearer_token'],
                        text, prior, work / f'private{i}', thread, timeout=180)
    routes = []
    for delay in (.4, 1, 2, 4):
        time.sleep(delay)
        routes = [{k:v for k,v in r.items() if k!='provider_id'} for r in run.routes(tid)] if tid else []
        if len(routes) >= i: break
    ok = bool((not thread or tid == thread) and valid(t, prior+[text], routes))
    row = dict(code=code, index=i, seal=sha((D/'seal.json').read_bytes()), cards=cards,
               visible=text if i>1 else FACTS[job[0]]['start'], turn=t, routes=routes, ok=ok)
    put(dest, row)
    state.write_text(json.dumps(dict(work=str(work), thread=tid, prior=prior+[text])))
    out = private / 'blind'
    out.mkdir(exist_ok=True)
    (out / (code+'.md')).write_text(masked(code, batch+[row]))
    print(code, i, ok, t['duration_ms'], [r['status_code'] for r in routes], flush=True)

def verify():
    data = check(D/'key.json')
    threads, raw, host = set(), set(), set()
    count = complete = 0
    for code, job in data.items():
        batch = rows(code)
        if not batch: continue
        assert len(batch) <= 3
        start = batch[0]['turn']['thread_hash']
        if start:
            assert start not in threads
            threads.add(start)
        seq = []
        for n, r in enumerate(batch):
            assert r['code'] == code and r['index'] == n+1 and r['seal'] == sha((D/'seal.json').read_bytes())
            raw.add(f'{code}-{n+1}.json')
            cards = r['cards']
            if n:
                hp = D / 'host' / f'{code}-{n+1}.json'
                assert cards and read(hp) == cards
                host.add(hp.name)
                check_cards(cards, batch[:n])
            else:
                assert not cards
            seq.append(prompt(job, cards))
            assert r['visible'] == (seq[-1] if n else FACTS[job[0]]['start'])
            t = r['turn']
            assert r['ok'] == (t['thread_hash'] == start and valid(t, seq, r['routes']))
            assert r['ok'] or n+1 == len(batch)
            count += int(r['ok'])
        complete += int(batch[-1]['ok'])
        if (D/'blind').exists():
            assert (D/'blind'/(code+'.md')).read_text() == masked(code, batch)
    assert raw == {p.name for p in (D/'raw').glob('*.json')}
    assert host == {p.name for p in (D/'host').glob('*.json')}
    print(f'{len(threads)} distinct threads, {complete} with valid last turn, {count}/{len(raw)} valid turns, {len(host)} replies.')

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'seal':
        seal(sys.argv[2] if len(sys.argv)>2 else MODEL)
    elif mode == 'verify':
        verify()
    elif mode == 'launch':
        import run
        private = Path(sys.argv[2])
        jobs = check(private / 'key.json')
        assert sha(run.catalog.read_bytes()) == read(D/'seal.json')['catalog']
        i = int(sys.argv[3])
        codes = [list(jobs)[int(k)-1] if k.isdigit() else k for k in sys.argv[4:]]
        assert len(set(codes)) == len(codes) <= 2
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(lambda x: one(private, jobs, x, i), codes))
