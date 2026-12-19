"""Build anonymous reading copies, or check them against all public messages offline."""
import random
import sys

from probe import HERE, OLD, cases, digest, read, save

if not __debug__:
    raise SystemExit('Run without -O')


def source(kind):
    if kind == 'readback':
        rows = {}
        prompts = cases()
        for name in read(HERE / 'seal.json')['order']:
            turn = read(HERE / 'sessions' / (name + '.json'))['turn']
            rows[name] = dict(question=prompts[name.split('-')[0]], answer=turn['messages'])
        return rows
    source_dir = OLD / 'sessions/inquiry'
    rows = {p.stem: read(p)['turns'][0]['messages'] for p in sorted(source_dir.glob('*.json'))}
    assert len(rows) == 6
    return rows


def packet(kind, create):
    items = source(kind)
    keypath = HERE / (kind + '-key.json')
    out = HERE / (kind + '.json')
    if create:
        names = list(items)
        rng = random.SystemRandom()
        rng.shuffle(names)
        codes = rng.sample(range(1000, 9999), len(names))
        key = dict(zip(map(str, codes), names))
        save(out, {k: items[v] for k, v in key.items()})
        save(keypath, dict(key=key, sha256=digest(out)))
    saved = read(keypath)
    assert saved['sha256'] == digest(out)
    key = saved['key']
    assert len(key) == len(items) and set(key.values()) == set(items)
    assert read(out) == {k: items[v] for k, v in key.items()}
    print(kind, len(key), 'matched')


if __name__ == '__main__':
    for label in ('readback', 'host'):
        packet(label, sys.argv[1:] == ['build', label])
