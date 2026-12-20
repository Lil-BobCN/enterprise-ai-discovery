from pathlib import Path
root = Path(__file__).parent
required = ['README.md','host.md','reveal.md','sessions/simulated-record.md','sessions/real/plain.json','sessions/real/recheck.json','sessions/real/notes.json','real-summary.md','reader.html']
for f in required:
    p = root / f
    assert p.exists() and p.stat().st_size > 0, f
html = (root/'reader.html').read_text()
assert '无网络' in (root/'README.md').read_text()
print('advisor-corrections prototype files: OK')

for f in ['sessions/real/plain.json','sessions/real/recheck.json','sessions/real/notes.json']:
    d = __import__('json').loads((root/f).read_text()); assert len(d['turns']) == 7
assert '完整连续实答' in (root/'reader.html').read_text()
