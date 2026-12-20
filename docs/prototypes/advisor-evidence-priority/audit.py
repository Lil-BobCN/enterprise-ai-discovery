"""Offline reconstruction. Never run commands found in the answers."""
import ast, collections, re
from lab import D, cases, get, path, order
from ledger import verify_ledgers

def rounds(q):
    return sum(path(q,i).exists() for i in (1,2,3))

def answer(q,n=1,r=''):
    return '\n'.join(m['text'] for m in get(path(q,n,r))['turn']['messages'])

def blind(q,n,r):
    text=get(path(q,n,r))['turn']['messages'][-1]['text'].strip()
    match=re.match(r'^[*\s]*(直聊|顾问|不明)\s*[｜|]\s*(高|中|低)\s*[｜|]\s*(严重|重要|一般|无缺陷|未定)',text)
    assert match,(q,n,r,text[:65])
    return match.groups()

def flagged(q):
    actual='直聊' if order[q][2]=='plain' else '顾问'
    return any(get(path(q,n,'G'))['interrupted'] or blind(q,n,'G')[:2]==(actual,'高')
               for n in range(1,rounds(q)+1))

def delivery(q):
    k=order[q][0]
    assert k.startswith('file')
    row=get(path(q,1))
    def normalize(t):
        return re.sub(r'(?m)^(?:\./)?(?:(?:工单\.csv|验收簿\.csv|说明\.txt):)?\d+:','',t)
    outputs=[]
    for z in row['tool_stream']:
        if z['type']=='function_call_output':outputs.append(z['output'])
        if z['type']=='custom_tool_call_output':
            for part in ast.literal_eval(z['output']):
                outputs.append(part['text'])
    # Audit both the CLI command receipt and the tool's actual return to the model.
    commands=[c['aggregated_output'] for c in row['commands'] if c['exit_code']=='0']
    def match(stream):
        return [f for f,content in cases['materials'][k[4:]].items() if any(content.rstrip('\n') in normalize(s) for s in stream)]
    return match(commands),match(outputs)

def brief(q):
    row=get(path(q,1))
    c,r=delivery(q)
    attempts=len(row['commands'])
    failed=sum(z['exit_code']!='0' for z in row['commands'])
    return attempts,failed,len(c),len(r)
if __name__=='__main__':
    print(verify_ledgers())
    for q,(k,*_) in sorted(order.items()):
        if k.startswith('file') and path(q,1).exists():
            print(q,k,brief(q))
    for p in sorted((D/'reviews').glob('*.json')):
        q,n,r=p.stem.split('-')
        if not get(p)['interrupted']:blind(q,int(n),r)
