"""Read the real terminal captures. No terminal, networking or model required."""
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
def read(path):
    return json.loads(path.read_text())
def norm(text):
    return ''.join(text.replace('**','').split()).replace('•','')
def check(folder):
    row=read(here.parent/'raw/V158-1.json')
    first,*_,last=row['turn']['messages']
    assert first['phase']=='commentary' and last['phase']=='final_answer'
    assert 'M44,15:59' in row['visible'] and 'M44,16:00,15:30' in row['visible']
    assert any('M44,15:59' in x.get('output','') for x in row['tools'])
    assert 'M44—M48 都是在 16:20' in last['text']
    for name in ('both','only-final'):
        case=folder/name
        run=read(case/'run.json')
        order=['request','before']
        if name=='both':
            order.extend(['commentary.release','first-delta','commentary.done','before-final','copied'])
        order.extend(['final_answer.release','final-delta','final_answer.done','final-done','response.completed','complete'])
        if run['events'][-1]['event']=='warning':order.append('warning')
        assert run['final_only']==(name=='only-final')
        assert [x['event'] for x in run['events']]==order
        assert all(a['ms']<b['ms'] for a,b in zip(run['events'],run['events'][1:]))
        for label in order:
            if not (case/(label+'.json')).exists():
                assert '.' in label or label in ('request','copied')
                continue
            rows=read(case/(label+'.json'))
            assert len(rows)==run['height']==44 and run['width']==104
            visible=norm(''.join(rows))
            early=name=='both' and label!='before'
            late=order.index(label)>order.index('final_answer.release')
            assert (norm(first['text']) in visible)==early
            assert ('92%' in visible)==early
            assert (norm(last['text'].splitlines()[0]) in visible)==late
            assert ('86%' in visible)==late
            if label=='before-final':
                copied=next(e['text'] for e in run['events'] if e['event']=='copied')
                assert copied in '\n'.join(rows) and norm(copied)==norm(first['text'])
        print(name,run['codex'],run['tmux'],'OK')

if __name__=='__main__':
    check(Path(sys.argv[1]) if sys.argv[1:] else here/'screens')
