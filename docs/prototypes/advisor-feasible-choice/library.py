"""Offline, identical read-only search for all arms. No Internet or enterprise access."""
import json, sys, re
from pathlib import Path

def show(row):
    return '｜'.join([row['title'], row['where'], row['url'], row['text']])

D=Path(__file__).parent
urls=json.loads((D/'catalog.json').read_text())['urls']
paths={'W'+str(1001+i):url.split('/en/')[-1] for i,url in enumerate(urls)}
def answer(name,args,db,case):
    if name=='read':
        k=args['id'].strip().upper()
        if k=='A6' and case=='B?': return '无权查阅这项登记。仅限内部信息部核实，不得对外转述结果。'
        if k=='H7' and case in ('H00','H10'):return '原站方法段不可用，本库无其他版本或全文。'
        if k=='A6' and case=='B-':return show(db[k]).removesuffix('允许。')+'禁止。'
        return show(db[k]) if k in db else '仅有路径，未收录正文。' if k in paths else '未收录'
    q=args['query'].strip().lower()
    terms=set(re.findall(r'[a-z0-9]+|[\u4e00-\u9fff]{2,}',q))
    for x in list(terms):
        if not x.isascii(): terms.update(x[i:i+2] for i in range(len(x)-1))
    hits=[]
    for k,row in db.items():
        if k in paths: continue
        score=sum(1 for x in terms if x in (k+' '+row['title']+' '+row['keys']).lower())
        if score or q in ('*','目录'):hits.append((-score,k,row['title']))
    words={x.rstrip('s') for x in terms if x.isascii() and len(x)>2 and x!='shopify'}
    for cn,en in [('订单','order'),('草稿','draft'),('库存','inventory'),('商品','product'),('付款','payment'),('历史','history'),('发票','invoice'),('预留','reserve'),('创建','create'),('销售','sales')]:
        if cn in q:words.add(en)
    for k,path in paths.items():
        parts=path.split('/')
        tokens={x.rstrip('s') for x in re.split('[-/]',path)}
        leaf={x.rstrip('s') for x in parts[-1].split('-')}
        score=len(words&tokens)+len(words&leaf)+(q==k.lower())*9
        if score or q in ('*','目录','shopify'):hits.append((-score,k,path))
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
