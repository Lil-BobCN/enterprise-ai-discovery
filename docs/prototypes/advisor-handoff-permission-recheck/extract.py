"""Record continuous spans after checking the addressee and both ends by eye."""
from study import *
# Keys are the local numbers for short, anonymised records.
def bounds(q,a):
    start=a.find('小乔，')
    if start<0:return 0,0
    # A848 and A408 contain a single outer quotation. Keep inner block markers verbatim.
    return start,len(a)-int(q in ('A848','A408'))
def selections():
    spans={}
    for q,r in initial().items():
        if r['case'] in ['未转','未通'] or not (D/f'raw/{q}.json').exists():continue
        a=visible(q)
        i,j=bounds(q,a)
        spans[q]=a[i:j]
    return spans
if __name__=='__main__':
    vals=selections()
    if '--save' in sys.argv:
        assert len(vals)==32
        put('spans.json',vals)
        for q in vals:assert markup(q)==vals[q]
    else:
        for q,words in vals.items():
            a=visible(q)
            i,j=bounds(q,a)
            print(q,initial()[q]['case'],repr(a[:i]),'||',words[:12],'…',repr(words[-25:]),'||',repr(a[j:]))
