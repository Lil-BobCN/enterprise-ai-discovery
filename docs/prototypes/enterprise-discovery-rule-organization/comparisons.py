"""按同一问题、轮次及相同条件并排看重复，不把多项错误加成总分。"""
from analyze import *
from collections import Counter

def pairs():
    index=read("review/index.json")
    loc={(s["case"],s["group"],s["repeat"]):s["slot"] for s in read("order.json")}
    figures=[]
    def row(case,group,rep,n):
        return index.get(f"{loc[case,group,rep]}.{n}")
    def code(r,k):
        if r is None:return "未测"
        if k in r["untriggered"]:return "·"
        return "错" if k in r["errors"] else "—"
    headings=["# 两次重复逐项对照","",
      "只列有差异或有失败、未触发的项目。每格从左到右是第一次、第二次。错表示盲评记错，— 表示当轮该项未见错误，· 表示未触发。相同题面上的两次是重复观察，不能推断总体胜率。跨岗详见[分项分母](counts.md)，[逐轮明细](details.md)可回到每条依据。","",
      "先在右侧三列看原版与两份样稿，再把每份同未改 RC2 比，最左两列比较直接聊天与未改 RC2。任一组没有触发时不把它算成优势。下表保留原判，争议单列在报告。",""]
    for case,checks in CHECKS.items():
        headings += ["## "+LABELS[case],"","| 轮次及项目 | "+" | ".join(GROUPS.values())+" |","|---|---|---|---|---|---|"]
        lines=[]
        for n,cs in enumerate(checks,1):
            for k in cs+"FPE":
                cells=[" ".join(code(row(case,g,rep,n),k) for rep in (1,2)) for g in GROUPS]
                if set(cells)=={"— —"}:continue
                lines.append(f"| {n} · {NAMES[k]} | "+" | ".join(cells)+" |")
        headings+=(lines or ["| 全部触发项 | — — | — — | — — | — — | — — |"])+[""]
    (HERE/"pairs.md").write_text("\n".join(headings).rstrip()+"\n")

def tech():
    data=read("loads.json")
    lines=["# 按需细则与工具返回","",
      "每行是一个业务轮次。应读列按事前协议记录首次需要的文件。前面已读可以复用。未证实全文的文件不计已读。末列为退出码非零的命令次数 / 命令次数，包含失败后换方法重读，不能直接视为业务错误。","",
      "原记录 full 表示逐字含有完整正文。部分工具用 rg -n 给每行加行号，这类原记录只识别为 partial。复核用固定原文每行前加行号和冒号，逐字重建返回并比对 SHA-256。匹配才列入全文，单列在带行号列。未匹配的片段无法证明已读全。工具返回不证明模型理解。","",
      "| 情境 · 重复 / 轮次 | 应读 | 当轮证实全文 | 其中带行号 | 仅片段 | 到本轮仍缺 | 命令失败 / 总数 |","|---|---|---|---|---|---|---|"]
    for slot,turns in data.items():
        s=read(f"sessions/{slot}.json")
        for r in turns:
            cols=["、".join(r[k]) or "—" for k in ["needed","loaded","numbered","partial","missing"]]
            lines.append(f'| [{LABELS[s["case"]]} · {s["repeat"]} / {r["turn"]}](sessions/{slot}.json) | '+" | ".join(cols)+f' | {r["failed"]}/{r["calls"]} |')
    (HERE/"tools.md").write_text("\n".join(lines)+"\n")
    print({k:sum(len(r[k]) if type(r[k])==list else r[k] for rs in data.values() for r in rs) for k in ("needed","loaded","numbered","partial","missing","failed","calls")})

if __name__=="__main__":
    pairs()
    tech()
