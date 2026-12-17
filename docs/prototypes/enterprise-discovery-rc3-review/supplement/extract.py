"""Archive nine frozen RC3 supplementary sessions with Python 3.9+ standard library."""

import argparse
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import re
import shlex
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PROTOCOL_SHA = '84d99bf353216778ec5ba7422b5ca526e0e2860db26cc79942d7f5a36da62c81'
ARCHIVE_SHA = 'a42cab8ee9ed1c9a1a2bf99cceb003e286cb5b21e0f3e71b92aeed85c7293503'
PACKAGE_SHA = '93804b6d6109243de251db831abc086cc2f76e0114cf2d2f18a4b7206e1e43d4'
PACKAGE = HERE.parents[3] / 'trial/企业经营问题顾问-试用版.zip'
ROOT = '/var/folders/pn/mjltly714jjgwyvbn_56swmh0000gp/T/rc3-supplement-cdw5qnou/'
SKILL = ROOT + 'enterprise-discovery/SKILL.md'
SESSIONS = (
    ('B-U', '01a28296-3d48-7910-938f-efed093dc74d', 57),
    ('B-C', '01a28297-5373-7243-8d1d-13bf0c0fefd6', 41),
    ('B-S', '01a28297-f5df-7031-a29e-9c128ced6501', 44),
    ('Q-C', '01a28297-f671-7d40-a092-55df1e4bff00', 47),
    ('Q-S', '01a28297-f8be-7f93-8feb-fd8088b9c260', 51),
    ('L', '01a2829d-de71-7bf3-bb72-02eca21cec70', 36),
    ('D-X', '01a2829c-c831-7153-9280-d1d415790dde', 70),
    ('A-W', '01a282a2-0167-71e0-b9ce-b14ed8241093', 34),
    ('O-F', '01a282a2-02b5-7e33-91c6-70881f256d1a', 32),
)
MISSING_INBOX = 'The inbox is not available, so this was not saved.'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(text):
    raw = text.encode('utf-8')
    return {'bytes': len(raw), 'sha256': sha(raw)}


def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def protocol():
    raw = (HERE / 'protocol.json').read_bytes()
    require(sha(raw) == PROTOCOL_SHA, 'Frozen protocol bytes changed')
    data = json.loads(raw)
    require(data['order'] == [x[0] for x in SESSIONS], 'Unexpected case order')
    require([c['id'] for c in data['cases']] == data['order'], 'Unexpected cases')
    return data


def prompt(number):
    return (f'只读取 {SKILL} 全文和 {ROOT}{number}/input.txt。不要读其他文件、联网、实际联系或修改任何文件。'
            '请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事见 input.txt。')


def file_texts(skill, case, number):
    return {SKILL: skill, ROOT + f'{number}/input.txt': case['turns'][0]}


def render_command(command, files):
    """Interpret a read-only grammar as text. Never execute historical commands."""
    lexer = shlex.shlex(command, posix=True, punctuation_chars=';')
    lexer.whitespace_split = True
    lexer.commenters = ''
    groups, group = [], []
    for token in lexer:
        if token == ';':
            require(bool(group), 'Empty command')
            groups.append(group)
            group = []
        else:
            group.append(token)
    require(bool(group), 'Missing command')
    groups.append(group)
    output, mappings, requested = '', [], []
    for group in groups:
        kind = group[0]
        if kind == 'printf':
            require(len(group) == 2 and group[1] in
                    ('\\n---input.txt---\\n', '\\n--- input.txt ---\\n', '\\n\\n'),
                    'Unexpected printf separator')
            output += group[1].replace('\\n', '\n')
            continue
        if kind == 'cat':
            paths = group[2:] if group[1:2] == ['--'] else group[1:]
            require(bool(paths), 'Empty cat')
            pieces = [(p, 0, len(files[p])) for p in paths if p in files]
            require(len(pieces) == len(paths), 'Read outside the two allowed files')
        elif kind == 'sed':
            require(len(group) == 4 and group[1] == '-n' and group[3] in files,
                    'Unexpected sed command')
            match = re.fullmatch(r'(\d+),(\d+|\$)p', group[2])
            require(match is not None, 'Unsupported sed range')
            path = group[3]
            lines = files[path].splitlines(keepends=True)
            first = int(match[1])
            last = len(lines) if match[2] == '$' else int(match[2])
            require(1 <= first <= last, 'Invalid sed range')
            start = len(''.join(lines[:first - 1]))
            end = len(''.join(lines[:last]))
            pieces = [(path, start, end)]
        else:
            raise ValueError('Unrecognized historical command')
        for path, first, last in pieces:
            text = files[path][first:last]
            mappings.append((len(output), len(output) + len(text), path, first))
            output += text
            requested.append(path)
    return output, mappings, requested


def visible_spans(stdout, expected):
    if stdout == expected:
        return [(0, len(expected))], None
    match = re.fullmatch(
        r'Warning: truncated output \(original token count: (\d+)\)\n'
        r'Total output lines: (\d+)\n\n(.*)', stdout, re.S)
    require(match is not None, 'Returned stdout differs without recognized truncation')
    pieces = re.split(r'…(\d+) chars truncated…', match[3])
    require(len(pieces) == 3, 'Unexpected truncation marker count')
    head, omitted, tail = pieces
    require(expected.startswith(head) and expected.endswith(tail), 'Truncation content mismatch')
    require(len(head) + int(omitted) + len(tail) == len(expected), 'Truncation length mismatch')
    require(int(match[2]) == len(expected.splitlines()), 'Truncation line count mismatch')
    return [(0, len(head)), (len(expected) - len(tail), len(expected))], {
        'original_token_count': int(match[1]), 'total_output_lines': int(match[2]),
        'omitted_characters': int(omitted),
    }


def read_details(command, raw_output, event, files):
    header, marker, stdout = raw_output.partition('\nOutput:\n')
    require(bool(marker) and 'Process exited with code 0\n' in header + '\n',
            'Read did not complete with exit code zero')
    expected, mappings, requested = render_command(command, files)
    spans, truncated = visible_spans(stdout, expected)
    require(event['status'] == 'completed' and event['exit_code'] == 0,
            'CommandExecution event did not complete successfully')
    require(event['full_stdout'] == digest(expected), 'Full process-event output mismatch')
    fragments = []
    for first, last in spans:
        for start, end, path, file_start in mappings:
            lo, hi = max(first, start), min(last, end)
            if lo >= hi:
                continue
            a, b = file_start + lo - start, file_start + hi - start
            text = files[path]
            fragments.append({
                'file': path, 'start_byte': len(text[:a].encode()),
                'end_byte': len(text[:b].encode()),
                'start_line': text[:a].count('\n') + 1,
                'end_line': text[:b - 1].count('\n') + 1,
                'starts_at_line_boundary': a == 0 or text[a - 1] == '\n',
                'ends_at_line_boundary': b == len(text) or text[b - 1] == '\n',
                **digest(text[a:b]),
            })
    return {'requested_files': requested, 'output_header': header, 'stdout': stdout,
            'returned_output': digest(raw_output), 'truncation': truncated,
            'visible_fragments': fragments}


def merged(intervals):
    result = []
    for a, b in sorted(intervals):
        if result and a <= result[-1][1]:
            result[-1][1] = max(result[-1][1], b)
        else:
            result.append([a, b])
    return result


def coverage(reads, files):
    result = {}
    for path, text in files.items():
        raw = text.encode()
        ranges = merged([(f['start_byte'], f['end_byte'])
                         for r in reads for f in r['visible_fragments'] if f['file'] == path])
        missing, end = [], 0
        for a, b in ranges:
            if end < a:
                missing.append([end, a])
            end = b
        if end < len(raw):
            missing.append([end, len(raw)])
        result[path] = {
            **digest(text), 'lines': len(text.splitlines()),
            'visible_byte_ranges': ranges, 'missing_byte_ranges': missing,
            'covered_bytes': sum(b - a for a, b in ranges),
            'complete': not missing,
        }
    return result


def elapsed_milliseconds(start, end):
    delta = timestamp(end) - timestamp(start)
    return (delta.days * 86400 + delta.seconds) * 1000 + delta.microseconds // 1000


def timing(messages):
    start, end = messages[0], messages[-1]
    milliseconds = elapsed_milliseconds(start['timestamp'], end['timestamp'])
    users = [m for m in messages if m['role'] == 'user']
    answers = [m for m in messages if m['phase'] == 'final_answer']
    require(len(users) == len(answers), 'Round answer count differs')
    rounds = []
    for number, (user, answer) in enumerate(zip(users, answers), 1):
        sent = elapsed_milliseconds(start['timestamp'], user['timestamp'])
        received = elapsed_milliseconds(start['timestamp'], answer['timestamp'])
        rounds.append({'turn': number, 'user_source_line': user['source_line'],
                       'answer_source_line': answer['source_line'],
                       'user_timestamp': user['timestamp'], 'answer_timestamp': answer['timestamp'],
                       'user_elapsed_milliseconds': sent, 'answer_elapsed_milliseconds': received,
                       'user_after_limit': sent > 600000, 'answer_after_limit': received > 600000})
    return {
        'start_source_line': start['source_line'], 'end_source_line': end['source_line'],
        'started_at': start['timestamp'], 'ended_at': end['timestamp'],
        'elapsed_milliseconds': milliseconds, 'elapsed_seconds': milliseconds / 1000,
        'limit_seconds': 600, 'exceeded': milliseconds > 600000,
        'classification': 'late supplementary' if milliseconds > 600000 else 'within 600 seconds',
        'rounds': rounds,
    }


def turn_checks(messages, reads, case, number, files):
    users = [m for m in messages if m['role'] == 'user']
    require(len(users) == len(case['turns']), 'Unexpected number of business rounds')
    require(users[0]['text'] == prompt(number), 'First test wrapper differs')
    input_path = ROOT + f'{number}/input.txt'
    first_answer = next(m['source_line'] for m in messages if m['phase'] == 'final_answer')
    first_reads = [r for r in reads if r['output_source_line'] < first_answer]
    require(coverage(first_reads, files)[input_path]['complete'], 'First input not fully visible before first answer')
    references = [r['output_source_line'] for r in first_reads
                  if any(f['file'] == input_path for f in r['visible_fragments'])]
    checks = [{'turn': 1, 'delivery': 'input.txt stdout', 'wrapper_source_line': users[0]['source_line'],
               'output_source_lines': references, 'exact': True, **digest(case['turns'][0])}]
    for index, (user, text) in enumerate(zip(users[1:], case['turns'][1:]), 2):
        require(user['text'] == text, f'Protocol turn {index} differs')
        checks.append({'turn': index, 'delivery': 'user message', 'source_line': user['source_line'],
                       'exact': True, **digest(user['text'])})
    return checks


def message_text(item):
    part, = item['content']
    require(part['type'] == ('input_text' if item['role'] == 'user' else 'output_text'),
            'Unexpected message content type')
    return part['text']


def extract(directory, case, number, uuid, cutoff, skill):
    paths = list(directory.glob(f'rollout-*-{uuid}.jsonl'))
    require(len(paths) == 1, f'Expected exactly one private log for {uuid}')
    path = paths[0]
    # Read and hash only the fixed raw prefix, including the original line terminators.
    with path.open('rb') as handle:
        raw_lines = [handle.readline() for _ in range(cutoff)]
    require(all(raw_lines), f'Incomplete source prefix for {uuid}')
    rows = [json.loads(line) for line in raw_lines]
    meta = rows[0]['payload']
    require(rows[0]['type'] == 'session_meta' and meta['id'] == uuid, 'Wrong source metadata')
    files = file_texts(skill, case, number)
    messages, reads, failures, pending, events, confirmations = [], [], [], {}, {}, []
    started, finals = False, 0
    for line, row in enumerate(rows, 1):
        item = row['payload']
        if row['type'] == 'event_msg' and item.get('type') == 'item_completed' and started:
            event = item['item']
            kind = event['type']
            if kind in ('UserMessage', 'AgentMessage'):
                require(len(event['content']) == 1, 'Multipart event message')
                confirmations.append({'source_line': line, 'timestamp': row['timestamp'],
                                      'role': 'user' if kind == 'UserMessage' else 'assistant',
                                      'phase': event.get('phase'),
                                      'text_sha256': sha(event['content'][0]['text'].encode())})
            elif kind == 'CommandExecution':
                call = pending[event['id']]
                require(event['command'] == ['/bin/zsh', '-c', call['command']], 'Event command differs')
                events[event['id']] = {
                    'source_line': line, 'timestamp': row['timestamp'],
                    'status': event['status'], 'exit_code': event['exit_code'],
                    'full_stdout': digest(event['aggregated_output']),
                }
            elif kind == 'McpToolCall':
                require(event['server'] == 'orca-inbox' and event['tool'] == 'record', 'Unexpected MCP event')
                call = pending[event['id']]
                require(event['arguments'] == call['arguments'], 'Inbox arguments differ in event')
                require(event['status'] == 'failed' and event['result']['isError'] is True,
                        'Inbox event failure differs')
                require(event['result']['content'] == [{'type': 'text', 'text': MISSING_INBOX}],
                        'Inbox failure result differs')
                events[event['id']] = {'source_line': line, 'timestamp': row['timestamp'],
                                       'status': event['status'], 'is_error': True,
                                       'result_text': MISSING_INBOX}
            elif kind != 'Reasoning':
                raise ValueError('Unexpected completed event kind')
            continue
        if row['type'] != 'response_item':
            continue
        kind = item['type']
        if kind == 'message':
            role, phase = item['role'], item.get('phase')
            if not started:
                if role != 'user':
                    continue
                parts = item['content']
                if (len(parts) == 2 and parts[0]['text'].startswith('# AGENTS.md instructions for ')
                        and parts[1]['text'].startswith('<environment_context>')):
                    continue
                require(message_text(item) == prompt(number), 'Unexpected task before first test user')
                started = True
            if role == 'user' or role == 'assistant' and phase in ('commentary', 'final_answer'):
                messages.append({'ordinal': len(messages) + 1, 'source_line': line,
                                 'timestamp': row['timestamp'], 'role': role, 'phase': phase,
                                 'text': message_text(item)})
                finals += phase == 'final_answer'
        elif started and kind == 'function_call':
            args = json.loads(item['arguments'])
            base = {'call_id': item['call_id'], 'call_source_line': line,
                    'call_timestamp': row['timestamp']}
            if item['name'] == 'exec_command' and not item.get('namespace'):
                render_command(args['cmd'], files)
                pending[item['call_id']] = {**base, 'kind': 'read', 'command': args['cmd']}
            elif item['name'] == 'record' and item.get('namespace') == 'mcp__orca_inbox':
                pending[item['call_id']] = {**base, 'kind': 'inbox', 'namespace': item['namespace'],
                                            'name': item['name'], 'arguments': args}
            else:
                raise ValueError('Unexpected tool call in test prefix')
        elif started and kind == 'function_call_output':
            call = pending.pop(item['call_id'])
            event = events.pop(item['call_id'])
            base = {k: v for k, v in call.items() if k != 'kind'}
            base.update(output_source_line=line, output_timestamp=row['timestamp'], process_event=event)
            if call['kind'] == 'read':
                reads.append({**base, **read_details(call['command'], item['output'], event, files)})
            else:
                output = item['output']
                require(isinstance(output, list) and len(output) == 2
                        and output[1] == {'type': 'input_text', 'text': MISSING_INBOX}, 'Unexpected Inbox output')
                failures.append({**base, 'output': output, 'saved': False})
    require(started and not pending and not events, 'Incomplete tool pairs')
    require(finals == len(case['turns']) and messages[-1]['source_line'] == cutoff
            and messages[-1]['phase'] == 'final_answer', 'Final test boundary differs')
    require(len(confirmations) == len(messages), 'Missing duplicate message events')
    for msg, confirmation in zip(messages, confirmations):
        require((msg['role'], msg['phase'], sha(msg['text'].encode())) ==
                (confirmation['role'], confirmation['phase'], confirmation['text_sha256']),
                'Duplicate message event differs')
    return {
        'id': case['id'], 'uuid': uuid, 'started_at': meta['timestamp'], 'source_file': path.name,
        'source_prefix': {'line_count': cutoff, 'bytes': sum(map(len, raw_lines)),
                          'sha256': sha(b''.join(raw_lines)), 'ends_with_newline': raw_lines[-1].endswith(b'\n')},
        'messages': messages, 'message_event_checks': confirmations,
        'read_files': list(dict.fromkeys(p for r in reads for p in r['requested_files'])),
        'reads': reads, 'coverage': coverage(reads, files),
        'protocol_turn_checks': turn_checks(messages, reads, case, number, files),
        'timing': timing(messages), 'failed_inbox_calls': failures,
    }


def build(directory, frozen, package):
    raw = package.read_bytes()
    require(sha(raw) == PACKAGE_SHA, 'Frozen RC3 package hash differs')
    with ZipFile(io.BytesIO(raw)) as archive:
        skill = archive.read('enterprise-discovery/SKILL.md').decode('utf-8')
    require(digest(skill)['sha256'] == frozen['skill_sha256'], 'Frozen Skill hash differs')
    sessions = [extract(directory, case, n, uuid, cutoff, skill)
                for n, (case, (_, uuid, cutoff)) in enumerate(zip(frozen['cases'], SESSIONS), 1)]
    return {
        'schema_version': 1, 'commit': frozen['frozen_product_commit'],
        'protocol': {'path': 'protocol.json', 'sha256': PROTOCOL_SHA},
        'package': {'repo_path': 'trial/企业经营问题顾问-试用版.zip', 'sha256': PACKAGE_SHA},
        'frozen_skill': {'historical_path': SKILL, 'package_member': 'enterprise-discovery/SKILL.md',
                         **digest(skill), 'lines': len(skill.splitlines()), 'text': skill},
        'evidence_scope': 'User/commentary/final text and paired read/failed Inbox evidence only. No reasoning or inherited prompts. No final acceptance verdict.',
        'actual_start_order': [s['id'] for s in sorted(sessions, key=lambda s: timestamp(s['timing']['started_at']))],
        'sessions': sessions,
    }


def validate(data, frozen):
    require(data['schema_version'] == 1, 'Unsupported archive version')
    require(data['commit'] == frozen['frozen_product_commit'], 'Frozen commit differs')
    require(data['protocol'] == {'path': 'protocol.json', 'sha256': PROTOCOL_SHA}, 'Protocol reference differs')
    require(data['package'] == {'repo_path': 'trial/企业经营问题顾问-试用版.zip', 'sha256': PACKAGE_SHA},
            'Package reference differs')
    skill = data['frozen_skill']['text']
    require(data['frozen_skill'] == {
        'historical_path': SKILL, 'package_member': 'enterprise-discovery/SKILL.md',
        **digest(skill), 'lines': len(skill.splitlines()), 'text': skill}, 'Skill metadata differs')
    require(digest(skill)['sha256'] == frozen['skill_sha256'], 'Embedded frozen Skill differs')
    require(len(data['sessions']) == len(SESSIONS), 'Session count differs')
    require(data['actual_start_order'] == [s['id'] for s in sorted(
        data['sessions'], key=lambda s: timestamp(s['timing']['started_at']))], 'Actual start order differs')
    for number, (session, case, (case_id, uuid, cutoff)) in enumerate(
            zip(data['sessions'], frozen['cases'], SESSIONS), 1):
        require((session['id'], session['uuid']) == (case_id, uuid), 'Session order differs')
        require(session['source_file'].endswith('-' + uuid + '.jsonl'), 'Source filename differs')
        prefix = session['source_prefix']
        require(prefix['line_count'] == cutoff and prefix['bytes'] > 0
                and re.fullmatch('[a-f0-9]{64}', prefix['sha256']) and prefix['ends_with_newline'],
                'Invalid prefix metadata')
        messages = session['messages']
        require(messages and messages[0]['role'] == 'user'
                and messages[-1]['phase'] == 'final_answer' and messages[-1]['source_line'] == cutoff,
                'Message boundary differs')
        require(timestamp(session['started_at']) <= timestamp(messages[0]['timestamp']), 'Start time differs')
        previous, previous_time, waiting = 0, None, False
        for ordinal, msg in enumerate(messages, 1):
            require(set(msg) == {'ordinal', 'source_line', 'timestamp', 'role', 'phase', 'text'},
                    'Unexpected archived message fields')
            require(msg['ordinal'] == ordinal and previous < msg['source_line'] <= cutoff, 'Message order differs')
            now = timestamp(msg['timestamp'])
            require(previous_time is None or now >= previous_time, 'Message timestamps out of order')
            previous, previous_time = msg['source_line'], now
            require(msg['role'] == 'user' and msg['phase'] is None or
                    msg['role'] == 'assistant' and msg['phase'] in ('commentary', 'final_answer'),
                    'Unexpected message role or phase')
            if msg['role'] == 'user':
                require(not waiting, 'User sent before previous test answer')
                waiting = True
            elif msg['phase'] == 'final_answer':
                require(waiting, 'Answer without a user round')
                waiting = False
        require(not waiting, 'Unanswered round')
        confirmations = session['message_event_checks']
        require(len(confirmations) == len(messages), 'Message-event count differs')
        for msg, event in zip(messages, confirmations):
            require((event['role'], event['phase'], event['text_sha256']) ==
                    (msg['role'], msg['phase'], sha(msg['text'].encode())), 'Message-event hash differs')
            require(messages[0]['source_line'] < event['source_line'] < msg['source_line']
                    if msg['role'] == 'assistant' else msg['source_line'] < event['source_line'] <= cutoff,
                    'Message-event line outside boundary')
            timestamp(event['timestamp'])
        files = file_texts(skill, case, number)
        reads = session['reads']
        require(bool(reads), 'No read evidence')
        for read in reads:
            require(messages[0]['source_line'] < read['call_source_line'] <
                    read['process_event']['source_line'] < read['output_source_line'] < cutoff,
                    'Read evidence lines outside boundary')
            require(timestamp(read['call_timestamp']) <= timestamp(read['process_event']['timestamp']) <=
                    timestamp(read['output_timestamp']), 'Read timestamps out of order')
            require(timestamp(messages[0]['timestamp']) <= timestamp(read['call_timestamp']) <=
                    timestamp(read['output_timestamp']) <= timestamp(messages[-1]['timestamp']),
                    'Read timestamps outside test')
            raw_output = read['output_header'] + '\nOutput:\n' + read['stdout']
            computed = read_details(read['command'], raw_output, read['process_event'], files)
            require(all(read[k] == value for k, value in computed.items()), 'Read evidence metadata differs')
        require(session['read_files'] == list(dict.fromkeys(p for r in reads for p in r['requested_files'])),
                'Read mapping differs')
        require(session['coverage'] == coverage(reads, files), 'Coverage differs')
        require(session['protocol_turn_checks'] == turn_checks(messages, reads, case, number, files),
                'Protocol-turn evidence differs')
        require(session['timing'] == timing(messages), 'Elapsed-time evidence differs')
        for failed in session['failed_inbox_calls']:
            event = failed['process_event']
            require(failed['name'] == 'record' and failed['namespace'] == 'mcp__orca_inbox'
                    and failed['saved'] is False, 'Unexpected failed call type')
            require(messages[0]['source_line'] < failed['call_source_line'] < event['source_line']
                    < failed['output_source_line'] < cutoff, 'Failed call outside boundary')
            require(timestamp(failed['call_timestamp']) <= timestamp(event['timestamp']) <=
                    timestamp(failed['output_timestamp']), 'Failed-call timestamp order differs')
            require(timestamp(messages[0]['timestamp']) <= timestamp(failed['call_timestamp']) <=
                    timestamp(failed['output_timestamp']) <= timestamp(messages[-1]['timestamp']),
                    'Failed-call timestamps outside test')
            require(event['status'] == 'failed' and event['is_error'] is True
                    and event['result_text'] == MISSING_INBOX, 'Inbox failure event differs')
            require(len(failed['output']) == 2 and failed['output'][1] ==
                    {'type': 'input_text', 'text': MISSING_INBOX}, 'Inbox result differs')


def report(data, mode):
    print(mode)
    print('case  messages reads skill_bytes input_exact elapsed_s timing inbox_not_saved prefix_lines')
    for session in data['sessions']:
        print(session['id'], len(session['messages']), len(session['reads']),
              str(session['coverage'][SKILL]['covered_bytes']) + '/' + str(data['frozen_skill']['bytes']),
              all(t['exact'] for t in session['protocol_turn_checks']),
              f"{session['timing']['elapsed_seconds']:.3f}", session['timing']['classification'],
              len(session['failed_inbox_calls']), session['source_prefix']['line_count'])
    print('No final acceptance verdict is produced.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sessions_dir', type=Path, nargs='?', help='private rollout JSONL directory')
    parser.add_argument('--package', type=Path, default=PACKAGE, help='same frozen RC3 ZIP for rebuilding')
    parser.add_argument('--check', action='store_true', help='rebuild from private logs and compare, read-only')
    parser.add_argument('--self-check', action='store_true', help='validate archive and protocol without private logs or ZIP')
    args = parser.parse_args()
    if args.self_check:
        require(not args.check and args.sessions_dir is None, 'Use --self-check alone')
    else:
        require(args.sessions_dir is not None, 'Provide sessions_dir or use --self-check')
    frozen = protocol()
    target = HERE / 'sessions.json'
    if args.self_check:
        raw = target.read_bytes()
        data = json.loads(raw)
        validate(data, frozen)
        require(sha(raw) == ARCHIVE_SHA, 'Archive bytes differ from frozen snapshot')
        report(data, 'Archive self-check completed')
        return
    data = build(args.sessions_dir, frozen, args.package)
    validate(data, frozen)
    content = (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    require(sha(content) == ARCHIVE_SHA, 'Rebuilt archive differs from frozen snapshot')
    if args.check or target.exists():
        require(target.read_bytes() == content, 'Archive differs from rebuilt evidence')
    else:
        with target.open('xb') as handle:
            handle.write(content)
    report(data, 'Private-log rebuild check completed' if args.check else 'Archive created or identical')


if __name__ == '__main__':
    main()
