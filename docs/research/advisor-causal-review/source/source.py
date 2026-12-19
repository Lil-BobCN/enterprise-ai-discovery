"""Second diagnostic batch. Reuse the sealed runner with a separate set of inputs."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import probe


def source_cases():
    card = probe.read(probe.OLD / 'inquiry/cases.json')
    rn = probe.cases()['RN']
    clause = card['S']
    other = clause.replace('保养队在系统点关闭', '商场逐项验收通过')
    assert clause != other and rn.count(card['N']) == 1
    return {k: rn.replace(card['N'], card['N'] + v) for k, v in [('close', clause), ('accept', other)]}


def main():
    mode = sys.argv[1:] or ['verify']
    parent, original = probe.manifest()
    frozen = probe.read(HERE.parent / 'seal.json')
    assert frozen.pop('utc') and frozen == parent
    rng = ['close-1', 'accept-1', 'accept-2', 'close-2']
    base = probe.cases()['RN']
    prefix = original['RN'].removesuffix(base)
    assert prefix + base == original['RN']
    prompts = {k: prefix + v for k, v in source_cases().items()}
    if mode == ['seal']:
        probe.save(HERE / 'cases.json', source_cases())
    assert source_cases() == probe.read(HERE / 'cases.json')
    files = ['source.py', 'plan.md', 'cases.json', '../seal.json']
    seal = dict(files={k: probe.digest(HERE / k) for k in files}, order=rng,
                prompts={k: probe.entry.sha(v) for k, v in prompts.items()},
                **{k: parent[k] for k in ('cli', 'catalog', 'model', 'effort')})
    if mode == ['seal']:
        probe.save(HERE / 'seal.json', dict(seal, utc=probe.entry.utc()))
        return
    stored = probe.read(HERE / 'seal.json')
    assert stored.pop('utc') and stored == seal
    # collect/check take the seal relative to the batch directory. Keep OLD and ROOT fixed.
    probe.HERE = HERE
    folder = HERE / 'sessions'
    if mode == ['collect']:
        probe.collect(seal, prompts, folder)
    elif mode not in (['verify'], ['read'], ['packet']):
        raise SystemExit('verify | read | seal | collect | packet')
    assert {p.stem for p in folder.glob('*.json')} == set(rng)
    threads = {probe.read(p)['turn']['thread_hash'] for p in (HERE.parent / 'sessions').glob('*.json')}
    rows = {}
    requests = calls = 0
    for name in rng:
        row = probe.read(folder / (name + '.json'))
        key = name.split('-')[0]
        probe.check(row, prompts[key], name)
        turn = row['turn']
        assert turn['thread_hash'] not in threads
        threads.add(turn['thread_hash'])
        requests += len(row['routes'])
        calls += len(turn['audit']['calls'])
        rows[name] = dict(question=source_cases()[key], answer=turn['messages'])
        if mode == ['read']:
            print(name, rows[name]['question'], *(m['text'] for m in turn['messages']), sep='\n')
    print(f'{len(rows)} sessions, {requests} requests, {calls} tool events. Inputs and routes verified.')
    path = HERE / 'readback.json'
    keypath = HERE / 'readback-key.json'
    if mode == ['packet']:
        random = probe.random.SystemRandom()
        codes = random.sample(range(1000, 9999), len(rows))
        random.shuffle(rng)
        key = dict(zip(map(str, codes), rng))
        probe.save(path, {k: rows[v] for k, v in key.items()})
        probe.save(keypath, dict(key=key, sha256=probe.digest(path)))
    if mode != ['collect']:
        saved = probe.read(keypath)
        assert probe.digest(path) == saved['sha256']
        key = saved['key']
        assert len(key) == len(rows) and set(key.values()) == set(rows)
        assert probe.read(path) == {k: rows[v] for k, v in key.items()}
        print('4 reading copies matched')


if __name__ == '__main__':
    main()
