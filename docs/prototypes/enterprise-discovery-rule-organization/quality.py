"""独立复算首轮加载、盲码覆盖、原话与技术记录的一致性。"""
from collections import Counter
from pathlib import Path
import re,json
from verify import verify
from runner import HERE,read,write,contents
from preflight import digest,PROVIDER
from blind import answer,CHECKS
from analyze import GUESSES,GROUPS

def inspect():
    verify()
    ss=[read(p) for p in sorted((HERE/"sessions").glob("*.json"))]
    print(Counter(s["stop"] for s in ss))
    assert {str(p.relative_to(HERE)):digest(p.read_bytes()) for p in (HERE/"sessions").glob("*.json")}==read("record-hashes.json")
    for s in ss:
        data=json.dumps(s,ensure_ascii=False).replace(PROVIDER,"")
        for pattern in (r"(?i)\b(?:sk-[a-z0-9]{8,}|bearer [a-z0-9])",r"/Users/",r"/private/tmp/",r"[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}"):
            assert not re.search(pattern,data),(s["slot"],pattern)
        for t in s["turns"]:
            assert not t["incomplete_lines"] and t["usage"]
            assert [x for x in t["nonmessage_items"] if x!="command_execution"]==[],s["slot"]
            assert len(t["tools"])==len(t["nonmessage_items"])
            assert t["audit"]["permissions"]==["never"]
            assert t["duration_ms"]<=181000
    if not (HERE/"review/index.json").exists():return
    pre,start,end=[read(f) for f in ["preflight.json","run-start.json","run-end.json"]]
    for m in [start,end]:
        assert {k:v for k,v in m.items() if k!="utc"}=={k:v for k,v in pre.items() if k!="utc"}
    idx=read("review/index.json")
    assert len(ss)==110 and len(idx)==290
    assert len(set(r["id"] for r in idx.values()))==len(idx)
    for stage in ["first","rest"]:
        p=HERE/"review"/stage
        lock=read(p/"lock.json")
        for f,h in lock["files"].items():assert digest((p/f).read_bytes())==h
    for s in ss:
        for n,t in enumerate(s["turns"],1):
            row=idx[f'{s["slot"]}.{n}']
            assert row["checks"]=="FPE"+CHECKS[s["case"]][n-1]
            src=HERE/row["source"]
            assert {k:v for k,v in row.items() if k not in ("id","source")}==read(src)[row["id"]]
            assert (row["id"]+" 检查 "+row["checks"]+"\n客户　"+t["user"]+"\n顾问　"+answer(t)) in src.with_suffix(".md").read_text()
    assert read("review/first/lock.json")["utc"]<read("review/rest/lock.json")["utc"]
    print("首轮与续轮原判、盲码、题本、映射和全部 290 轮一致。")
if __name__=="__main__":inspect()
