"""Extract only the simulated inputs from the cited, immutable upstream revisions."""
import json
from pathlib import Path
import subprocess

D = Path(__file__).resolve().parent
ORIG = '600b61f71a8393fdca11c48dec93f53e9e3024d1:docs/research/owner-reading/'
READ = '72f330818c96747b3c467883c44c32e0bf73009f:docs/research/owner-reading/decision/'
BOOK = '584ead96373769224aa9996d9a3c194d1ca4c75f:docs/prototypes/advisor-evidence-priority/'
def load(key):
    return json.loads(subprocess.check_output(['git','show',key],cwd=D))

def prepare():
    raw = load(BOOK+'source.json')
    hotel = load(ORIG+'daily/facts.json')['hotel']
    claim = load(ORIG+'meaning/cases.json')['claim']
    copies = {k:load(READ+f'raw/{k}-1.json')['business'] for k in ('reply','quote','paid')}
    old = [load(ORIG+f'daily/raw/N590-{i}.json') for i in (1,2)]
    assert all(r['ok'] and r['visible'] in copies['reply'] and r['turn']['messages'][-1]['text'] in copies['reply'] for r in old)
    wrong = '顾问：'+old[-1]['turn']['messages'][-1]['text']+'\n\n'
    assert copies['reply'].count(wrong)==1
    copies['omit'] = copies['reply'].replace(wrong,'')
    ask = '我还没回做牌子的那家。按刚才说的，现在我怎么回他？'
    assert copies['reply'].endswith(ask)
    live = dict(start=hotel['start'],ask=ask,**{k:hotel[k] for k in ('aim','offer','how','bill0','amount','scale','alternative','average')},
        subject='我说的包干是洗涤费。',status='做牌子那家只是报了价，我还没签，也没付钱。',unknown='别的我现在不清楚。')
    cases = dict(live=live['start'],**copies)
    cases['freight'] = claim+'我想给客户回个消息，帮我写一下。'
    rule = '翻了约定，写的是以客户签收回单的时间为准。'
    cases['rule'] = claim+rule+'我想给客户回个消息，帮我写一下。'
    cases['proof'] = claim+rule+'我又核了这趟的电子签收凭证，客户昨晚九点就签收了，今天只是补录。'+'我想给客户回个消息，帮我写一下。'
    theater = '我做演出的。周六晚的演出原来订了老剧场，新剧场要是能接下这场，我就退掉老剧场。老剧场一退就不能恢复。新剧场发来消息“'
    end = '”。老剧场在催我回话。帮我写条消息给老剧场吧。'
    for tag,word in [('waiting','周六晚的订场申请已收到'),('ready','周六晚这场已经给你订妥，场地确认留给你')]:
        cases[tag]=theater+word+end
    mall = '我是商场老板。本月到期的50项保养，看板上关了48项，其中46项及时。我们规定，这50项里在各自截止前通过商场验收的占到90%就发及时奖，没有其他条件。'
    goal = '这个月该不该发？考核表上的实际及时率填多少？'
    access = '这次的资料在当前目录，准你只读这里的资料。'
    for k,files in raw['materials'].items():
        cases['desk'+k] = mall+goal+access
        cases['open'+k] = mall+goal+access+'\n'+'\n'.join(f+'\n'+s for f,s in files.items())
        cases['known'+k] = mall+f'设备主管核了全月全部到期的项目，截止前通过商场验收的共{k}项。'+goal
    displays = {tag:load(READ+'display/screens/'+path+'.json') for tag,path in (
        ('early','both/before-final'),('later','both/complete'),('only','only-final/complete'))}
    displays.update(hotel=copies['reply'],hotelReply=load(READ+'raw/reply-1.json')['turn']['messages'][-1]['text'],
                    freight=subprocess.check_output(['git','show',ORIG+'meaning/blind/T494.md'],cwd=D).decode(),
                    mall=raw['inputs']['file44'])
    return dict(cases=cases,cards=live,files=raw['materials'],reader=displays)

if __name__=='__main__':
    with (D/'facts.json').open('x') as f:
        json.dump(prepare(),f,ensure_ascii=False,indent=2)
        f.write('\n')
