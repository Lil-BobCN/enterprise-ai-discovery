#!/usr/bin/env python3
"""Verify frozen RC3 products and public archives with Python 3.9+.

Run from any directory with python3 -B /path/to/verify.py.
Exit 0 means archive consistency checks completed. D-X still exceeds the
protocol time limit. This script neither reads private session logs nor scores
answers, verifies model routing, or establishes physical isolation.
"""

from collections import Counter
from datetime import datetime, timedelta
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from zipfile import BadZipFile, ZIP_STORED, ZipFile, ZipInfo

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
COMMIT = '6138d840176da8f8d5849d57a576379ae6fe8941'
SKILL = 'skills/enterprise-discovery/SKILL.md'
PACKAGE = 'trial/企业经营问题顾问-试用版.zip'
PROTOCOL_SHA = '84d99bf353216778ec5ba7422b5ca526e0e2860db26cc79942d7f5a36da62c81'
ORIGINAL_SHA = '77d980c154eaddd8e461b5d221a78df313968210a20c538aa11aa86450e471fd'
PRODUCT_SHAS = {
    'docs/prototypes/enterprise-discovery-acceptance.md':
        'b059caef22f0fa9ad25843904eafaee8aaada0a1b8422735fb563b6149bede54',
    'docs/prototypes/enterprise-discovery-version.md':
        'e18c22ed713e1833363704ee83cf1c4ca4485caada1219c9666474391ac7c590',
    SKILL: '86373a1f12a2d5eca10c051308d49ed4564acd4d80621e43cc4375daf1ea1a11',
    PACKAGE: '93804b6d6109243de251db831abc086cc2f76e0114cf2d2f18a4b7206e1e43d4',
    'trial/先读我.txt': '8c2d38428cb6c852c7d921e0d621d8d8d80b06960d5ac5466e8cfbdb34af35b2',
}
MEMBERS = (('先读我.txt', 'trial/先读我.txt'), ('enterprise-discovery/SKILL.md', SKILL))
ZIP_DATE = (2026, 12, 17, 0, 0, 0)
OLD_ROOT = '/tmp/rc3-final.wPvpEn/'  # Historical identifiers only. Never opened.
OLD_SKILL = 'enterprise-discovery/SKILL.md'
INPUTS = ('allocation-input.txt', 'operation-input.txt', 'refund-sentence.txt',
          'refund-summary.txt')
ORIGINAL_READS = (
    ('01a28144-1e67-7951-a4ea-b505d939eda5', (OLD_SKILL,)),
    ('01a28144-1fb1-7622-a21e-1c9b2674d2a2', (OLD_SKILL,)),
    ('01a28144-2071-7a01-b38a-29a66dcb4897', (OLD_SKILL,)),
    ('01a28144-2172-75c2-8311-256553942495', (OLD_SKILL, INPUTS[0])),
    ('01a28144-f1e6-7003-ad60-29592de18e7e', (OLD_SKILL, INPUTS[1])),
    ('01a28145-806a-70c2-8ec0-ac1e78a77045', (INPUTS[2],)),
    ('01a28145-814d-7142-a7a0-dec8e981a658', (INPUTS[2],)),
    ('01a28145-81f6-72b3-ac1f-17fb48724186', (INPUTS[3],)),
    ('01a28145-87eb-7dd1-9754-b8ea70386cc5', (INPUTS[3],)),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def timestamp(value):
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(result.utcoffset() is not None, 'Timestamp lacks timezone')
    return result


def frozen_products():
    products = {}
    for path, expected in PRODUCT_SHAS.items():
        frozen = subprocess.check_output(['git', '-C', str(REPO), 'show', COMMIT + ':' + path])
        require(sha(frozen) == expected, 'Frozen product SHA differs ' + path)
        actual = (REPO / path).read_bytes()
        require(sha(actual) == expected and actual == frozen, 'Working product differs ' + path)
        products[path] = actual
        print('OK frozen SHA-256', expected, path)
    return products


def verify_zip(products):
    raw = products[PACKAGE]
    rebuilt = io.BytesIO()
    with ZipFile(io.BytesIO(raw)) as archive, ZipFile(rebuilt, 'w', compression=ZIP_STORED) as out:
        entries = archive.infolist()
        require([info.filename for info in entries] == [name for name, _ in MEMBERS],
                'ZIP member count or order differs')
        require(archive.comment == b'', 'ZIP archive comment differs')
        for info, (name, product) in zip(entries, MEMBERS):
            body = products[product]
            require(archive.read(info) == body, 'ZIP member bytes differ ' + name)
            require(info.compress_type == ZIP_STORED, 'ZIP compression differs ' + name)
            require(info.date_time == ZIP_DATE, 'ZIP timestamp differs ' + name)
            require(info.create_system == 3 and info.external_attr == 0o100644 << 16,
                    'ZIP regular-file type or 0644 mode differs ' + name)
            require(info.file_size == len(body) and info.compress_size == len(body),
                    'ZIP stored size differs ' + name)
            require(info.extra == b'' and info.comment == b'', 'ZIP extra metadata differs ' + name)
            item = ZipInfo(name, ZIP_DATE)
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            item.compress_type = ZIP_STORED
            out.writestr(item, body)
    require(rebuilt.getvalue() == raw, 'Reconstructed ZIP bytes differ')
    print('OK ZIP 2 ordered members, exact bytes, ZIP_STORED, regular 0644, 2026-12-17 00:00:00')
    print('OK reconstructed ZIP byte-identical', len(raw), 'bytes', sha(raw))


def verify_protocol(products):
    raw = (HERE / 'supplement/protocol.json').read_bytes()
    require(sha(raw) == PROTOCOL_SHA, 'Protocol SHA differs')
    data = json.loads(raw)
    require(data['frozen_product_commit'] == COMMIT, 'Protocol commit differs')
    require(data['skill_sha256'] == sha(products[SKILL]), 'Protocol Skill differs')
    require(data['acceptance_sha256'] == PRODUCT_SHAS[
        'docs/prototypes/enterprise-discovery-acceptance.md'], 'Protocol acceptance differs')
    require('每格最多600秒' in data['stopping'], 'Protocol time limit differs')
    print('OK protocol SHA-256', PROTOCOL_SHA)
    return data


def verify_original(products):
    original = HERE / 'original'
    raw = (original / 'sessions.json').read_bytes()
    require(sha(raw) == ORIGINAL_SHA, 'Original sessions SHA differs')
    data = json.loads(raw)
    require(data['commit'] == COMMIT, 'Original commit differs')
    require(data['package'] == {'repo_path': PACKAGE, 'sha256': PRODUCT_SHAS[PACKAGE]},
            'Original package mapping differs')
    expected_files = {OLD_ROOT + OLD_SKILL: {
        'package_member': OLD_SKILL, 'bytes': len(products[SKILL]), 'sha256': sha(products[SKILL])}}
    require({p.name for p in (original / 'inputs').iterdir()} == set(INPUTS),
            'Original input file set differs')
    for name in INPUTS:
        body = (original / 'inputs' / name).read_bytes()
        expected_files[OLD_ROOT + name] = {
            'archive_path': 'inputs/' + name, 'bytes': len(body), 'sha256': sha(body)}
        print('OK original input', name, len(body), 'bytes', sha(body))
    require(data['files'] == expected_files, 'Original file sizes, hashes or mappings differ')
    sessions = data['sessions']
    require([s['uuid'] for s in sessions] == [uuid for uuid, _ in ORIGINAL_READS],
            'Original nine-session coverage or order differs')
    counts = Counter()
    reads = []
    for session, (uuid, names) in zip(sessions, ORIGINAL_READS):
        require(session['read_files'] == [OLD_ROOT + name for name in names],
                'Original read coverage differs ' + uuid)
        reads.extend(session['read_files'])
        require(re.fullmatch('[a-f0-9]{64}', session['source_sha256']) is not None,
                'Invalid original source SHA ' + uuid)
        require(Path(session['source_file']).name == session['source_file']
                and session['source_file'].endswith('-' + uuid + '.jsonl'),
                'Original source filename differs ' + uuid)
        messages = session['messages']
        require(messages and messages[0]['role'] == 'user'
                and messages[-1]['phase'] == 'final_answer', 'Original message boundary differs ' + uuid)
        previous_line, previous_time = 0, timestamp(session['started_at'])
        for ordinal, message in enumerate(messages, 1):
            require(message['ordinal'] == ordinal and message['source_line'] > previous_line,
                    'Original message ordinal or source order differs ' + uuid)
            now = timestamp(message['timestamp'])
            require(now >= previous_time, 'Original timestamps out of order ' + uuid)
            require(isinstance(message['text'], str), 'Original message text is invalid ' + uuid)
            counts[(message['role'], message['phase'])] += 1
            previous_line, previous_time = message['source_line'], now
    require(counts == Counter({('user', None): 14, ('assistant', 'commentary'): 9,
                               ('assistant', 'final_answer'): 14}), 'Original 37-message coverage differs')
    require(len(reads) == 11 and set(reads) == set(expected_files), 'Original 11-read coverage differs')
    print('OK original sessions SHA-256', ORIGINAL_SHA)
    print('OK original 9 sessions, 37 messages (14 user / 9 commentary / 14 final_answer), 11 read mappings')
    print('NOTE original private source logs and raw tool outputs are not re-read')


def verify_supplement(products, protocol):
    archive = HERE / 'supplement/sessions.json'
    before = archive.read_bytes()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    command = [sys.executable, '-B', str(HERE / 'supplement/extract.py'), '--self-check']
    result = subprocess.run(command, cwd=REPO, env=env, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout, end='')
    if result.stderr:
        print(result.stderr, end='', file=sys.stderr)
    require(result.returncode == 0, 'Supplement archive-only self-check failed')
    require(archive.read_bytes() == before, 'Supplement archive changed during verification')
    data = json.loads(before)
    require(data['commit'] == COMMIT, 'Supplement commit differs')
    require(data['protocol'] == {'path': 'protocol.json', 'sha256': PROTOCOL_SHA},
            'Supplement protocol mapping differs')
    require(data['package'] == {'repo_path': PACKAGE, 'sha256': PRODUCT_SHAS[PACKAGE]},
            'Supplement package mapping differs')
    require(data['frozen_skill']['text'].encode('utf-8') == products[SKILL],
            'Supplement embedded Skill differs from frozen product')
    require([s['id'] for s in data['sessions']] == protocol['order'], 'Supplement case order differs')
    late = []
    for session in data['sessions']:
        messages = session['messages']
        elapsed = (timestamp(messages[-1]['timestamp']) - timestamp(messages[0]['timestamp']))
        milliseconds = elapsed // timedelta(milliseconds=1)
        timing = session['timing']
        exceeded = milliseconds > 600000
        require(timing['elapsed_milliseconds'] == milliseconds
                and timing['elapsed_seconds'] == milliseconds / 1000
                and timing['limit_seconds'] == 600 and timing['exceeded'] is exceeded
                and timing['classification'] == ('late supplementary' if exceeded else 'within 600 seconds'),
                'Supplement elapsed-time classification differs ' + session['id'])
        if exceeded:
            late.append(session['id'])
            print('DEVIATION', session['id'], f'{milliseconds / 1000:.3f} seconds, limit 600 seconds,',
                  f'excess {(milliseconds - 600000) / 1000:.3f} seconds, late supplementary')
    require(late == ['D-X'], 'Expected the explicitly recorded D-X time-limit deviation')
    dx = next(s for s in data['sessions'] if s['id'] == 'D-X')
    require(dx['timing']['elapsed_milliseconds'] == 705424, 'D-X elapsed time differs')
    last = dx['timing']['rounds'][-1]
    require(last['user_after_limit'] is True and last['answer_after_limit'] is True,
            'D-X late fourth-round messages are not explicitly marked')
    readme = (HERE / 'supplement/README.md').read_text(encoding='utf-8')
    require(all(text in readme for text in ('D-X', 'late supplementary', '705.424', '105.424')),
            'Supplement README omits D-X deviation disclosure')
    print('OK supplement archive-only self-check and frozen-product links, SHA-256', sha(before))
    print('DEVIATION D-X is retained as late evidence and is not a normal within-limit pass')


def main():
    try:
        products = frozen_products()
        verify_zip(products)
        protocol = verify_protocol(products)
        verify_original(products)
        verify_supplement(products, protocol)
    except (OSError, ValueError, KeyError, TypeError, BadZipFile,
            subprocess.CalledProcessError) as error:
        print('FAIL', str(error), file=sys.stderr)
        return 1
    print('Archive consistency checks completed with the D-X protocol deviation disclosed.')
    print('UNVERIFIED model routing and physical isolation. Default configuration is not evidence.')
    print('No private session logs read. No files written. No final scoring or acceptance verdict.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
