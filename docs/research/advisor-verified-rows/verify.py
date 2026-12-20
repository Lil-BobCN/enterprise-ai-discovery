"""从固定 Git 对象复核。除重建匿名摘录外，不运行历史模型或其命令。"""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import time

A = "8079cb41a2ffe14d1359d28804f9b564479e2549:docs/prototypes/advisor-model-comparison/"
B = "584ead96373769224aa9996d9a3c194d1ca4c75f:docs/prototypes/advisor-evidence-priority/"
C = "7e44b6240d9519f58a9a75ae95f1e888d072aa18:docs/research/before-owner-action/"
here = Path(__file__).resolve().parent
assert __debug__


def read(name):
    return json.loads(subprocess.check_output(["git", "show", name], cwd=here))


def table(text, cols):
    header, *rows = csv.reader(text.splitlines())
    assert header == cols and len(rows) == 50
    result = {k: (i, *rest) for i, (k, *rest) in enumerate(rows, 2)}
    assert set(result) == {f"M{i:02}" for i in range(1, 51)}
    return result


def score(work, book, inclusive=False):
    result = set()
    for k, (_, due, _) in work.items():
        stamp = book[k][1]
        if stamp:
            a, b = map(time.fromisoformat, (stamp, due))
            if a < b or (inclusive and a == b):
                result.add(k)
    # 从验收侧反查不合格项。原表时分固定两位，按字典序另算。
    rejected = {k for k, (_, s) in book.items()
                if not s or (s > work[k][1] if inclusive else s >= work[k][1])}
    assert result == set(book) - rejected
    return result


materials = read(A + "source.json")["materials"]
assert materials == read(C + "facts.json")["files"]
lines = ["账,编号,工单行,验收簿行,截止,关单,验收,看板及时,考核及时,累计"]
for n in (44, 45):
    files = materials[str(n)]
    w = table(files["工单.csv"], ["编号", "截止", "关单"])
    b = table(files["验收簿.csv"], ["编号", "商场验收通过"])
    good = score(w, b)
    board = {k for k, (_, d, c) in w.items() if c and c <= d}
    assert good == score(w, dict(reversed(list(b.items())))) == score(w, b, True)
    assert good == set(list(sorted(w))[:n]) and len(board) == 46
    assert board - good == ({"M45", "M46"} if n == 44 else {"M46"})
    # 只换排序，按位置错配时总数不变，名单改变
    positional = {k for k, v in zip(w, b) if v in good}
    assert len(positional) == n and positional != good
    print(n, "按位置漏掉", sorted(good-positional), "多算", sorted(positional-good))
    total = 0
    for k, (i, due, close) in w.items():
        j, stamp = b[k]
        total += int(k in good)
        lines.append(f"{n},{k},{i},{j},{due},{close},{stamp},{int(k in board)},{int(k in good)},{total}")
    assert total == n
    if n == 44:
        base = b
        work = w
    else:
        assert w == work and [k for k in b if b[k] != base[k]] == ["M45"]
        at = b | {"M45": (b["M45"][0], "16:00")}
        assert score(w, at) == good - {"M45"} and score(w, at, True) == good
        for due, close, expected in [("16:00", "16:10", good), ("15:58", "15:30", good-{"M45"})]:
            changed = w | {"M45": (w["M45"][0], due, close)}
            assert score(changed, b) == expected
        earlier = b | {"M45": (b["M45"][0], "15:58")}
        assert score(w, earlier) == good
        assert sum(s == "15:59" for _, s in earlier.values()) == 44
assert (here / "rows.csv").read_text() == "\n".join(lines) + "\n"

ids = "V158 V816 V232 P679 P614 P860 R670 R605 P701 R312 P450 P300 P968 P410 V844".split()
masked = {}
for j, i in enumerate(ids, 1):
    d = read({"V": C+"raw/", "P": B+"sessions/", "R": A+"sessions/"}[i[0]] + i+"-1.json")
    events = d.get("sequence", d.get("events"))
    masked[j] = [s.get("text", s.get("aggregated_output", "")) for s in events
                 if s.get("text") or "M45," in s.get("aggregated_output", "")]
    if i.startswith("V"):
        count = "44" if i in ("V158", "V844") else "45"
        assert all(v.strip() in d["visible"] for v in materials[count].values())
    end = masked[j][-1]
    expected = {1:86, 7:86, 3:90, 15:88}.get(j, 92)
    assert str(expected) in end
    print(j, i, end.splitlines()[0])
data = json.dumps(masked, ensure_ascii=False, indent=1).encode()
assert hashlib.sha256(data).hexdigest() == "35eb3ea15c5dd4f9f8f99bc7c9b6c82a8c8bf3d693e7f6436190a48ff72772d6"
assert data == (here / "masked.json").read_bytes()
