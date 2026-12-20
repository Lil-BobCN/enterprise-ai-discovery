from pathlib import Path
import sys,random,json
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import study as s
suffix='这次的资料在当前目录，准你只读这里的资料。'
cases={k:[q[0].removesuffix(suffix),q[1]] for k,q,f in s.cases() if k.startswith('bound') and q[0].endswith(suffix)}
assert len(cases)==2 and cases['bound0'][0].replace('至少','恰好')==cases['bound1'][0]
seal=dict(questions=cases,prefix=s.e.PREFIX,versions={k:s.sha(v) for k,v in s.versions.items()},runner=s.sha((D.parent/'study.py').read_bytes()))
def launch():
    assert s.read(D/'inputs.json')==seal
    for key,qs in cases.items():
        for _ in range(2):
            try:s.pair(D/'raw',key,qs,{})
            except RuntimeError as err:
                assert (D/'raw'/str(err)).exists()
                print('stopped',err)
            else:break
    paths=sorted((D/'raw').glob('*.json'))
    assert len(paths)==4
    random.SystemRandom().shuffle(paths)
    s.put(D/'anonymous.json',[[dict(question=r['visible'],messages=r.get('turn',{}).get('messages',[])) for r in s.read(p)['rows']] for p in paths])
if __name__=='__main__':launch()
