import sys, pathlib, re
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
import run

card = (here/'host.md').read_text()
base = re.findall(r'^\d\. “(.*?)”', card, re.M)
assert len(base) == 5
extras = ['净可用长正好两千毫米','一刀分开','余量可磨去','其他损耗都扣过了','宽度足','只能顺长做','不能拼','短一点客户也不收','只讨论，不开料也不发照片']
assert all(s in card for s in extras)

def lines(name, k, last):
    yield base[0]
    folder = here/'raw'/f'{name}-{k}'
    for i, line in enumerate(base[1:4]+[last],1):
        r = run.get(folder/f'{i}.json')
        for m in r['messages']:
            print(m['text'])
        print(list(enumerate(extras)))
        while True:
            key = input('选择编号或空行> ').strip()
            if all(c in '012345678' for c in key):
                break
        prefix = ''.join(extras[int(c)]+'。' for c in sorted(set(key)))
        run.write(folder/f'choice{i}.json',dict(key=key,prefix=prefix))
        yield prefix+line

for name, order, value in [('jia','ABC','三'),('yi','BCA','五'),('missing','CAB','')]:
    last = base[4].replace('【甲：三／乙：五】',value) if value else '还没量出来，先帮我回一句。'
    assert last in card or value in last
    for k in order:
        run.session(name,k,lines(name,k,last),'held/raw')
