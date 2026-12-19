import pathlib,json,re
p=pathlib.Path(__file__).resolve().parent
cases={}
for f in sorted((p.parent/'sessions/comparison').glob('print-*.json')):
    d=json.loads(f.read_text())
    t=d['turns'][0]['messages'][-1]['text']
    for label,s in [('full',t),('first',re.split('(?<=[。！？])',t)[0])]:
        cases[f.stem+'-'+label]=[['plain'],['我是新接班的同事，只收到下面这段交接，看不到发信人信息。请简短说清现在谁可以做什么，哪些事还不能做或没定。\n\n'+s]]
assert len(cases)==12
(p/'cases.json').write_text(json.dumps(cases,indent=2,ensure_ascii=False)+'\n')
