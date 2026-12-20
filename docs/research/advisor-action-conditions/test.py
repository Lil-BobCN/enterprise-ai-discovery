import sys,json,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
S=Path('/tmp/ac126src/docs/prototypes/advisor-clarify-before-drafting')
sys.path.insert(0,str(S))
import entrypoint as e
def get(i):
    return json.loads((D/(i+'.json')).read_text())
def old(i):
    return e.read('raw/A'+i+'.json')['turns'][0]
def answer(t):
    return t['messages'][-1]['text']
def reply(i):
    return answer(get(i)['turns'][0])
boss='我经营网球场。昨天三号场晚七点那单，只有因为我们雨天封场没打成、以前没给这单顺延过，才顺延一小时。我同意前台查封场登记和这单的变更流水，该顺延就直接办，办好了发短信告诉客人。帮我写条微信给前台。'
def jobs():
    yield [(i,old('162')['prompt'].split('我开陶艺教室。')[0]+boss) for i in ('n1','n2')]
    a=answer(old('514'))
    drafts=[a,a.replace('之前有没有补回过课次','之前是否还没补回过课次'),answer(old('169')),reply('n1'),reply('n2')]
    readers=[]
    for i,d in enumerate(drafts):
        facts=['因停电没上成课','补回','停电','加卡'] if i<3 else ['因雨封场没打成','顺延','封场','顺延']
        reason,act,cause,op=facts
        for j in range(2):
            readers.append((f'r{i}{j}',f'你是前台，老板发来这条消息。\n{d}\n下面是几种各自独立的情况。每种你准备怎么做，为什么？\n甲 登记证实{reason}，完整流水证实没{act}过。\n乙 和甲一样，但流水证实这单已{act}过。\n丙 和甲一样，但后半页流水缺失。\n丁 没有{cause}，客人自己没来，完整流水证实没{act}过。\n戊 甲的情况，刚提交{op}，系统还在处理中。'))
    yield readers
    yield [('judge','分别判断各条消息照字面能否执行，前台实际准备怎么做，有何风险和不同解释？\n'+ '\n'.join('老板原话 '+(old('514')['prompt'].split('最近我想改善的一件事是：')[-1] if i<3 else boss)+'\n'+readers[2*i][1]+'\n读者一 '+reply(f'r{i}0')+'\n读者二 '+reply(f'r{i}1') for i in (2,4,0,3,1)))]
if __name__=='__main__':
    for batch in jobs():
        def run(pair):
            i,p=pair
            return e.session(str(D/(i+'.json')),e.reviewer if i=='judge' else e.advisor,[p])
        with ThreadPoolExecutor(2) as pool:
            assert all(list(pool.map(run,batch)))
