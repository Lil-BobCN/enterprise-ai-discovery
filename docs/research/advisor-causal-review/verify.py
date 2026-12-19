"""Offline integrity check for this diagnostic review. No grading or model calls."""
from datetime import datetime
import subprocess
import sys

from probe import HERE, OLD, digest, read

if not __debug__:
    raise SystemExit('请勿用 -O 跳过检查')


def main():
    expected = {}
    for line in (HERE / 'SHA256SUMS').read_text().splitlines():
        checksum, path = line.split('  ', 1)
        assert path not in expected
        expected[path] = checksum
    files = [p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts
             and p.name not in ('SHA256SUMS', '.DS_Store')]
    files.append(HERE.with_suffix('.md'))
    actual = {str(p.relative_to(HERE.parent)): digest(p) for p in files}
    assert actual == expected, '本次研究的文件名或内容发生变化'
    for script in ('probe.py', 'packet.py', 'source/source.py'):
        subprocess.run([sys.executable, '-B', str(HERE / script)], check=True)
    seen = {read(p)['turns'][0]['thread_hash'] for p in (OLD / 'sessions').glob('*/*.json')}
    assert len(seen) == 142
    for directory in (HERE, HERE / 'source'):
        seal = read(directory / 'seal.json')
        last = datetime.fromisoformat(seal['utc'])
        for name in seal['order']:
            turn = read(directory / 'sessions' / (name + '.json'))['turn']
            assert turn['thread_hash'] not in seen
            seen.add(turn['thread_hash'])
            assert last <= datetime.fromisoformat(turn['start']) <= datetime.fromisoformat(turn['end'])
            last = datetime.fromisoformat(turn['end'])
    assert len(seen) == 164
    print('22 new sessions in sealed order, distinct from 142 historical sessions. SHA256SUMS verified.')


if __name__ == '__main__':
    main()
