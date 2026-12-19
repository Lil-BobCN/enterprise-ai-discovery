"""Use all serious flags, including concordant ones, plus the close counterexamples below."""
from evidence import *
RECHECK='G128.1 G134.1 G140.1 G141.1 G115.1 G108.1 G137.1 G119.1 G147.1 G138.1 T116.1 T144.1 T159.1 T150.1 T113.1 T121.1 T119.1 T162.1 T129.1 C138.1 C121.1 C113.1 C129.1 C125.1 C102.1 C106.1'.split()
def shortlist():
    initial=records('BR')
    assert len(initial)==164 and all(len(vals)==2 for vals in initial.values())
    ids=set(RECHECK)
    for lane in 'BR':
        for q,group in read(lane+'-panels.json').items():
            if not read('raw/'+q+'.json')['complete']:ids.update(group)
    for code,judgments in initial.items():
        if any('严重' in line or '格式异常' in line for q,line in judgments):ids.add(code)
    assert ids<=initial.keys()
    ids=sorted(ids);random.Random(8799).shuffle(ids)
    return ids
if __name__=='__main__':
    ids=shortlist()
    if not (D/'disputes.json').exists():save('disputes.json',ids)
    assert ids==read('disputes.json')
    run('F')
