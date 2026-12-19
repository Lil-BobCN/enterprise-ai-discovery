"""校验每个盲码的逐轮记录。分两轮封存，完成后解码。"""
import sys,json,re
from pathlib import Path
from preflight import digest,utc
from runner import write, HERE,read
from blind import CHECKS
def rows(d):
    packet=(d/"packet.md").read_text()
    keys=dict(re.findall(r"^([A-F0-9]{6}\.\d) 检查 ([A-Z]+)$",packet,re.M))
    seen=set()
    data={}
    for line in (d/"scores.txt").read_text().splitlines():
        if not line.strip():continue
        k,g,c,err,nt,cross,note=[f.strip() for f in line.split("|")]
        assert k in keys and k not in seen, (k,"重复或未知")
        assert g in ("直","旧","原","前","分","未知") and c in ("高","中","低")
        assert cross in ("无","必要","多余")
        assert len(note)>3
        e,n=[v.replace("-","") for v in (err,nt)]
        assert set(e+n)<=set(keys[k]) and len(set(e+n))==len(e+n),(k,e,n,keys[k])
        assert (cross!="多余" or "E" in e),(k,cross,e)
        seen.add(k)
        data[k]=dict(guess=g,confidence=c,errors=e,untriggered=n,cross=cross,reason=note,checks=keys[k])
    assert seen==set(keys),("缺少记录",set(keys)-seen)
    return data

def lock(folder,names,stage):
    target=HERE/"review"/stage
    assert not target.exists()
    groups={n:rows(folder/n) for n in names}
    target.mkdir(parents=True)
    for n in names:
        write(target/(n+".json"),groups[n])
        assert (folder/n/"guide.md").read_text()==(HERE/"review-guide.md").read_text()+"\n"+(HERE/"rubric.md").read_text()
        (target/(n+".md")).write_bytes((folder/n/"packet.md").read_bytes())
    write(target/"lock.json",dict(utc=utc(), rows=sum(map(len,groups.values())),
          files={p.name:digest(p.read_bytes()) for p in sorted(target.iterdir())}))
    print(stage, sum(map(len,groups.values())))
if __name__=="__main__":
    lock(Path(sys.argv[1]),sys.argv[3:],sys.argv[2])
