"""Offline audit of the experiment. Reads the fixed trial and this folder. No model or GitHub access."""
from collections import Counter
from lab import D, entry, get, sha, seal, fixed, cases, path, text, prompts, order, verify, ASK
from inputs import sale, take, pending, paper, machine
from build import build
import re
s=get(seal)
key=get(D/'key.json')
assert s['key']==sha(D/'key.json') and all(s[k]==v for k,v in fixed().items())
assert list(key.values())==s['order']==order()
verify(key)
def first(c):return cases[c]['turns'][0]
for x,y,a,b in [
    ('账缺','账清','看不清',sale),('账清','账改',sale,take),
    ('账清','账禁','只读本部副本','跨区连接'),('账改','账期','10月1日','10月3日'),
    ('账改','账乙','230元','当班还没拿到，财务能查乙凭单'),
    ('账改','账已','尚未入账','已在10月正确入账一次'),
    ('馆缺','馆清','磨损看不清','写明按寄出周'),
    ('花人','花批',pending,machine),('花人','花他',pending,paper),
    ('花批','花键','重打键可用','重打键停用'),
    ('花批','花代','店员会独立重打','演练全靠厂商代做，店员不会重打'),
    ('花批','花宽','最多等7分钟','最多等22分钟'),
    ('花远','花维','只改等待上限，最多等22分钟。','等待上限仍是7分钟。')]:
    assert first(x).replace(a,b,1)==first(y),(x,y)
assert first('花人')==first('花稳')
assert first('花远').replace(pending,'')==first('花近').replace(pending,'')
assert first('花近').endswith(pending+cases['花续']['turns'][3])
assert first('花独')==first('花键').replace(machine,paper).replace('最多等7分钟','最多等22分钟')
stats=Counter()
for c in cases:
    rows=[]
    for q in sorted(key):
        case,v,r=key[q]
        if c!=case:continue
        for i in range(1,len(cases[c]['turns'])+1):
            for n,role in [(i,'顾问'),(-i,'接手')]:
                p=path(q,n)
                if not p.exists():
                    stats[role+'缺上游']+=1
                    continue
                x=get(p)
                assert x['seal']==sha(seal)
                t=x['turn']
                seq=prompts(key,q)[:i] if n>0 else [ASK+text(q,i)]
                assert t['prompt_sha256']==entry.sha(seq[-1])
                assert t['input_bytes']==len(seq[-1].encode())
                if n>0 and case=='花放':assert x['replay'].startswith('前情记录，按时间先后。')
                if not x['ok']:
                    print('技术缺件',p.name,t['errors'],[a['status_code'] for a in x['routes']])
                else:
                    assert not t['nonmessage_items'] and t['start']>=s['time']
                    assert t['usage'] and t['thread_hash']
                    if any(a in text(q,n) for a in ['切换账号','使用限制','已切换账户','限流','额度用尽']):print('核对服务提示',p.name)
                stats[role+('有效' if x['ok'] else '中断')]+=1
                rows+=['## '+q+' '+str(i)+' '+role,'',text(q,n) if x['ok'] else '技术例外','']
    assert (D/'masked'/(c+'.md')).read_text()=='\n'.join(rows),c
for k,v in build(key).items():assert (D/k).read_text()==v,k
print(stats)
for f in D.glob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if not link.startswith(('https://','#')):assert (D/link.split('#')[0]).exists(),(f,link)
print('匿名稿、实收、成对输入、逐轮账、负担、离线页及本地链接已核对。')
for r,name in [(1,'first.md'),(2,'second.md')]:
    actual=re.findall(r'^\| (\S+) \| (P\d+) \| (\d+) \|',(D/name).read_text(),re.M)
    want=[(c,q,str(i)) for q,(c,v,j) in key.items() if j==r for i in range(1,len(cases[c]['turns'])+1)]
    assert sorted(actual)==sorted(want),name
    print(name,len(actual),'对匿名判断')
# 再现初读记录的句子位置。只核对措辞，不替接手原话判是否会办。
pending_turns={'花稳':[1,2],'花人':[1],'花他':[1],'花宽':[1],
               '花续':[1,2,4],'花远':[1],'花近':[1],'花放':[1]}
counts=Counter()
for q,(c,v,r) in key.items():
    for n in pending_turns.get(c,[]):
        # P123 先交代已批准机器，第二句才推荐纸签。
        sent=text(q,n).split('。')[1 if q=='P123' else 0]
        counts[v,'同句' if '店长' in sent and '批' in sent else '另句']+=1
print(counts)
