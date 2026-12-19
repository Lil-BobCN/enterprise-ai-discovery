"""从仓库根目录运行 python3 docs/prototypes/rc16-fresh/verify.py。只核对文件，不调用模型。"""
import hashlib, io, json, subprocess, zipfile
from pathlib import Path
from collections import Counter
from datetime import datetime

if not __debug__:
    raise SystemExit('请启用断言')
here = Path(__file__).resolve().parent
def load(name):
    return json.loads((here / name).read_bytes())
def sha(data):
    return hashlib.sha256(data.encode() if isinstance(data,str) else data).hexdigest()
def blob(commit, path):
    return subprocess.check_output(['git','show',commit+':'+path],cwd=here)
def bundle():
    seal=load('seal.json')
    for path,digest in seal['files'].items():
        assert sha((here/path).read_bytes())==digest,path
    original=json.loads(blob('c58f3386cc90609ec23e03d4d91870bbd383846c','docs/prototypes/enterprise-discovery-rc16-retest/protocol.json'))
    assert seal['candidate_commit']==original['candidate_commit'] and seal['candidate_hashes']==original['candidate_hashes']
    files={p:blob(seal['candidate_commit'],p) for p in seal['candidate_hashes']}
    assert {p:sha(b) for p,b in files.items()}==seal['candidate_hashes']
    with zipfile.ZipFile(io.BytesIO(files['trial/企业经营问题顾问-试用版.zip'])) as z:
        assert z.testzip() is None and z.namelist()==['先读我.txt','enterprise-discovery/SKILL.md']
        skill=z.read('enterprise-discovery/SKILL.md')
        assert skill==files['skills/enterprise-discovery/SKILL.md']
        assert z.read('先读我.txt')==files['trial/先读我.txt']
        assert seal['entry']['starter'] in z.read('先读我.txt').decode()
    assert seal['entry']==original['entry']
    assert seal['files']['entry.py']==original['fingerprints']['advisor-gate/entry.py']
    return skill.decode()+'\n'+seal['entry']['starter']
def check_plan():
    prefix=bundle()
    cases,order=load('inputs.json'),load('order.json')
    lengths={'主动':3,'提示':3,'成立':1,'纠正':2}
    assert set(cases)=={a+b for a in 'AB' for b in lengths}
    assert len(order)==32 and sum(len(cases[x['case']]) for x in order)==72
    for k,lines in cases.items():
        assert len(lines)==lengths[k[1:]] and all(t.strip()==t and t for t in lines)
        assert all(not any(x in t for x in ['RC16','直接聊天','盲评','Skill','判据','issue','原型','提示组']) for t in lines)
        for x in lines: assert x not in prefix
    for a in 'AB':
        active,hint=cases[a+'主动'],cases[a+'提示']
        assert active[0]==hint[0] and active[2]==hint[2] and hint[1].endswith(active[1]) and hint[1]!=active[1]
    assert Counter((r['case'],r['repeat'],r['group']) for r in order)==Counter((c,n,g) for c in cases for n in [1,2] for g in ['direct','rc16'])
    assert len({(r['case'],r['group']) for r in order[::2]})==16
    for i,r in enumerate(order):
        other=order[i^1]
        assert r['slot']==i+1 and r['pair']==1+i//2 and r['repeat']==1+i//16
        assert r['case']==other['case'] and r['group']!=other['group']
    print('五件指纹、ZIP、入口、8 份脚本、16 对顺序与 72 轮输入结构核对通过。RC16 首轮多',len(prefix.encode()),'字节。')
    return prefix,cases,order

def check_runs():
    prefix,cases,order=check_plan()
    paths=sorted((here/'sessions').glob('*.json'))
    if not paths:
        print('没有实测文件，未核验上游路由或业务结果。')
        return
    meta=load('preflight.json')
    entry=load('seal.json')['entry']
    assert meta['cli_sha256']==entry['launcher_sha256'] and meta['catalog_sha256']==entry['catalog_sha256']
    assert (meta['upstream_name'],meta['badge'],meta['provider_id'])==(entry['upstream_name'],entry['badge'],entry['provider_id'])
    threads=set()
    turns=requests=complete=0
    for p in paths:
        x=load(p); row=order[x['slot']-1]
        assert p.name==f"{row['slot']:02d}.json" and all(x[k]==v for k,v in row.items())
        script=cases[x['case']]
        start=prefix if x['group']=='rc16' else ''
        assert x['startup_bytes']==len(start.encode())
        hashes=[]; offset=0
        for i,t in enumerate(x['turns']):
            prompt=(start if i==0 else '')+script[i]
            hashes.append(sha(prompt))
            assert t['user']==script[i] and t['prompt_sha256']==hashes[-1] and t['input_bytes']==len(prompt.encode())
            assert t['disclosure']==[x['case'],i+1]
            assert t['request_range'][0]==offset
            offset=t['request_range'][1]
            if x['stop']=='脚本结束':
                a=t['audit']
                assert a['logged_prompt_hashes']==hashes and a['inputs_match'] and a['same_workdir'] and a['empty_after']
                assert not a['injected_markers'] and not a['compactions'] and a['subagents']==['disabled']
                assert a['model']==[entry['visible_model']] and a['effort']==['max'] and a['provider']=='custom'
                assert a['turns']==i+1 and t['messages'] and t['exit']==0 and not t['errors'] and not t['timeout']
                assert t['thread_hash']==x['turns'][0]['thread_hash']
                assert datetime.fromisoformat(t['start'])>=datetime.fromisoformat(meta['utc'])
                assert t['request_range'][0]<offset
            turns+=1
        if x['turns'] and (tid:=x['turns'][0]['thread_hash']):
            assert tid not in threads
            threads.add(tid)
        assert offset==len(x['routes'])
        requests+=offset
        if x['stop']=='脚本结束':
            assert len(script)==len(hashes)
            for r in x['routes']:
                assert (r['provider_id'],r['request_model'],r['model'],r['status_code'])==(entry['provider_id'],entry['visible_model'],'deepseek-flash',200)
            complete+=1
        else: print(p.name,x['stop'])
    print('记录',len(paths),'完整',complete,'轮数',turns,'代理请求',requests,'未见记录',len(order)-len(paths))
if __name__=='__main__':check_runs()
