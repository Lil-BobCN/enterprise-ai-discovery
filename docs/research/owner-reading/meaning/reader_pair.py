"""Build or check two local reader pages, using the original delivered bakery answer."""
import json
from pathlib import Path
import sys

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'daily'))
import pages
from study import sha

old = '机器由谁上料和看管？'
new = '最近一次装袋，袋里装的是什么？换成这台机器，哪些活还得人做，谁来做？'
questions = {'K': new, 'P': old}

def once(text, before, after):
    assert text.count(before) == 1
    return text.replace(before, after)

def stamp(parts):
    return sha(json.dumps(parts, ensure_ascii=False))

def render(letter):
    original = pages.segments('A')
    parts = [original[0], once(original[1], old, questions[letter])]
    text = pages.render('A')
    for before, after in [(' · A', ' · ' + letter), ("sample:'A'", f"sample:'{letter}'"),
                          ('试读-A.json', f'试读-{letter}.json')]:
        assert text.count(before) == (2 if before == ' · A' else 1)
        text = text.replace(before, after)
    text = once(text, old, questions[letter])
    text = once(text, stamp(original), stamp(parts))
    text = once(text, '还有什么没弄清？什么情况会让你改主意？',
                '请按你的理解回答顾问的第三问。拿不准的地方，也可以照实写。')
    return text, parts

def verify():
    expected = {}
    for letter in questions:
        text, parts = render(letter)
        path = D / 'reading' / f'{letter}.html'
        if sys.argv[1:] == ['build']:
            path.parent.mkdir(exist_ok=True)
            path.write_text(text)
        assert path.read_text() == text
        expected[letter] = sha(json.dumps([p.replace('**', '') for p in parts],
                                         ensure_ascii=False, separators=(',', ':')))
    print('Both pages match the original with only the specified changes.')
    if sys.argv[1:] == ['build']:
        return
    records = json.loads((D / 'preview.json').read_text())
    assert len(records) == 4
    assert {(r['sheet'], r['width']) for r in records} == {(s,w) for s in questions for w in (390,1280)}
    for r in records:
        assert r['screen'] == r['copy'] == expected[r['sheet']] and r['segments'] == 2
        assert all(r[k] for k in ['fit','one','blankBlocked','locked','stored','savedFileChecked'])
        assert r['filename'] == '试读-' + r['sheet'] + '.json'
    print('4 browser checks match both replies, copy selections and saved records.')

if __name__ == '__main__':
    verify()
