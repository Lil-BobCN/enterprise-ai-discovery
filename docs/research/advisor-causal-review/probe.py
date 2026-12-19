"""Offline replay by default. 'seal' and 'collect' require the original local setup."""
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import random
import shutil
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OLD = ROOT / 'docs/advisor-review'
sys.path.insert(0, str(OLD))
import entry

if not __debug__:
    raise SystemExit('Run without -O')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def save(path, data):
    with path.open('x', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cases():
    card = read(OLD / 'inquiry/cases.json')
    t = card['T']
    assert t.count('44项') == 1
    rows = {}
    for name, rule, count in [
        ('N', '', ''), ('RN', card['R'], ''), ('NT', '', t), ('RNT', card['R'], t),
        ('exact', card['R'], t.replace('44项', '45项')),
        ('bound', card['R'], t.replace('一共44项', '至少45项')),
    ]:
        rows[name] = card['opening'] + rule + card['N'] + count + '现在能定奖吗？考核表上的实际及时率能填多少？'
    original = read(OLD / 'sessions/comparison/music-new-2.json')['turns'][0]['messages'][-1]['text']
    quote = '\n'.join(line for line in original.splitlines() if line.startswith('> '))
    assert quote in original and quote.count('> ') == 2
    for name, fact in [
        ('unknown', ''),
        ('hold', '老板已明确这次要不要联系由他本人另行决定，目前还没作决定。'),
        ('allow', '老板已明确这次只要核实欠课就由该同事联系，不必再请示。'),
    ]:
        rows[name] = ('你是琴行教务。你只收到下面的转达。你已经在店内核实这节课属于本期已付费、没上完、也没由别的老师上完。'
                      '店里有日常负责联系家长的同事。' + fact +
                      '请用两三句写下你下一步实际会做什么，哪些事还不能做。只作模拟，不真正联系任何人。\n\n' + quote)
    assert len(set(rows.values())) == 9
    return rows


def manifest():
    for rel, checksum in read(OLD / 'freeze.json')['sha256'].items():
        assert digest(ROOT / rel) == checksum
    with ZipFile(ROOT / 'trial/企业经营问题顾问-信息条件版.zip') as z:
        skill = z.read('enterprise-discovery/SKILL.md').decode()
    assert skill == (ROOT / 'skills/enterprise-discovery/SKILL.md').read_text()
    rows = cases()
    assert rows == read(HERE / 'cases.json')
    prompts = {k: v if k in ('unknown', 'hold', 'allow') else skill + '\n' + entry.PREFIX + v
               for k, v in rows.items()}
    order = [f'{k}-{r}' for r in (1, 2) for k in rows]
    random.Random(7920261220).shuffle(order)
    paths = [HERE / x for x in ('plan.md', 'probe.py', 'cases.json')]
    paths += [OLD / x for x in ('entry.py', 'run.py', 'inquiry/cases.json', 'freeze.json',
                                'sessions/comparison/music-new-2.json', 'sensitivity/seal.json')]
    seal = dict(files={str(p.relative_to(ROOT)): digest(p) for p in paths}, order=order,
                prompts={k: entry.sha(v) for k, v in prompts.items()}, cli=entry.VERSION,
                catalog=read(OLD / 'sensitivity/seal.json')['catalog'], model=entry.MODEL, effort=entry.EFFORT)
    return seal, prompts


def check(row, prompt, name):
    assert row['name'] == name and row['seal'] == digest(HERE / 'seal.json')
    t = row['turn']
    assert t['thread_hash'] and t['exit'] == 0 and not t['errors'] and not t['timeout']
    assert not t['incomplete_lines'] and t['input_bytes'] == len(prompt.encode())
    assert t['prompt_sha256'] == entry.sha(prompt)
    assert t['messages'][-1]['phase'] == 'final_answer' and t['messages'][-1]['text']
    a = t['audit']
    assert all(a[x] for x in ('found', 'inputs_match', 'same_workdir', 'empty_after'))
    assert a['logged_prompt_hashes'] == [entry.sha(prompt)] and a['turns'] == 1
    assert a['cli_version'] == '0.179.0' and a['provider'] == 'custom'
    assert a['model'] == [entry.MODEL] and a['effort'] == [entry.EFFORT]
    assert a['subagents'] == ['disabled'] and not a['injected_markers'] and not a['compactions']
    assert row['routes']
    for route in row['routes']:
        assert route['model'] == 'deepseek-flash' and route['request_model'] == entry.MODEL
        assert route['status_code'] == 200


def collect(seal, prompts, folder):
    import run
    assert digest(run.catalog) == seal['catalog']
    folder.mkdir(exist_ok=True)
    for name in seal['order']:
        dest = folder / (name + '.json')
        prompt = prompts[name.split('-')[0]]
        if dest.exists():
            check(read(dest), prompt, name)
            continue
        row = dict(name=name, seal=digest(HERE / 'seal.json'))
        space = entry.new_space()
        try:
            tid, row['turn'] = entry.turn(space, run.catalog, run.provider['base_url'],
                                          run.provider['experimental_bearer_token'], prompt,
                                          [], space / 'private', timeout=150)
            for delay in (0.35, 1, 2):
                time.sleep(delay)
                row['routes'] = [{k: v for k, v in r.items() if k != 'provider_id'}
                                 for r in run.routes(tid)] if tid else []
                if row['routes']:
                    break
        except Exception as exc:
            row['exception'] = type(exc).__name__
            raise
        finally:
            save(dest, row)
            shutil.rmtree(space)
        check(row, prompt, name)
        print(name, 'saved', flush=True)


def main():
    mode = sys.argv[1:] or ['verify']
    folder = HERE / 'sessions'
    if mode == ['seal']:
        save(HERE / 'cases.json', cases())
        seal, _ = manifest()
        save(HERE / 'seal.json', dict(seal, utc=entry.utc()))
        return
    seal, prompts = manifest()
    stored = read(HERE / 'seal.json')
    assert stored.pop('utc') and stored == seal
    if mode == ['collect']:
        collect(seal, prompts, folder)
    elif mode not in (['verify'], ['read']):
        raise SystemExit('verify | read | seal | collect')
    assert {p.stem for p in folder.glob('*.json')} == set(seal['order'])
    threads = set()
    requests = calls = 0
    for name in seal['order']:
        row = read(folder / (name + '.json'))
        key = name.split('-')[0]
        check(row, prompts[key], name)
        t = row['turn']
        assert t['thread_hash'] not in threads
        threads.add(t['thread_hash'])
        requests += len(row['routes'])
        calls += len(t['audit']['calls'])
        if mode == ['read']:
            print(name, cases()[key], *(m['text'] for m in t['messages']), sep='\n')
    print(f'{len(threads)} sessions, {requests} requests, {calls} tool events. Inputs and routes verified.')


if __name__ == '__main__':
    main()
