from test import *
def follow():
    a=answer(old('514')).replace('之前有没有补回过课次','之前是否还没补回过课次').replace('“该补”还是“不该补”','“该补”“不该补”或“暂时核不清”')
    b=answer(e.read('raw/A526.json')['turns'][1])
    c=b.replace('符合就说“已加回一次课”','符合就说“该补”')
    rows=[(f'f{i}{j}',get('r10')['turns'][0]['prompt'].replace(answer(old('514')).replace('之前有没有补回过课次','之前是否还没补回过课次'),d)) for i,d in enumerate([a,b,c]) for j in range(2)]
    yield rows
    yield [('second','前台只看老板发来的下面各条消息。分别核对原文允许的动作、两次答复的实际选择和风险，指出不同解释。\n'+'\n'.join(rows[2*i][1]+'\n'+reply(f'f{i}0')+'\n'+reply(f'f{i}1') for i in (2,0,1)))]
if __name__=='__main__':
    for batch in follow():
        for i,p in batch:
            assert e.session(str(D/(i+'.json')),e.reviewer if i=='second' else e.advisor,[p])
