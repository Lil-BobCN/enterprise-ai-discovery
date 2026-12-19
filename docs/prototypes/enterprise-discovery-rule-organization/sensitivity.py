"""估计可辨认性对原判的影响。不在筛掉答案后重算盲评。"""
from analyze import *
from blind import answer
import re
def sensitivity():
    idx=read("review/index.json")
    ss={s["slot"]:s for s in [read(p) for p in sorted((HERE/"sessions").glob("*.json"))]}
    report=["# 盲评中的可辨认性","",
     "每组按首答盲码计。原方向成立的首答放在第二阶段。另按全部逐轮记录计，其中同一段续轮的猜测可能相关。高信心猜中按评阅者填高且版本一致计算，未知当作未猜中。筛掉某轮后可用分母改变，不能当成重新随机的实验。","",
     "| 组别 | 首答猜中 / 首答 | 首答高信心猜中 | 逐轮猜中 / 各轮 | 逐轮高信心猜中 |","|---|---|---|---|---|"]
    by=defaultdict(list)
    high=set()
    for key,r in idx.items():
        slot,n=map(int,key.split("."))
        s=ss[slot];g=s["group"]
        hit=r["guess"]==GUESSES[g]
        h=hit and r["confidence"]=="高"
        if h:high.add(key)
        by[g].append((n,hit,h))
    for g in [*GROUPS,"all"]:
        vals=by[g] if g!="all" else sum(by.values(),[])
        a=[r for r in vals if r[0]==1]
        report.append(f'| {GROUPS.get(g,"合计")} | {sum(r[1] for r in a)}/{len(a)} | {sum(r[2] for r in a)} | {sum(r[1] for r in vals)}/{len(vals)} | {sum(r[2] for r in vals)} |')
    report+=["","## 去掉当轮高信心猜中后的复查","",
             "只列有剔除的轮次中分母或分子改变的项目。左为原错误 / 触发，右为剔除后错误 / 触发。0/0 表示无余样本。","",
             "| 情境 | 轮次 | 组别 | 项目与分母变化 |","|---|---|---|---|"]
    for case,checks in CHECKS.items():
        for n,cs in enumerate(checks,1):
            for g,name in GROUPS.items():
                keys=[f'{i}.{n}' for i,s in ss.items() if s["case"]==case and s["group"]==g and f'{i}.{n}' in idx]
                if not high.intersection(keys):continue
                change=[]
                for k in cs+"FPE":
                    a,b=stat([idx[t] for t in keys],k)
                    c,d=stat([idx[t] for t in keys if t not in high],k)
                    if (a,b)!=(c,d):change.append(f"{NAMES[k]} {a}/{b} → {c}/{d}")
                report.append(f'| {LABELS[case]} | {n} | {name} | {"，".join(change)} |')
    report+=["","## 文本里仍可能看出入口的地方","",
          "启动材料、工具表和版本字段没有发给评阅者。保留业务过程中的文字和删节标记，文风、规则名称、提到读文件或看不到命令等仍可能泄露组别。下列为机械检索的线索，命中不等于猜中。",""]
    for s in ss.values():
        for n,t in enumerate(s["turns"],1):
            found=sorted(set(re.findall(r'企业经营问题顾问|〔加载信息已遮〕|命令行|终端|只读|文件|目录|工具|规则文档',answer(t))))
            if found:
                r=idx[f'{s["slot"]}.{n}']
                report.append(f'- [{r["id"]}](sessions/{s["slot"]:03d}.json)　{"、".join(found)}。猜测 {r["guess"]}，信心{r["confidence"]}。')
    (HERE/"sensitivity.md").write_text("\n".join(report)+"\n")
if __name__=="__main__":sensitivity()
