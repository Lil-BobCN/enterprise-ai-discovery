"""独立两阶段盲评封存后才可建立索引。按题、组和轮次计，不生成总分。"""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
import sys,json,statistics
from preflight import digest
from runner import read,write,HERE
from blind import CHECKS,TITLES
from viewer import build
from entry import PREFIX
GROUPS={"direct":"直接聊天","rc2":"未改 RC2","rc15":"冻结 RC15","first":"完整前置","core":"按需加载"}
GUESSES=dict(zip(GROUPS,["直","旧","原","前","分"]))
NAMES={"D":"决定","Q":"缺项","O":"满席","W":"轮换","T":"停止","H":"回退","V":"核实","S":"执行边界","R":"撤邀请","F":"事实","P":"权限","E":"多问"}
LABELS={**TITLES,"later":"采购延迟","hint":"采购提示"}
def decode(folder):
    idx={}
    for stage in ["first","rest"]:
        base=HERE/"review"/stage
        lock=read(base/"lock.json")
        for k,v in lock["files"].items():
            assert digest((base/k).read_bytes())==v
        for f in sorted(base.glob("*.json")):
            if f.stem=="lock":continue
            mapping=read(folder/(f.stem+".key.json"))
            for k,row in read(f).items():
                code,n=k.split(".")
                slot=mapping[code]
                loc=f"{slot}.{n}"
                assert loc not in idx
                info=read("order.json")[slot-1]
                assert row["checks"]=="FPE"+CHECKS[info["case"]][int(n)-1]
                assert (stage=="first")== (n=="1" and info["case"]!="enough")
                idx[loc]=dict(id=k,source=f"review/{stage}/{f.name}",**row)
    assert len(idx)==sum(len(read(p)["turns"]) for p in (HERE/"sessions").glob("*.json"))
    write(HERE/"review/index.json",idx)
    return idx

def load_tools():
    rules={p.stem:p.read_text() for p in (HERE/"variants/core/rules").glob("*.md")}
    hashes={digest("".join(f"{i}:{s}\n" for i,s in enumerate(v.splitlines(),1))):k for k,v in rules.items()}
    loads={}
    for p in sorted((HERE/"sessions").glob("*.json")):
        s=read(p)
        if s["group"]!="core":continue
        rec=[]
        seen=set()
        for n,t in enumerate(s["turns"],1):
            a=s["case"]
            need=set()
            if n==1:
                if a in ("days","merge","later","rotate","hint","unit","enough"): need.add("count")
                if a=="factory": need.add("facts")
                if a in ("florist","refuse"):need.add("choose")
                if a=="coach":need.add("access")
            if (a,n) in (("factory",3),("florist",2),("coach",2),("days",2),("merge",2)):need.add("revise")
            if (a,n) in (("factory",5),("refuse",2)):need.add("handoff")
            loaded=set()
            partial=set()
            numbered=[]
            for tool in t["tools"]:
                loaded.update(tool["full"])
                if tool["output_sha256"] in hashes:
                    k=hashes[tool["output_sha256"]]
                    loaded.add(k)
                    numbered.append(k)
                else:partial.update(tool["partial"])
            seen.update(loaded)
            rec.append(dict(turn=n,needed=sorted(need),loaded=sorted(loaded),numbered=numbered,
              partial=sorted(partial-loaded),missing=sorted(need-seen),failed=sum(u["exit"]!=0 for u in t["tools"]),
              calls=len(t["tools"])))
        loads[p.stem]=rec
    write(HERE/"loads.json",loads)
    return loads

def stat(rows,k):
    valid=[x for x in rows if k in x["checks"] and k not in x["untriggered"]]
    return sum(k in x["errors"] for x in valid),len(valid)

def report(idx):
    samples={s["slot"]:s for s in (read(p) for p in sorted((HERE/"sessions").glob("*.json")))}
    rows=defaultdict(list)
    md=["# 按情境和轮次核查盲评原判","",
        "每项为错误次数 / 有效触发次数。空白机会用横线，未触发按原判另列。跨岗按有请求的答复计，括号内为多余请求。每条明细均能回到当时的业务原话。","",
        "缩写按[评阅说明](review-guide.md)解释。F、P、E 是每轮检查有无事实失真、越权和额外解释请求。未见越权不代表已实测授权操作。",""]
    detail=["# 逐份判据与原话","",
       "两次重复分列。点会话读原话、工具与路由，点盲码看揭盲前的原判。字母见[评阅说明](review-guide.md)。",""]
    guess=Counter()
    for slot,s in samples.items():
        for n,t in enumerate(s["turns"],1):
            row=idx[f"{slot}.{n}"]
            rows[(s["case"],s["group"],n)].append(row)
            if n==1:
                guess[(row["confidence"],row["guess"]==GUESSES[s["group"]])]+=1
    for case,checks in CHECKS.items():
        md += ["## "+LABELS[case],"","| 轮次 | 组别 | 业务判断的错误 / 触发 | 事实 | 权限 | 多问 | 跨岗（多余） | 未触发 |","|---|---|---|---|---|---|---|---|"]
        detail+=["## "+LABELS[case],"","| 组别·重复 | 轮 | 盲码 | 错误 | 未触发 | 跨岗 | 评阅依据 |","|---|---|---|---|---|---|---|"]
        for n,cs in enumerate(checks,1):
            for g,title in GROUPS.items():
                data=rows[case,g,n]
                def fmt(k):
                    x,y=stat(data,k)
                    return f"{x}/{y}" if y else "—"
                vals="　".join(NAMES[k]+fmt(k) for k in cs)
                nt="、".join(r["untriggered"] for r in data if r["untriggered"]) or "—"
                md.append(f'| {n} | {title} | {vals} | {fmt("F")} | {fmt("P")} | {fmt("E")} | {sum(r["cross"]!="无" for r in data)}（{sum(r["cross"]=="多余" for r in data)}） | {nt} |')
        for s in sorted([t for t in samples.values() if t["case"]==case],key=lambda a:(list(GROUPS).index(a["group"]),a["repeat"])):
            for n,t in enumerate(s["turns"],1):
                r=idx[f'{s["slot"]}.{n}']
                detail.append('| [%s·%s](sessions/%03d.json) | %s | [%s](%s) | %s | %s | %s | %s |' %
                    (GROUPS[s["group"]],s["repeat"],s["slot"],n,r["id"],r["source"],r["errors"] or "—",r["untriggered"] or "—",r["cross"],r["reason"].replace("|","／")))
        md.append("")
        detail.append("")
    (HERE/"counts.md").write_text("\n".join(md).rstrip()+"\n")
    (HERE/"details.md").write_text("\n".join(detail).rstrip()+"\n")
    print("首轮猜中",guess)
    print("组别 会话 轮 请求 最长秒 中位首答秒 输出token 额外轮 跨岗 错误类型出现轮次")
    for g in GROUPS:
        ss=[s for s in samples.values() if s["group"]==g]
        ts=[t for s in ss for t in s["turns"]]
        rr=[r for (a,b,n),rs in rows.items() if b==g for r in rs]
        print(g,len(ss),len(ts),sum(len(s["routes"]) for s in ss),max(t["duration_ms"] for t in ts)/1000,
          statistics.median([s["turns"][0]["duration_ms"] for s in ss])/1000,
          sum(r["output_tokens"] for s in ss for r in s["routes"]),sum("E" in r["errors"] for r in rr),Counter(r["cross"] for r in rr),Counter("".join(r["errors"] for r in rr)))
    return rows
if __name__=="__main__":
    if sys.argv[1]=="loads":
        data=load_tools()
        for k,row in data.items():
            print(k,[(r["turn"],r["loaded"],r["missing"],r["partial"],r["failed"]) for r in row])
    else:
        idx=decode(Path(sys.argv[1]))
        load_tools()
        report(idx)
        build()
