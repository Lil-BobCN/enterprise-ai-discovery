"""Check the six input/event pairs and their readable transcript offline."""
import hashlib
import json
from datetime import datetime
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'runs.json').read_text(encoding='utf-8'))
assert manifest['plan'] == '4b15b49e047af46e6bdca244ce0e3047b5d96dbb'
assert [run['sample'] for run in manifest['runs']] == list('abcdef')
threads = set()
last = None
transcript = ['# 直接聊天首答原文', '', '下文逐字取自六个独立会话，题目是模拟口述。标题和分隔线为阅读时所加。', '']
for run in manifest['runs']:
    name = run['sample']
    prompt = (root.parent / 'inputs' / (name + '.txt')).read_bytes()
    raw = (root / (name + '.jsonl')).read_bytes()
    assert hashlib.sha256(prompt).hexdigest() == run['input_sha256'], name
    assert hashlib.sha256(raw).hexdigest() == run['events_sha256'], name
    start, end = (datetime.fromisoformat(run[k]) for k in ('started_utc', 'ended_utc'))
    assert (last is None or last <= start) and start <= end, name
    last = end
    assert run['exit'] == 0 and run['workdir_still_empty'], name
    events = [json.loads(line) for line in raw.splitlines()]
    assert [e['type'] for e in events] == [
        'thread.started', 'turn.started', 'item.completed', 'turn.completed'], name
    assert [e.get('item', {}).get('type', e['type']) for e in events] == run['events']
    threads.add(events[0]['thread_id'])
    item = events[2]['item']
    assert item['type'] == 'agent_message' and item['phase'] == 'final_answer'
    assert item['text'].strip(), name
    transcript.extend([f'## {name}　[输入](../inputs/{name}.txt) · [事件原件]({name}.jsonl)',
                       '', item['text'], '', '---', ''])
assert len(threads) == 6
assert (root / 'answers.md').read_text(encoding='utf-8') == '\n'.join(transcript)
print('已核对 6 份输入、6 个独立会话、6 份单轮原答及其展示。')
