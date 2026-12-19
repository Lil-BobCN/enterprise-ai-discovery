"""Build an offline walkthrough with actual visible answers, no model calls."""
from repair import *
from final_panel import last
import count
def build():
    rows={}
    for q,k in key().items():
        case,j,r=k.split('-')
        if q.startswith('Q') and case=='award':case='initial'
        row=dialogue(q)
        rows[f'{case}-{j}-{r}']=[q,row]
    for q,k in get(D/'choice.json')['blind'].items():
        case,j,r=k.split('-')
        if case=='award':case='chosen'
        rows[f'{case}-{j}-{r}']=[q,last(q)]
    for q,(n,j,r) in (meta()['order']|count.meta()['order']).items():
        row=get(D/f'records/{q}.json')
        rows[f'file{n}-{j}-{r}']=[q,[dict(input=meta()['opening'],output=messages(row)[0])]]
    for q,x in get(D/'handoff.json').items():
        case,j,r=key()[x['source']].split('-')
        rows[f"{case}_{x['condition']}-{j}-{r}"]=[q,dialogue(q)]
    return (D/'viewer.template').read_text().replace('/*DATA*/',json.dumps(rows,ensure_ascii=False).replace('</','<\\/'))
if __name__=='__main__':(D/'对照原话.html').write_text(build())
