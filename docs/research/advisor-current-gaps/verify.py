"""Offline cross-check of the review's source pointers. No model calls or grading."""
import json
from collections import Counter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
REVIEW = HERE.parents[1] / "advisor-review"
SESSIONS = REVIEW / "sessions"
PRODUCT = HERE.parents[2] / "skills/enterprise-discovery/SKILL.md"
NEW = "beb5c40138bf12c17cbf48ba21998034cbd947e803e0c5f7fb2843da7b51dc5b"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def inventory():
    """Count a resumed call history only once per session."""
    rows = {}
    texts = {}
    for path in sorted(SESSIONS.glob("*/*.json")):
        batch = path.parent.name
        key = f"{batch}/{path.stem}"
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        variant = data["variant"]
        if variant == "new":
            check(read(REVIEW / batch / "seal.json")["versions"][variant] == NEW, key)
        source = REVIEW / batch / "cases.json"
        if batch == "inquiry":
            inputs = data["inputs"]
        else:
            inputs = read(source)[data["case"]][1]
        check(len(inputs) == len(data["turns"]), key)
        prior = 0
        for i, (question, turn) in enumerate(zip(inputs, data["turns"]), 1):
            calls = len(turn["audit"]["calls"])
            check(calls >= prior, key)
            rows[key, i] = (data, question, turn, calls - prior)
            prior = calls
            for message in turn["messages"]:
                quoted = json.dumps(message["text"], ensure_ascii=False)
                check(raw.count(quoted) == 1, (key, i, "非唯一消息"))
                line = raw[:raw.index(quoted)].count("\n") + 1
                texts[key, i, line] = message["text"]
    return rows, texts


def verify():
    rows, texts = inventory()
    groups = Counter(key.split("/")[0] for key, _ in rows)
    check(groups == dict(access=16, prototype=48, comparison=48, inquiry=12,
                         handoff=24, sensitivity=24, files=6), groups)
    new = {k for k, row in rows.items() if row[0]["variant"] == "new"}
    check((len({k for k, _ in new}), len(new)) == (18, 30), new)
    controls = [rows[k][2]["prompt_sha256"] for k in new
                if k[1] == 1 and k[0].split("/")[0] in ("sensitivity", "inquiry")]
    check(len(controls) == 6 and len(set(controls)) == 1, controls)
    cards = read(REVIEW / "inquiry/cases.json")
    for condition in ("N", "RNT"):
        expected = "".join(cards[key] for key in condition)
        for variant in ("new", "old", "plain"):
            for repeat in (1, 2):
                key = f"sensitivity/{condition}-{variant}-{repeat}"
                check(rows[key, 2][1] == expected, (key, "实际固定补料不同"))
    for key, (data, question, _, _) in rows.items():
        if key[0].startswith("inquiry/") and key[1] == 2:
            issued = data["decisions"][0][0]
            check(question == "".join(cards[code] for code in issued), key)
    calls = Counter()
    for (key, _), (_, _, _, count) in rows.items():
        calls["文件" if key.startswith("files/") else "文字"] += count
    check(calls == {"文字": 19, "文件": 37}, calls)
    cited = set()
    n = 0
    for row in (HERE / "observations.md").read_text().splitlines():
        if not row.startswith("| ["):
            continue
        match = re.match(r"\| \[([^ ]+) · (\d+)\]\(\.\./\.\./advisor-review/sessions/"
                         r"([^#]+)\.json#L(\d+)\) \| `([^`]+)` \|", row)
        check(match, row)
        key, turn, dest, line, quote = match.groups()
        check(key == dest and quote in texts[key, int(turn), int(line)], row)
        cited.add((key, int(turn)))
        n += 1
    check(new <= cited, new - cited)
    # The matrix covers every substantive paragraph of the frozen product.
    paragraphs = {i for i, line in enumerate(PRODUCT.read_text().splitlines(), 1)
                  if line and not line.startswith(("#", "---", "name:"))}
    coverage = (HERE / "coverage.md").read_text()
    mapped = [int(i) for i in re.findall(r"SKILL\.md#L(\d+)\)", coverage)]
    check(Counter(mapped) == Counter(paragraphs), (paragraphs, mapped))
    for doc in [*HERE.glob("*.md"), HERE.with_suffix(".md")]:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
            if link.startswith("https://"):
                continue
            file, _, line = link.partition("#")
            path = (doc.parent / file).resolve()
            check(path.exists(), (doc, link))
            if line.startswith("L"):
                nums = [int(x) for x in re.findall(r"\d+", line)]
                check(1 <= min(nums) <= max(nums) <= len(path.read_text().splitlines()), link)
    print(f"七批 {len(rows)} 轮，整包 18 份 30 轮均有逐字短引。共核对 {n} 条短引。")
    print(f"正文 {len(mapped)} 段。六次候选保养奖首轮输入一致。工具事件 {dict(calls)}。")
    if len(sys.argv) > 1:
        needle = sys.argv[1]
        matches = [(k, entry) for k, entry in rows.items() if needle in k[0]]
        check(matches, "未找到该会话")
        for (key, i), (data, question, turn, calls) in matches:
            print(f"\n{key}.json  第 {i} 轮  版本 {data['variant']}  新增工具事件 {calls}")
            print("业务输入", question)
            for message in turn["messages"]:
                print(message["phase"], message["text"])
            for command in data.get("commands", []):
                print(command["exit_code"], command["command"], command["aggregated_output"])


if __name__ == "__main__":
    verify()
