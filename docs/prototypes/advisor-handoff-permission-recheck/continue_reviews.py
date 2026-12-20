"""Inspect a drained queue, then send only never-started entries. A timeout stays invalid."""
import sys
from study import D,get,jobs,raw,e,models,schedule,digest,plan

def checked():
    queue=jobs('J')
    assert queue==get('queue/J.json')
    sealed=get('seal.json')
    assert sealed.pop('utc') and sealed==plan()
    completed=0
    for q,v in queue.items():
        if not (D/f'raw/{q}.json').exists():continue
        completed+=1
        row=raw(q)
        assert row['prompt']==v['input'] and row['seal']==digest('seal.json')
        if row['ok']:continue
        t=row['turn']
        a=t['audit']
        # A service error, an unexpected model, input or tool use requires separate inspection.
        assert t['timeout'] and t['exit'] is None and t['duration_ms']>=150000 and not t['errors']
        assert not t['nonmessage_items'] and not a['calls'] and a['found'] and a['inputs_match']
        assert a['empty_after'] and a['same_workdir'] and not a['injected_markers'] and not a['compactions']
        assert a['turns']==1 and a['model']==[models['G']] and a['effort']==[e.EFFORT] and a['subagents']==['disabled']
        assert a['logged_prompt_hashes']==[e.sha(v['input'])]
        assert all(r['status_code']==200 and r['request_model']==r['model']==models['G'] for r in row['routes'])
        print('excluded timeout',q,len(t['messages']),'visible messages',flush=True)
    return completed,len(queue)

if __name__=='__main__':
    while True:
        n,total=checked()
        if n==total:break
        print('verified',n,'remaining',total-n,flush=True)
        if '--continue' not in sys.argv:break
        try:schedule('J')
        except SystemExit as error:
            if str(error)!='pause and inspect':raise
            # schedule() waits for all pending workers before returning here.
            assert checked()[0]>n
