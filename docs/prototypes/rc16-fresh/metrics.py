from pathlib import Path
import json,statistics as stats,collections,datetime
p=Path(__file__).resolve().parent
def read(q):return json.loads(q.read_bytes())
def metrics(xs):
    ts=[t for x in xs for t in x['turns']]
    rs=[r for x in xs for r in x['routes']]
    def secs(x):return sum(t['duration_ms'] for t in x['turns'])/1000
    return dict(sessions=len(xs),complete=sum(x['stop']=='脚本结束' for x in xs),rounds=len(ts),seconds=round(sum(map(secs,xs)),3),median_first=round(stats.median(x['turns'][0]['duration_ms'] for x in xs)/1000,3) if xs else None,median_total=round(stats.median(map(secs,xs)),3) if xs else None,requests=len(rs),failed=sum(r['status_code']!=200 for r in rs),inputs=sum(r['input_tokens'] for r in rs),outputs=sum(r['output_tokens'] for r in rs),cache=sum(r['cache_read_tokens'] for r in rs),actions=sum(len(t['nonmessage_items']) for t in ts),sessions_with_actions=sum(any(t['nonmessage_items'] for t in x['turns']) for x in xs),missing_usage=sum(not t['usage'] for t in ts),startup_bytes=sum(x['startup_bytes'] for x in xs))
def run():
    xs=[read(f) for f in sorted((p/'sessions').glob('*.json'))]
    complete={i for i in range(1,17) if sum(x['pair']==i and x['stop']=='脚本结束' for x in xs)==2}
    pairs={}
    for i in range(1,17):
        rows=[x for x in xs if x['pair']==i]
        pairs[i]={x['group']:metrics([x]) for x in rows}
    result={'all':{},'paired':{},'pairs':pairs}
    for g in ['direct','rc16']:
        group=[x for x in xs if x['group']==g]
        result['all'][g]=metrics(group)
        result['paired'][g]=metrics([x for x in group if x['pair'] in complete])
    result['complete_pairs']=sorted(complete)
    result['rc_longer']=sum(pairs[i]['rc16']['seconds']>pairs[i]['direct']['seconds'] for i in complete)
    return result
