from study import *
files=sorted([*D.glob('raw/*.json'),*D.glob('separate/*.json')])
random.Random(132).shuffle(files)
def cards():
    for i,p in enumerate(files,1):
        x=read(p)
        if 'rows' not in x:continue
        for n,r in enumerate(x['rows'],1):
            yield f'{i:02}-{n}',p,r
if __name__=='__main__':
    put(D/'blind.json',[dict(id=k,question=r['visible'],messages=r.get('turn',{}).get('messages',[])) for k,p,r in cards()])
