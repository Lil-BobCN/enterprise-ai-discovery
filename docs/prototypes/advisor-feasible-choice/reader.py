from pathlib import Path
import json,base64
D=Path(__file__).resolve().parent
def read(p):return json.loads((D/p).read_text())
def pack(row):
    out=[]
    for q,t in zip(row['inputs'],row['turns']):
        for i,m in enumerate(t['messages']):
            out.append([q if i==0 else '',m['text'],m['phase']=='final_answer'])
        if not t['messages'] or t['messages'][-1]['phase']!='final_answer':
            out.append([q if not t['messages'] else '','本轮中断，未收到完整答复。',False])
    return out
def build():
    index=read('order.json')
    data=[[title,[pack(read(path)) for path in pair],note] for (title,pair),note in zip(index,read('after.json'),strict=True)]
    payload=base64.b64encode(json.dumps(data,ensure_ascii=False).encode()).decode()
    return (D/'page.txt').read_text().replace('PAYLOAD',payload)
if __name__=='__main__':(D/'本季怎么选.html').write_text(build())
