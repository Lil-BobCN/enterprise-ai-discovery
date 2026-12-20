from pathlib import Path
root = Path(__file__).parent
required = ['README.md','host.md','reveal.md','sessions/simulated-record.md','reader.html']
for f in required:
    p = root / f
    assert p.exists() and p.stat().st_size > 0, f
html = (root/'reader.html').read_text()
assert '无网络' in (root/'README.md').read_text()
print('advisor-corrections prototype files: OK')
