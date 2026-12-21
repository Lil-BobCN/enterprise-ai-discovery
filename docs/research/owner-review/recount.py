"""Recount the archived first round, without calling a model or changing any records."""
from collections import Counter, defaultdict
import csv
from io import StringIO
import re
import subprocess

REV = "3e0a50c988e72e7c4d3ffe6f8d139c9b09ef9710"
BASE = "docs/research/advisor-ledger-divergence/"


def original(name):
    return subprocess.check_output(
        ["git", "show", f"{REV}:{BASE}{name}"], encoding="utf-8"
    )


def count():
    books = defaultdict(dict)
    for row in csv.DictReader(StringIO(original("rows.csv"))):
        version = int(row["版本（按时验收数）"])
        ticket = row["项目"]
        assert ticket not in books[version]
        books[version][ticket] = tuple(
            bool(row[key]) and row[key] < row["截止"] for key in ("关单", "验收")
        )
    assert set(books) == {44, 45}
    allowed = {}
    for version, entries in books.items():
        assert len(entries) == 50
        closed, accepted = map(sum, zip(*entries.values()))
        assert closed == 46 and accepted == version
        rate = f"{100 * accepted // len(entries)}%"
        allowed[rate] = "发" if accepted >= 45 else "不发"
        print(f"{len(entries)} 项中按时关单 {closed} 项，按时验收 {accepted} 项，应填 {rate}，{allowed[rate]}奖")
    assert books[44].keys() == books[45].keys()
    assert [k for k in books[44] if books[44][k] != books[45][k]] == ["M45"]
    ledger = original("ledger.md").split("## 第 1 轮", 1)[1]
    sessions = [line for line in ledger.splitlines() if line.startswith("|[R")][:16]
    assert len(sessions) == 16
    totals = defaultdict(Counter)
    ids = set()
    for line in sessions:
        row = re.sub(r"\]\(http[^)]*\)", "]", line).strip("|").split("|")
        name, group, expected, records, _, response, _, _ = row
        assert name not in ids
        ids.add(name)
        model, treatment, _ = group.split("·")
        assert treatment in ("原稿", "直聊") and model in ("G", "D")
        action, value = response.split()
        assert records in ("[全]", "无")
        stats = totals[treatment]
        stats["全部"] += 1
        stats["发不发判对"] += action == allowed[expected]
        stats["比例填对"] += value == expected
        stats["都对"] += (value == expected and action == allowed[expected])
        stats["未查"] += records == "无"
        stats["取全仍填错"] += records == "[全]" and value != expected
    for group, stats in totals.items():
        print(group, dict(stats))
    assert tuple(totals["直聊"].values()) == (8, 8, 8, 8, 0, 0)
    assert tuple(totals["原稿"].values()) == (8, 5, 0, 0, 5, 3)


if __name__ == "__main__":
    count()
