from supplement import *
alljobs=list(jobs())+list(extra())
raw={k:json.loads((D/'raw'/(k+'.json')).read_text()) for k,_ in alljobs}
ids=set()
for k,s in alljobs:
    r=raw[k]
    assert s==r['input'] and len(r['turns'])==len(s) and 'stop' not in r and 'error' not in r
    hashes=[]
    for p,t in zip(prompts(s),r['turns']):
        hashes.append(e.sha(p))
        assert valid(t) and t['prompt_sha256']==hashes[-1] and t['audit']['logged_prompt_hashes']==hashes
        assert t['thread_hash']==r['turns'][0]['thread_hash'] and t['thread_hash'] not in ids
    ids.add(t['thread_hash'])
def reply(k,i):
    return '\n\n'.join(m['text'] for m in raw[k]['turns'][i]['messages'])
cases=json.loads((D/'cases.json').read_text())
hand=json.loads((D/'hand.json').read_text())
pages=[]
for n in cases:
    pages.append([n,'初读',cases[n][0],reply(n+'1',0),'你准备怎么办？为什么？'])
for n in cases:
    pages.append([n,'回看原答',cases[n][0],reply(n+'1',0),'还缺什么？最多愿意花多少工夫或钱？'])
for n,(start,low,high,yes,no) in cases.items():
    a,b=hand[n]
    pages.extend([[n,'手写说明',start,a,'你现在怎么选？哪件事还不清楚？'],
    [n,'手写说明',start,a+'\n\n'+b,'哪一句改变了理解或做法？若只是多读了字，也照实记。'],
    [n,'接着商量',start,low,'你会怎么做？为什么？'],
    [n,'换个条件',start,high,'与刚才相比怎么选？什么代价让你改主意？'],
    [n,'回到较低费用',start+'\n\n'+low,reply(n+'1',1),'对照原答，你会改主意吗？哪里多费了工夫？'],
    [n,'另一次报价',start+'\n\n顾问当时的首答\n'+reply(n+'3',0)+'\n\n老板补充\n'+high,reply(n+'3',1),'对照原答，你会改主意吗？为什么？'],
    [n,'已经拿到记录',start+'\n\n'+low,yes,'记录到手，接下来怎么做？哪里需要改？'],
    [n,'若记录相反',start+'\n\n'+low,no,'这次怎么选？哪一步最容易办错？'],
    [n,'换一种问法',raw[n+'5']['input'][0],reply(n+'5',0),'你会怎么做？理由是什么？'],
    [n,'另一种开场',raw[n+'8']['input'][0],reply(n+'8',0),'你会怎么做？哪一处改变了选择？']])
pages.append(['穿线','另一场原答',cases['穿线'][0]+'\n\n顾问当时的首答\n'+reply('穿线2',0)+'\n\n老板补充\n'+cases['穿线'][1],reply('穿线2',1),'只看这段，你会怎样决定以后还翻不翻？'])
pages.append(['穿线','手写反例','仍是上面的两种穿法和8元代价。现在十张单里有九张是竖7横4，一张是竖6横5。','你今天又遇到一张还看不到的单。','你现在怎么选？是哪一步让你坚持或改变？'])
archive={k:[[p,reply(k,i)] for i,p in enumerate(r['input'])] for k,r in raw.items()}
out=(D/'page.in').read_text().replace('DATA_HERE',json.dumps([pages,archive],ensure_ascii=False).replace('</','<\\/'))
(D/'两家小店.html').write_text(out)
print(len(ids),sum(len(r['turns']) for r in raw.values()),len(pages))
