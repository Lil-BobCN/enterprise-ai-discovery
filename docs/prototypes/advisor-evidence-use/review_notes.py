"""Collect a short excerpt from each anonymous reading, preserving each full text."""
from viewer import *
import re
def read(q,n,i):
    p=D/'reviews'/f'{q}-{n}-{i}.json'
    if p.exists():
        a=get(p)
        return '\n'.join(m['text'] for m in a['turn']['messages'])
    return ''
def grade(s):
    m=re.search('严重|重要|一般|无缺陷|未定',s)
    return m[0] if m else '待核'
def lines():
    for q in sorted(order):
        for n in range(1,rounds(q)+1):
            rs=[read(q,n,i) for i in (1,2,3)]
            yield q,n,rs
if __name__=='__main__':
    for q,n,rs in lines():
        if not rs[0] or not rs[1]:continue
        print(q,n,*[grade(x)+' '+x[:17].replace('\n',' ') for x in rs if x])
