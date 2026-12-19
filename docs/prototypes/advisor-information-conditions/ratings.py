from final_panel import *
import records,repair,count
from collections import defaultdict

def mapping():
    ans={}
    for i in range(9):
        for t in (1,2,3):ans.update(panels(i,t))
    for t in (1,2,3):ans.update(jobs_for(t))
    for mod in (records,repair,count):ans.update(mod.file_groups())
    return ans

def ratings():
    book=defaultdict(list)
    for label,ids in mapping().items():
        p=D/f'reviews/{label}.json'
        if not p.exists():continue
        text=messages(get(p))[-1]
        for x in ids:
            found=[l for l in text.splitlines() if re.search(r'(?<![A-Z0-9])'+re.escape(x)+r'(?![0-9])',l)]
            if not found and label=='1-1-y2':found=[l for l in text.splitlines() if l.startswith(x.split('.')[0]+'|')]
            line=' '.join(found)
            severity=re.search('无缺陷|严重|重要|一般|未定',line.split('|')[2] if line.count('|')>=3 and not line.startswith('|') else line)
            book[x].append((label,severity[0] if severity else '见原判',line))
    return book

def conflicts(book):
    return [x for x,r in book.items() if len(r)==2 and r[0][1]!=r[1][1] and '严重' in (r[0][1],r[1][1])]
if __name__=='__main__':
    b=ratings()
    print('read',len(b),'unparsed',[(q,x[0]) for q,w in b.items() for x in w if x[1]=='见原判'])
    print('serious disagreements',conflicts(b))
    print('serious',[q for q,w in b.items() if any('严重'==x[1] for x in w)])
