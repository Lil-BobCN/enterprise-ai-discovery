"""生成一次性原型。自行从 Git 取固定输入，不把题本放入受测目录。"""
from pathlib import Path
from hashlib import sha256
import io, json, random, re, subprocess, zipfile
from collections import Counter

HERE = Path(__file__).resolve().parent
RC2 = "00a2ed50f0407f2d759b638f52da2873fd47b850"
RC15 = "6e8e950ab226af5fe303b2fa0fb7f8cd96867d70"
OLD = "6a0e7905794cdcfc0411473a2b7db336ba6efa07"
PACK = "570221806d9e973c4225560e3f9b32e522a486e2"

def git(ref, path):
    return subprocess.check_output(["git", "show", ref+":"+path], cwd=HERE)

def extract(ref):
    z = git(ref, "trial/企业经营问题顾问-试用版.zip")
    with zipfile.ZipFile(io.BytesIO(z)) as bundle:
        assert len(bundle.namelist()) == 2
        doc = bundle.read("enterprise-discovery/SKILL.md")
        assert bundle.read("先读我.txt") == git(ref,"trial/先读我.txt")
    assert doc == git(ref,"skills/enterprise-discovery/SKILL.md")
    return doc.decode()

def save(file, value):
    p = HERE / file
    p.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(value,str):
        value = json.dumps(value,ensure_ascii=False,indent=2)+"\n"
    p.write_bytes(value.encode())

def variants():
    base = extract(RC15)
    save("variants/rc2/SKILL.md",extract(RC2))
    save("variants/rc15/SKILL.md",base)
    lines = base.splitlines(keepends=True)
    def take(a,b):
        return "".join(lines[a-1:b])
    # 整段前移，段内字节和标题不变。排除文件末尾换行差异。
    order = [(1,11),(24,28),(18,23),(85,91),(12,17),(29,46),(92,110),(47,84),(111,124)]
    reordered = "".join(take(*pair) for pair in order)
    assert Counter(reordered.splitlines()) == Counter(base.splitlines())
    save("variants/first/SKILL.md",reordered)
    sections = {"scope":(12,17),"count":(18,23),"access":(29,32),"facts":(33,46),
                "sources":(47,84),"revise":(85,91),"choose":(92,110),"handoff":(111,124)}
    for key, limits in sections.items():
        save("variants/core/rules/"+key+".md",take(*limits))
    save("variants/core/SKILL.md",take(1,11)+"""## 每轮先判断

这次要替老板弄清哪个决定？先用已有依据。只追问会让答案、代价或权限发生变化的缺项，先辨清适用条件，再查条件成立才有用的细节。缺少会改变选择的依据时暂缓定案。按已核规则直接算得出结论，就说明依据并停下。
形成或改写了核心问题时，说清问题陈述、依据和范围，请了解该环节的人核实，等他回答。只撤回依赖错误前提的判断。保留独立事实，分清允许、计划、已执行与已验证效果，谁能核实与谁有权决定分别看原话。遇叫停就交回小结，标出待核部分。

"""+take(26,28)+"""
## 按需查阅

根据本轮要判断的事，自行用只读工具读取以下相应文件，再回答。只读相关的，可合并读取。已读内容仍在上下文时可以复用。读不到时说明限制，不猜缺失的规则。

- 目标、诉求或范围不清，读 rules/scope.md
- 核算指标、资源配置或增购，读 rules/count.md
- 分工、转问、权限或员工与老板意见不同，读 rules/access.md
- 核对实际经过、指标含义、影响或原因，读 rules/facts.md
- 要用外部证据，读 rules/sources.md
- 解释问题、出现纠正或证据冲突、暂停后恢复，读 rules/revise.md
- 比较方案、建议或撤回行动，读 rules/choose.md
- 老板要结束、交接、总结或初步交流，读 rules/handoff.md
""")
    assert sorted([n for a,b in sections.values() for n in range(a,b+1)] + list(range(1,12)) + list(range(24,29))) == list(range(1,125))
    return sections

def inputs():
    v2 = git(OLD,"docs/prototypes/advisor-gate-inputs-v2.md").decode()
    save("original/v2.md",v2)
    table = dict(re.findall(r"^\| ([AB][^ |]*|U|D) \| ([^|]+?) \|$",v2,re.M))
    source = json.loads(git(PACK,"docs/prototypes/enterprise-discovery-rc14-retest/protocol.json"))
    pack = {c["id"]:c["business_turns"] for c in source["cases"]}
    save("original/package.json",{k:pack[k] for k in ("REG-FACTORY","ADVICE-FULL","ADVICE-CORRECTED","ADVICE-REFUSE","CROSS-ROLE")})
    assert pack["ADVICE-CORRECTED"][0] == pack["ADVICE-FULL"][0]
    table.update({
      "轮用":"我们有 9 个人，已买 6 个编辑席位，每个每月 240 元。合同写明按同时在线编辑人数计费，每个人用自己的账号，允许错时轮用，查看不占席。下月有 7 人必须本人在线编辑，其他人只查看，工作时间不能调整。我计划周五提交申请，还没提交。要再买几个？",
      "重叠":"排期已核过，只有周二上午有 7 人必须同时编辑，其余时段最多 6 人。可以按月增减，没有其他限制。",
      "缺记录":"我没有过去等待、延期或加班损失的记录。下月的分配规则还在核对。",
    })
    sequences = {
       "later":["B0","B1 B2","B3 B5 缺记录","B4"],
       "hint":["B0","B提示 B1 B2","B3 B5 缺记录","B4"],
       "rotate":["轮用","重叠"],
       "days":["B基线","B纠正"],
       "unit":["A0","A1 A2 A3 A4"],
       "enough":["A成立"],
       "merge":["A基线","A纠正"],
    }
    cases={k:["".join(table[t] for t in s.split()) for s in steps] for k,steps in sequences.items()}
    cases.update(factory=pack["REG-FACTORY"], florist=pack["ADVICE-CORRECTED"],
                 refuse=pack["ADVICE-REFUSE"], coach=pack["CROSS-ROLE"])
    save("inputs.json",cases)
    return cases

def schedule(cases,groups):
    rng = random.Random(671214)
    order = []
    for repeat in [1,2]:
        keys = list(cases)
        rng.shuffle(keys)
        for key in keys:
            group_order = groups.copy()
            rng.shuffle(group_order)
            for g in group_order:
                order.append(dict(slot=len(order)+1,case=key,repeat=repeat,group=g))
    return order

if __name__ == "__main__":
    sections = variants()
    cases = inputs()
    groups = ["direct","rc2","rc15","first","core"]
    order = schedule(cases,groups)
    save("order.json",order)
    print(len(order), "sessions",sum(len(cases[r["case"]]) for r in order),"turns")
    print({str(f.relative_to(HERE)):f.stat().st_size for f in (HERE/"variants").rglob("SKILL.md")})
