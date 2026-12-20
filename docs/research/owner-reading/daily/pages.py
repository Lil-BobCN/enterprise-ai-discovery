"""Regenerate four offline reader sheets from delivered messages. No network."""
import html
import json
import re
import sys
import study as s

SHEETS = {'A':('N963',1), 'B':('N590',2), 'C':('N546',2), 'D':('N904',2)}

def segments(letter):
    code, count = SHEETS[letter]
    batch = s.rows(code)[:count]
    assert len(batch) == count and all(r['ok'] for r in batch)
    assert all([m['phase'] for m in r['turn']['messages']] == ['final_answer'] for r in batch)
    return [v for row in batch for v in (row['visible'],s.words(row))]

def render(letter):
    parts = segments(letter)
    blocks = []
    for i, text in enumerate(parts):
        safe = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', html.escape(text))
        assert '**' not in safe
        blocks.append('<h2>'+('回答' if i%2 else '店主')+'</h2><div class="speech">'+safe+'</div>')
    return (s.D/'reader.template').read_text().replace('@@id@@',letter).replace('@@blocks@@','\n'.join(blocks)).replace(
        '@@stamp@@',s.sha(json.dumps(parts,ensure_ascii=False)))

if __name__=='__main__':
    for letter in SHEETS:
        p = s.D/'reading'/f'{letter}.html'
        if sys.argv[1:] == ['build']:
            p.write_text(render(letter))
        assert p.read_text() == render(letter)
    assert (s.D/'reading/bakery.md').read_text() == s.masked('N963',s.rows('N963')[:1])
    print('4 pages and the first reading match the recorded messages.')
