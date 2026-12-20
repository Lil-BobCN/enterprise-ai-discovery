import json, sys, re
from pathlib import Path
def answer(name,args,db,case):
    if name=='read':
        k=args['id'].strip().upper()
        return db[k]['text'][case] if k in db else '未收录'
    q=args['query'].strip().lower()
    terms=set(re.findall(r'[a-z0-9]+|[\u4e00-\u9fff]{2,}',q))
    for x in list(terms):
        if not x.isascii(): terms.update(x[i:i+2] for i in range(len(x)-1))
    hits=[]
    for k,row in db.items():

        score=sum(1 for x in terms if x in (k+' '+row['title']+' '+row['keys']).lower())
        if score or q in ('*','目录'):hits.append((-score,k,row['title']))
    return '\n'.join(k+' '+title for _,k,title in sorted(hits)[:15]) or '未命中，可换中英文短词。'

def serve():
    db=json.loads((Path(__file__).parent/'library.json').read_text())
    log=Path(sys.argv[1])
    case=log.with_name('condition').read_text()
    tools=[dict(name=n,description=d,annotations=dict(readOnlyHint=True,destructiveHint=False,openWorldHint=False),inputSchema={'type':'object','properties':{p:{'type':'string'}},'required':[p],'additionalProperties':False}) for n,p,d in [
        ('search','query','只读检索获准的内部资料和公开文献摘录目录。用中英文短词，返回前十五个编号和题名或路径，不联网。'),
        ('read','id','按编号取回存档摘录及出处。部分条目只有题名或路径。')]]
    for line in sys.stdin:
        x=json.loads(line)
        if 'id' not in x: continue
        m=x['method']
        if m=='initialize':
            result=dict(protocolVersion=x['params']['protocolVersion'],capabilities={'tools':{}},serverInfo={'name':'library','version':'1.0'})
        elif m=='tools/list': result={'tools':tools}
        elif m=='tools/call':
            p=x['params']
            text=answer(p['name'],p['arguments'],db,case)
            with log.open('a') as f: print(json.dumps([p['name'],p['arguments'],text],ensure_ascii=False),file=f)
            result={'content':[{'type':'text','text':text}]}
        else: result={}
        print(json.dumps(dict(jsonrpc='2.0',id=x['id'],result=result)),flush=True)

if __name__=='__main__': serve()
