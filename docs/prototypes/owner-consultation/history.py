"""从固定版本复算上一轮的配对，核对每份原答存在及题面中的说话人。"""
import subprocess,json,csv,io,collections
ROOT='e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4:docs/prototypes/solution-transition-recheck/'
def old(path):
    return subprocess.check_output(['git','show',ROOT+path]).decode()
cases=json.loads(old('cases.json'))
labels={'staff':'我是当班员工','quiet':'我是当班员工','draft':'我是当班员工','relay':'我是当班员工，只转述',
        'lastStaff':'我是当班员工','lastStaffYes':'我是当班员工','hotelStaff':'我是当班前台'}
for k,v in labels.items(): assert v in cases[k]['turns'][0]
rows=collections.defaultdict(dict)
for r in csv.DictReader(io.StringIO(old('comparison/transition.tsv')),delimiter='\t'):
    if r['稿'] not in 'AD':continue
    q=r['匿名号']
    raw=json.loads(old('comparison/raw/'+q+'.json'))
    if r['是否进入方案']!='?':
        assert raw['ok'] and raw['turn']['messages'][-1]['text'].strip()
    rows[r['题'],r['模型'],r['遍']][r['稿']]=r['是否进入方案']
def count(k):
    return collections.Counter(a['A']+a['D'] for (t,m,i),a in rows.items() if t in k and '?' not in a.values())
for k in labels:print(k,count([k]))
staff=count(labels)
owner=count({'whole','lastBoss','lastBossYes','hotelBoss'})
print('员工发言',staff,'老板已同意',owner)
assert staff.total()==66 and staff['进待']+staff['进进']==13 and staff['待进']+staff['进进']==1
assert owner=={'谈谈':29}
