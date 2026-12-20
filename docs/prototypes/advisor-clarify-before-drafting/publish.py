"""Render the evidence without making new requests."""
from html import escape
import json
from study import D,read,raw,transcript,scenarios,expect
def render(preview=False):
    s=read('seal.json')
    notes={k:v for k,*v in [row.split('\t') for row in (D/'observations.tsv').read_text().splitlines()]}
    assert notes.keys()==s['order'].keys()
    paired={(r['case'],r['rep'],r['arm']):k for k,r in s['order'].items()}
    checks={k:j for j,k in s['review'].items()}
    items={}
    lines=['# 老板在每一轮实际能读到什么','',
           '全是模拟。先看每轮开头老板说了什么，再看两边当时的答复。表内为主持复核。展开可读完整原句，包括错字和排版符号。独立初判另见每一场的链接。原版和试改分别起草，同一条路径的两次互不相见。','',
           ' · '.join(f'[{k}](#{k})' for k in scenarios),'']
    for name,ps in scenarios.items():
        lines+=['## '+name,'']
        items[name]=[]
        for n,p in enumerate(ps):
            line=dict(owner=p,expect=expect[name][n],pairs=[])
            items[name].append(line)
            lines+=[f'### 第 {n+1} 轮','',f'**老板**　{p}','','**当时的依据**　'+line['expect'],'',
                    '| 次数 | 版本和原件 | 对照老板的话复核 | 独立初判 |','|---|---|---|---|']
            for i in (1,2):
                pair=[]
                line['pairs'].append(pair)
                for arm in ('原版','试改'):
                    k=paired[name,i,arm]
                    assert len(notes[k])==len(ps)
                    answer='\n\n'.join(transcript(k)[n]['顾问'])
                    pair.append(dict(id=k,version=arm,text=answer,note=notes[k][n]))
                    j=checks[k]
                    status='预览' if preview else '整场' if raw(j)['ok'] else '未完成'
                    lines.append(f'| {i} | [{arm} · {k}](raw/{k}.json) | {notes[k][n]} | [{status}](raw/{j}.json) |')
            lines+=['','<details>','<summary>看这轮四份未经改写的答复</summary>','']
            for i,pair in enumerate(line['pairs'],1):
                for a in pair:
                    lines+=[f"**第 {i} 次 · {a['version']}**",'','<blockquote><p>'+escape(a['text']).replace('\n','<br>')+'</p></blockquote>','']
            lines+=['</details>','']
    data=json.dumps(items,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return {'逐轮回放.html':(D/'demo.template').read_text().replace('__DATA__',data),
            'index.md':'\n'.join(lines)}
if __name__=='__main__':
    for file,contents in render().items():(D/file).write_text(contents)
