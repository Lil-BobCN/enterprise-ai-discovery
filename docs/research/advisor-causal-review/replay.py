"""Inspect one contrast at a time. No network, scoring or model calls."""
import argparse

from packet import packet
from probe import HERE, OLD, cases, check, manifest, read


def display(name, prompt, messages):
    print(f'\n----- {name} -----\n{prompt}')
    for m in messages:
        print(m['text'])


def new(groups):
    _, prompts = manifest()
    labels = {v: k for k, v in read(HERE / 'readback-key.json')['key'].items()}
    for repeat in (1, 2):
        for condition in groups:
            name = f'{condition}-{repeat}'
            row = read(HERE / 'sessions' / (name + '.json'))
            check(row, prompts[condition], name)
            display(name + ' / ' + labels[name], cases()[condition], row['turn']['messages'])


def historical(batch, names):
    inputs = read(OLD / batch / 'cases.json')
    for name in names:
        for repeat in (1, 2):
            path = OLD / 'sessions' / batch / f'{name}-{repeat}.json'
            row = read(path)
            display(path.stem, inputs[row['case']][1][0], row['turns'][0]['messages'])


def examples():
    # 1..46 marked on time, 47 and 48 closed late, 49 and 50 still open/unaccepted.
    # No additional ordering between closing and acceptance has been stipulated.
    dashboard = set(range(1, 47))
    for count in range(44, 49):
        print('按期验收', count, '实际比例', f'{count * 2}%', '达到门槛', count >= 45)
    differences = set()
    for timely_in_late_closures in range(3):
        n = timely_in_late_closures
        accepted = set(range(1, 45 - n)) | set(range(47, 47 + n))
        assert len(accepted) == 44 and max(accepted) <= 48
        extra, missing = dashboard - accepted, accepted - dashboard
        differences.add((len(extra), len(missing)))
        print('总数不变。看板及时但验收未及时的编号', sorted(extra),
              '验收及时但看板未及时的编号', sorted(missing))
    assert differences == {(2, 0), (3, 1), (4, 2)}


if __name__ == '__main__':
    choices = {'award': ['N', 'RN', 'NT', 'RNT'], 'threshold': ['RNT', 'exact', 'bound'],
               'music': ['unknown', 'hold', 'allow']}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('contrast', choices=[*choices, 'host', 'print', 'refund', 'access', 'examples'])
    arg = parser.parse_args().contrast
    if arg in choices:
        packet('readback', False)
        new(choices[arg])
    elif arg == 'host':
        packet('host', False)
        actual = read(OLD / 'inquiry/round2.json')
        for code, name in read(HERE / 'host-key.json')['key'].items():
            display(code + ' / ' + name, read(OLD / 'inquiry/cases.json')['opening'],
                    read(HERE / 'host.json')[code])
            print('实发', *actual[name])
    elif arg == 'print':
        historical('handoff', [f'print-{v}-{r}-{p}-plain' for v in ('new', 'plain')
                               for r in (1, 2) for p in ('full', 'first')])
    elif arg == 'refund':
        historical('prototype', [f'refund-{v}-{p}-plain' for v in ('long', 'short', 'lead')
                                 for p in ('paragraph', 'first')])
    elif arg == 'access':
        historical('access', [f'ask0-{v}' for v in 'ABCD'])
    else:
        examples()
