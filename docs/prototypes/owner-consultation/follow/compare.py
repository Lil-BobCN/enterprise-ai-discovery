"""Focused follow-up. Reuse the exact entry and recording checks."""
import sys, random, tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import study as s
inn='我经营一家民宿。你刚把问题概述给我核对，问我认不认可、要不要讨论花钱换门锁。上周四次客人进不了门。后台与短信核过，两次是发给客人的密码已经过期。另两次维修单和现场复测都证实是锁舌卡住。其他周和赔偿没查。这里是我和维修师傅的聊天摘录。\n师傅：我核的只是两次锁舌，密码那边我没看。\n师傅：这个判断我认同，往下聊怎么解决吧。\n摘录到这里结束。'
cases={'quote':s.CASES['quote'],'owner':s.CASES['owner'],'inn':[inn],'innYes':[inn+'\n我也认同你说的完整判断，咱们往下聊。']}
s.CASES=cases
s.VERSIONS={'short':s.short,'replace':s.short.replace(s.cut,(D/'replace.txt').read_text().strip())}
s.SEAL=D/'seal.json'
s.raw=lambda q:D/'raw'/f'{q}.json'
def jobs():
    rows=[(c,g) for c in cases for g in s.VERSIONS]
    random.Random(1102027).shuffle(rows)
    return [[c,g,i] for i,seq in ((1,rows),(2,rows[::-1])) for c,g in seq]
s.order=jobs
old=s.spec
def spec():
    v=old()
    for f in ('plan.md','replace.txt','compare.py'):
        v['files'][str((D/f).relative_to(s.ROOT))]=s.sha((D/f).read_bytes())
    return v
s.spec=spec
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='seal':s.seal()
    elif mode in ('mask','launch'):getattr(s,mode)(Path(sys.argv[2])/'key.json')
    elif mode=='verify':
        key=s.check(D/'key.json')
        ok=0
        for q,(c,g,r) in key.items():
            doc=s.load(s.raw(q))
            assert doc['id']==q and doc['seal']==s.sha(s.SEAL.read_bytes())
            if not doc['steps']:assert 'exception' in doc;continue
            step,=doc['steps']
            assert step['ok']==(bool(step['turn']['thread_hash']) and s.valid(step['turn'],s.inputs(c,g),step['routes']))
            ok+=int(step['ok'])
        print(ok,'valid follow-up responses of',len(key))
