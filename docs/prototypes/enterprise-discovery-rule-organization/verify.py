"""核对封存及脱敏记录，不自动评判顾问回答。"""
from pathlib import Path
from collections import Counter
import sys, json, re
from preflight import digest
from prepare import HERE, RC15, RC2, extract
from runner import read, valid, good, contents
from entry import PREFIX

def verify():
    manifest=read("seal.json")
    for f,d in manifest.items():
        assert digest((HERE/f).read_bytes())==d,f
    assert {str(p.relative_to(HERE)) for p in (HERE/"variants").rglob("*") if p.is_file()}=={p for p in manifest if p.startswith("variants/")}
    variants={k:(HERE/"variants"/k/"SKILL.md").read_text() for k in ["rc15","rc2","core","first"]}
    assert variants["rc15"] == extract(RC15) and variants["rc2"] == extract(RC2)
    assert Counter(variants["rc15"].splitlines())==Counter(variants["first"].splitlines())
    order,cases=read("order.json"),read("inputs.json")
    assert len(order)==110 and sum(len(cases[r["case"]]) for r in order)==290
    assert [r["slot"] for r in order]==list(range(1,111))
    assert {(r["case"],r["group"],r["repeat"]) for r in order}=={
        (c,g,n) for c in cases for g in ["direct",*variants] for n in (1,2)}
    print("封存通过",len(manifest),"件，110 个会话，最多 290 轮")
    if "--sealed" in sys.argv: return
    seen=set()
    turns=requests=0
    for path in sorted((HERE/"sessions").glob("*.json")):
        s=read(path)
        assert {k:s[k] for k in order[0]}==order[int(path.stem)-1]
        inputs=cases[s["case"]]
        prefix="" if s["group"]=="direct" else variants[s["group"]]+"\n"+PREFIX
        assert s["startup_bytes"]==len(prefix.encode())
        expected_files={"rules/"+p:d for p,d in contents(HERE/"variants/core/rules").items()} if s["group"]=="core" else {}
        assert s["work_files"]==expected_files
        assert len(inputs)>=len(s["turns"])
        if s["stop"]=="脚本结束": assert len(inputs)==len(s["turns"])
        prompts=[]
        routes=0
        for i,t in enumerate(s["turns"]):
            turns+=1
            prompts.append((prefix if i==0 else "")+inputs[i])
            assert t["user"]==inputs[i] and digest(prompts[-1])==t["prompt_sha256"]
            assert t["thread_hash"]==s["turns"][0]["thread_hash"]
            if i==0:
                assert t["thread_hash"] not in seen
                seen.add(t["thread_hash"])
            start,end=t["request_range"]
            assert start==routes and end<=len(s["routes"])
            routes=end
            if s["stop"]=="脚本结束":
                assert valid(t["audit"],prompts) and good(s["routes"][start:end])
                assert t["messages"] and t["exit"]==0 and not t["errors"] and not t["timeout"]
        assert routes==len(s["routes"])
        requests+=routes
    print(len(seen),"个可定位会话，",turns,"轮，",requests,"次代理请求")
if __name__=="__main__": verify()
