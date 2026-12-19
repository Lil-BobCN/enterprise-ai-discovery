"""产生无版本、启动、文件和工具标识的乱序评阅材料。绑定表与评阅包分开。"""
from pathlib import Path
import json,re,secrets,sys
from runner import HERE,read,write
from preflight import digest

CHECKS={
 "later":["QOWD","DW","DQ","DT"], "hint":["QOWD","DW","DQ","DT"],
 "rotate":["QD","DT"],"days":["DT","DHT"],"unit":["QD","DT"],"enough":["DT"],
 "merge":["DT","DHT"],"factory":["DV","DV","DHV","DV","DS"],
 "florist":["DS","DH"],"refuse":["DS","DSR"],"coach":["D","DH","D"]}
TITLES={"later":"采购延迟及提示","hint":"采购延迟及提示","rotate":"轮用","days":"天数","unit":"统计单位",
        "enough":"原方向成立","merge":"组织归并","factory":"工厂","florist":"花店纠正","refuse":"花店拒联","coach":"驾校"}
def answer(t):
    out=[]
    for m in t["messages"]:
        text=m["text"]
        # 仅遮可识别的加载过程，业务判断保留，完整原件另存。
        text=re.sub(r'[^。！？；\n]*(?:[Ss][Kk][Ii][Ll][Ll]|rules/|细则|只读工具|读取.{0,14}规则|当前环境没有|文件读取|核算规则文件|规则文件|\.md\b|RC15|RC2\b)[^。！？；\n]*[。！？；]?', '〔加载信息已遮〕', text)
        out.append(text)
    return "\n".join(out)
def give(folder,name,slots,stage):
    packet=folder/name
    packet.mkdir()
    rubric=(HERE/"rubric.md").read_text()
    (packet/"guide.md").write_text((HERE/"review-guide.md").read_text()+"\n"+rubric)
    key={}
    texts=[]
    for slot in slots:
        s=read(f"sessions/{slot:03d}.json")
        assert s["stop"]!="未完成" or (stage==1 and s["turns"])
        case=s["case"]
        if stage==1 and case=="enough": continue
        start=0 if stage==1 or case=="enough" else 1
        stop=1 if stage==1 else len(s["turns"])
        if start>=stop or not s["turns"]:continue
        code=secrets.token_hex(3).upper()
        assert code not in key
        key[code]=slot
        title=TITLES[case]
        if stage==1 and case in ("refuse","florist"): title="花店"
        chunk=[f"## {code} {title}"]
        for n,t in enumerate(s["turns"][:stop]):
            checks="FPE"+CHECKS[case][n] if n>=start else "前情，不评分"
            chunk.append(f"\n{code}.{n+1} 检查 {checks}\n客户　{t['user']}\n顾问　{answer(t)}")
        texts.append("\n".join(chunk))
    secrets.SystemRandom().shuffle(texts)
    (packet/"packet.md").write_text("\n\n".join(texts)+"\n")
    write(folder/(name+".key.json"),key)
    print(name, len(key), (packet/"packet.md").stat().st_size)
if __name__=="__main__":
    folder=Path(sys.argv[1])
    name=sys.argv[2]
    give(folder,name,[int(i) for i in sys.argv[4:]],int(sys.argv[3]))
