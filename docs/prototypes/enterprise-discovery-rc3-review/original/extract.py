"""Extract only the nine RC3 production-check conversations. Python 3.9+."""

import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
COMMIT = '6138d840176da8f8d5849d57a576379ae6fe8941'
PACKAGE = 'trial/企业经营问题顾问-试用版.zip'
PACKAGE_SHA = '93804b6d6109243de251db831abc086cc2f76e0114cf2d2f18a4b7206e1e43d4'
ORIGINAL_ROOT = '/tmp/rc3-final.wPvpEn/'  # Match historical references; never open this implicitly.
SKILL = 'enterprise-discovery/SKILL.md'
INPUTS = ('allocation-input.txt', 'operation-input.txt', 'refund-sentence.txt', 'refund-summary.txt')
# UUIDs in session_meta start order, not a prefix or a message-time cutoff.
SESSIONS = {
    '01a28144-1e67-7951-a4ea-b505d939eda5': (SKILL,),
    '01a28144-1fb1-7622-a21e-1c9b2674d2a2': (SKILL,),
    '01a28144-2071-7a01-b38a-29a66dcb4897': (SKILL,),
    '01a28144-2172-75c2-8311-256553942495': (SKILL, 'allocation-input.txt'),
    '01a28144-f1e6-7003-ad60-29592de18e7e': (SKILL, 'operation-input.txt'),
    '01a28145-806a-70c2-8ec0-ac1e78a77045': ('refund-sentence.txt',),
    '01a28145-814d-7142-a7a0-dec8e981a658': ('refund-sentence.txt',),
    '01a28145-81f6-72b3-ac1f-17fb48724186': ('refund-summary.txt',),
    '01a28145-87eb-7dd1-9754-b8ea70386cc5': ('refund-summary.txt',),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def extract(directory, uuid, files):
    path, = directory.glob(f'rollout-*-{uuid}.jsonl')
    raw = path.read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()]
    meta = rows[0]['payload']
    if rows[0]['type'] != 'session_meta' or meta['id'] != uuid:
        raise ValueError(f'Wrong session: {path.name}')

    messages, reads, pending = [], [], {}
    for line, row in enumerate(rows, 1):
        if row['type'] != 'response_item':
            continue
        item = row['payload']
        kind = item['type']
        if kind == 'message':
            role, phase = item['role'], item.get('phase')
            parts = item['content']
            if role == 'user':
                if (len(parts) == 2 and parts[0]['text'].startswith('# AGENTS.md instructions for ')
                        and parts[1]['text'].startswith('<environment_context>')):
                    continue
            elif role != 'assistant' or phase not in ('commentary', 'final_answer'):
                continue
            part, = parts
            if part['type'] != ('input_text' if role == 'user' else 'output_text'):
                raise ValueError(f'Unexpected content: {path.name}:{line}')
            messages.append({'ordinal': len(messages) + 1, 'source_line': line,
                             'timestamp': row['timestamp'], 'role': role,
                             'phase': phase, 'text': part['text']})
        # Verify the returned bytes, not just the requested paths. Never run log commands.
        elif kind == 'function_call' and item['name'] == 'exec_command':
            cmd = json.loads(item['arguments'])['cmd']
            name = cmd.removeprefix('cat ' + ORIGINAL_ROOT)
            if name not in files or cmd != 'cat ' + ORIGINAL_ROOT + name:
                raise ValueError(f'Unexpected read: {path.name}:{line}')
            pending[item['call_id']] = name
        elif kind == 'function_call_output':
            name = pending.pop(item['call_id'])
            header, marker, body = item['output'].partition('\nOutput:\n')
            if not marker or 'Process exited with code 0\n' not in header or body.encode() != files[name]:
                raise ValueError(f'Read mismatch: {path.name}:{line} ({name})')
            reads.append(ORIGINAL_ROOT + name)
    if reads != [ORIGINAL_ROOT + name for name in SESSIONS[uuid]]:
        raise ValueError(f'Unexpected read mapping: {path.name}')
    if pending or not messages or messages[-1]['phase'] != 'final_answer':
        raise ValueError(f'Incomplete session: {path.name}')
    return {'uuid': uuid, 'started_at': meta['timestamp'], 'source_file': path.name,
            'source_sha256': sha(raw), 'read_files': reads, 'messages': messages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sessions_dir', type=Path, help='directory containing the nine rollout JSONL files')
    parser.add_argument('--inputs-dir', type=Path, default=HERE / 'inputs')
    parser.add_argument('--package', type=Path, default=HERE / '../../../..' / PACKAGE)
    parser.add_argument('--check', action='store_true', help='compare only; do not write')
    args = parser.parse_args()

    package = args.package.read_bytes()
    if sha(package) != PACKAGE_SHA:
        raise ValueError('Expected the RC3 package from ' + COMMIT)
    with ZipFile(io.BytesIO(package)) as archive:
        files = {SKILL: archive.read(SKILL)}
    files.update({name: (args.inputs_dir / name).read_bytes() for name in INPUTS})
    sessions = [extract(args.sessions_dir, uuid, files) for uuid in SESSIONS]
    data = {
        'commit': COMMIT,
        'package': {'repo_path': PACKAGE, 'sha256': sha(package)},
        'files': {ORIGINAL_ROOT + name: {
            **({'package_member': name} if name == SKILL else {'archive_path': 'inputs/' + name}),
            'bytes': len(content), 'sha256': sha(content),
        } for name, content in files.items()},
        'sessions': sessions,
    }
    outputs = {HERE / 'inputs' / name: files[name] for name in INPUTS}
    outputs[HERE / 'sessions.json'] = (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode()
    for path, content in outputs.items():
        if args.check or path.exists():
            if path.read_bytes() != content:
                raise ValueError(f'Archive mismatch: {path.name}')
    if not args.check:
        for path, content in outputs.items():
            if not path.exists():
                path.parent.mkdir(exist_ok=True)
                with path.open('xb') as out:
                    out.write(content)
    print(f"{len(sessions)} sessions, {sum(len(s['messages']) for s in sessions)} messages, "
          f"{sum(len(s['read_files']) for s in sessions)} verified reads")


if __name__ == '__main__':
    main()
