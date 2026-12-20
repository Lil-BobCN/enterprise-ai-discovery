"""Repeat only the neutral DeepSeek readiness probes. No business prompts."""
from lab import D, MODELS, get, checkseal, checks
import probe, sys, concurrent.futures

def ready(folder):
    for i in (0,1):
        p=folder/f'D-{i}.json'
        if not p.exists():return False
        row=get(p)
        first=get(D/'probes'/p.name)
        assert all(row[k]==first[k] for k in ('slug','catalog_sha256','base_sha256','prompt','files','shell_type'))
        if not checks(row,MODELS['D'],[row['prompt']],row['files']):return False
        if row['turn']['messages'][-1]['text']!=('蓝色杯子X71' if i else '就绪'):return False
    return True

if __name__=='__main__':
    checkseal()
    import run
    assert sys.argv[1:] and sys.argv[1].isalnum()
    probe.D=D/'rechecks'/sys.argv[1]
    probe.D.mkdir(parents=True)
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(probe.probe,[('D',0),('D',1)]))
    if not ready(probe.D/'probes'):raise SystemExit('保持暂停。')
    print('两项入口通过，仍须查看路由与配置。')
