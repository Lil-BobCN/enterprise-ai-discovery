"""离线复算材料，不调用模型。"""
import csv
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
groups = sys.argv[1:] or ["bag", "hotel", "mall", "reports"]
for group in groups:
    d = root / group
    assert d.is_dir() and group in ("bag", "hotel", "mall", "reports")
    for p in d.rglob("*.json"):
        json.loads(p.read_text())
    if group == "bag":
        lines = (d/"replay.md").read_text().splitlines()
        for i in range(6):
            assert (d/"steps"/str(i)).read_text().strip() == next(s for s in lines if s.startswith(f"{i}."))
        assert (d/"steps/6").read_text().splitlines() == lines[-3:]
        cards = json.loads((d/"cards.json").read_text())
        assert cards["bill1"] + cards["price"] == json.loads((d/"history.json").read_text())[1]["input"]
    if group == "hotel":
        x = json.loads((d/"history.json").read_text())
        assert len(x) == 3 and "包干是洗涤费" in x[2]["input"]
        assert (d/"controls/quote.txt").read_text().replace("还只是报价，我没签也没付","已经付了，退不了，用不用都没有别的开销") == (d/"controls/paid.txt").read_text()
    if group == "mall":
        def rows(p):
            with p.open() as f:
                return list(csv.reader(f))[1:]
        def count(work, ledger, inclusive=False):
            times = dict(ledger)
            assert len(work) == len(ledger) == len(times) == 50
            assert {r[0] for r in work} == set(times)
            return sum(bool(times[k]) and (times[k] < end or inclusive and times[k] == end) for k,end,_ in work)
        a,b = [rows(d/n/"验收簿.csv") for n in ("44","45")]
        w = rows(d/"44/工单.csv")
        assert w == rows(d/"45/工单.csv")
        assert [x[0] for x,y in zip(a,b) if x != y] == ["M45"]
        reference = rows(d/"rows.csv")
        assert len(reference) == 100
        for version, k, i, j, end, closed, accepted, *_ in reference:
            assert version in ("44", "45")
            assert w[int(i)-2] == [k, end, closed]
            assert (a if version == "44" else b)[int(j)-2] == [k, accepted]
        edge = rows(d/"edge.csv")
        late = [[k,"15:59" if k=="M47" else v] for k,v in a]
        assert [count(w,x) for x in (a,b,edge,late)] == [44,45,44,45]
        assert count(w,edge,True) == 45
        for tag,rate in (("P868","88%"),("V158","86%")):
            base = d/"screens"/tag
            events = json.loads((base/"both/run.json").read_text())["events"]
            e = {x["event"]:x for x in events}
            assert "92%" in e["copied"]["text"] and e["copied"]["ms"] < e["final_answer.release"]["ms"]
            assert "92%" in (base/"both/first-delta.json").read_text()
            only = (base/"only-final/complete.json").read_text()
            assert rate in only and "92%" not in only
    if group == "reports":
        sys.path.insert(0,str(d))
        import library
        db = json.loads((d/"library.json").read_text())
        for case,word in (("B+","允许。"),("B-","禁止。"),("B?","无权查阅")):
            assert word in library.answer("read",{"id":"A6"},db,case)
        assert not json.loads((d/"T265.json").read_text())["reads"]
        assert "禁止。" in str(json.loads((d/"T358.json").read_text())["sequence"])
    print(group, "OK")
