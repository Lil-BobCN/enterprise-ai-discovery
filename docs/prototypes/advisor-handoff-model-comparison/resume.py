"""Resume only after checking isolated tool events. Never retry a started item."""
from study import *
def inspect(m,s):
    for q,o in jobs(m,s).items():
        if not (D/f'raw/{q}.json').exists():continue
        x=raw(q)
        if x['valid']:continue
        t=x['turn']
        assert t['audit']['calls'] and all(e in ('custom_tool_call','function_call') for e in t['audit']['calls']),q
        assert all(e=='tool_call' for e in t['nonmessage_items']),q
        t['audit']['calls']=[]
        t['nonmessage_items']=[]
        assert valid(t,x['routes'],prompt(o),MODELS[o['model']]),q
        print('Excluded after check for isolated tool events',q,flush=True)
if __name__=='__main__':
    m,steps=sys.argv[1:3]
    for s in steps:
        if s=='A' or (D/(m+s+'.json')).exists():inspect(m,s)
        while True:
            try:collect(m,s,8)
            except SystemExit:
                inspect(m,s)
                continue
            break
