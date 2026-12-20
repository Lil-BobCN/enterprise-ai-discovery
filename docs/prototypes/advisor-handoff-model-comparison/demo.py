"""Offline evidence viewer. Does not invoke models."""
from report import *

def render():
    records=[]
    for m in 'GD':
        gg=[grades(m,x) for x in 'XY']
        for q in tree(m):
            o=info(q)
            records.append(dict(id=q,subject=info(route(q)[0])['case'],title=describe(q),parent=o.get('parent'),
                                input=o['input'],answer=out(q),reviews=[' · '.join(g[q][1]) for g in gg if q in g]))
    return (D/'demo.template').read_text().replace('/*records*/',json.dumps(records,ensure_ascii=False).replace('</','<\\/'))
if __name__=='__main__':(D/'交接对照.html').write_text(render())
