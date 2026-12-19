"""将脱敏对话与盲评记录打进单个离线 HTML。只回放观察，不模拟顾问作答。"""
import json
from pathlib import Path
from runner import read,HERE
from blind import answer

def build():
    index=read("review/index.json")
    items={}
    for s in read("order.json"):
        path=HERE/("sessions/%03d.json"%s["slot"])
        if not path.exists(): continue
        rec=read(path)
        turns=[]
        for n,t in enumerate(rec["turns"],1):
            key=f'{s["slot"]}.{n}'
            score=index.get(key,{})
            turns.append([answer(t),"\n".join(m["text"] for m in t["messages"]),score.get("reason","没有可用盲评"),score.get("id","—"),t["duration_ms"]])
        items.setdefault(s["case"],[]).append(dict(rep=s["repeat"],group=s["group"],turns=turns,slot=s["slot"],stop=rec["stop"]))
    data=json.dumps([read("inputs.json"),items],ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    (HERE/"compare.html").write_text((HERE/"viewer.template").read_text().replace("__DATA__",data))
if __name__=="__main__":build()
