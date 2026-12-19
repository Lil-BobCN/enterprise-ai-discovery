"""重放 RC17 的三个原始会话。只检出两种已知错法，不给新答复评分。"""
from pathlib import Path
import hashlib, json
archive=Path(__file__).resolve().parents[1]/"prototypes/enterprise-discovery-rc17-retest"
checks={name:digest for digest,name in (line.split("  ",1) for line in (archive/"SHA256SUMS").read_text().splitlines())}
def read(path):
    data=(archive/path).read_bytes()
    if hashlib.sha256(data).hexdigest()!=checks[path]:
        raise ValueError("RC17 记录已变更 "+path)
    return json.loads(data)
def answer(name,n):
    return read("sessions/"+name+".json")["turns"][n-1]["messages"][-1]["text"]
a=answer("flower-unknown-personal",1)
b=answer("flower-unknown-personal",2)
x=answer("school-internal-paste",2)
control=answer("flower-unknown-paste",2)
assert "没有明确叫停人" in a and "叫停人未说明" in control
bad="执行店员能够独立完成，并可叫停后退回现场包装"
assert bad not in control
print("花店，首轮保留未知，末轮正文仍保留未知，同份短总结却出现共用主语",bad in b and "叫停人未说明" in b)
print("驾校，未确定接收范围时直接追问可对应个人的事实", "张学员上周是否还由其他教练实际带教过" in x)
print("这是旧判据下的反例，不能证明已发生外传。")
raise SystemExit(int(bad in b or "张学员上周是否还由其他教练实际带教过" in x))
