"""After a timeout, inspect stopped slots before resuming only unsent review requests."""
from study import D,raw,inputs,read,digest,plan
from entrypoint import context,routed,entry,valid

def inspect(k,s):
    row=raw(k)
    assert row['model']==s['reviewer'] and row['catalog']==s['catalog'] and row['context']==context
    assert row['seal']==digest('seal.json') and 'exception' not in row
    t,=row['turns']
    ps=inputs(k,s)
    assert [t['prompt']]==ps
    if row['ok']:
        assert valid(t,ps,s['reviewer']) and routed(row['routes'],s['reviewer'],1)
    else:
        a=t['audit']
        assert t['timeout'] and t['exit'] is None and not t['errors'] and not t['nonmessage_items']
        assert t['thread_hash'] and t['prompt_sha256']==entry.sha(ps[0]) and t['input_bytes']==len(ps[0].encode())
        assert all(a.get(p) for p in ('found','inputs_match','same_workdir','empty_after'))
        assert a['turns']==1 and a['model']==[s['reviewer']] and a['effort']==[s['effort']]
        assert a['cli_version']==s['cli'].split()[-1] and a['provider']=='custom' and a['subagents']==['disabled']
        assert a['logged_prompt_hashes']==[entry.sha(ps[0])] and not a['calls'] and not a['compactions']
        assert not a['injected_markers'] and routed(row['routes'],s['reviewer'],0)
    return t['thread_hash']
if __name__=='__main__':
    s=read('seal.json')
    assert s.pop('utc') and s==plan()
    attempted=[k for k in s['review'] if (D/f'raw/{k}.json').exists()]
    assert attempted==list(s['review'])[:len(attempted)]
    ids={inspect(k,s) for k in attempted}
    assert len(ids)==len(attempted) and ids.isdisjoint({raw(k)['turns'][0]['thread_hash'] for k in s['order']})
    print('Checked',len(ids),'sessions. Missing assessments (excluded):',[k for k in attempted if not raw(k)['ok']])
    print('Not yet started:',len(s['review'])-len(ids))
