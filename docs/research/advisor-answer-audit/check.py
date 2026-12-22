"""离线核对关键旧答的输入、配置和底账。只读 Git 对象，不运行旧脚本或模型。"""
import ast
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import Counter

MAIN = "462cdd2a9dae64327b6f44ae654012fdff69a410:"
PRESS = "0719f24e4435da36f4df9acff2257c5de7787e4d:docs/prototypes/owner-consultation/"
COUPON = "4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6:docs/prototypes/rc16-fresh/"
LEDGER = "8079cb41a2ffe14d1359d28804f9b564479e2549:docs/prototypes/advisor-model-comparison/"
DAILY = "fdddf382be00b5bd13df63da280f33ffaf4f04b7:docs/prototypes/advisor-feasible-choice/"
STAFF = "e7f402e4c7fc6a35d2a0888cfb99ae7015ffeba4:docs/prototypes/solution-transition-recheck/comparison/"
DIRECT = "e40e3242611ddf62bdd9992b72348beb26d384be:docs/research/advisor-owner-value/"
FLASH = "ccs-deepseek/deepseek-flash"


def read(path):
    return subprocess.check_output(["git", "show", path]).decode()


def data(path):
    return json.loads(read(path))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def excerpt(text):
    return " ".join(text.split())[:48]


def check_turn(turn, model, prompts):
    audit = turn["audit"]
    assert audit["model"] == [model] and audit["effort"] == ["max"]
    assert audit["cli_version"] == "0.179.0" and audit["inputs_match"]
    assert audit["logged_prompt_hashes"] == list(map(digest, prompts))
    assert turn["prompt_sha256"] == digest(prompts[-1])
    assert turn["messages"][-1]["phase"] == "final_answer" and turn["exit"] == 0


def coupons():
    seal, cases = data(COUPON + "seal.json"), data(COUPON + "inputs.json")
    assert cases["A主动"][0] == cases["A提示"][0] and cases["A主动"][1] != cases["A提示"][1]
    path = "skills/enterprise-discovery/SKILL.md"
    rc = read(seal["candidate_commit"] + ":" + path)
    assert digest(rc) == seal["candidate_hashes"][path]
    threads, groups, attempted = set(), Counter(), []
    for job in data(COUPON + "order.json"):
        if job["case"] not in ("A主动", "A提示"):
            continue
        record = data(COUPON + f"sessions/{job['slot']:02}.json")
        assert all(record[k] == v for k, v in job.items())
        first = record["turns"][0]
        prefix = "" if job["group"] == "direct" else rc + "\n" + seal["entry"]["starter"]
        assert first["user"] == cases[job["case"]][0]
        check_turn(first, FLASH, [prefix + first["user"]])
        threads.add(first["thread_hash"])
        groups[job["case"], job["group"]] += 1
        if first["audit"]["calls"]:
            attempted.append(job["group"])
        print("发券首答", job["slot"], job["group"], "工具事件", len(first["audit"]["calls"]),
              "已收轮数", len(record["turns"]), excerpt(first["messages"][-1]["text"]))
    assert groups == {(case, arm): 2 for case in ("A主动", "A提示") for arm in ("direct", "rc16")}
    assert attempted == ["direct"] * 3
    assert len(threads) == 8


def press(base, prefix):
    seal = data(PRESS + "seal.json")
    versions = {"current": base, "plain": "", "short": read(PRESS + "short.md")}
    assert all(digest(body) == seal["versions"][v] for v, body in versions.items())
    # 只读题本开头的五个字符串常量。
    fields = {n.targets[0].id: ast.literal_eval(n.value)
              for n in ast.parse(read(PRESS + "cases.py")).body[1:6]}
    inputs = [fields[k] for k in ("intro", "facts", "own", "change", "again")]
    sessions = set()
    for name, (case, version, repeat) in data(PRESS + "key.json").items():
        if case != "press":
            continue
        sessions.add((version, repeat))
        steps = data(PRESS + f"raw/{name}.json")["steps"]
        prompts = inputs.copy()
        if versions[version]:
            prompts[0] = versions[version] + "\n" + prefix + prompts[0]
        for i, step in enumerate(steps):
            check_turn(step["turn"], FLASH, prompts[:i + 1])
            assert step["ok"] == (name != "R32")
            assert bool(step["turn"]["audit"]["calls"]) == (name == "R32")
        assert len(steps) == (1 if name == "R32" else 5)
        assert len({s["turn"]["thread_hash"] for s in steps}) == 1
        print("印厂", name, version, repeat, "有效轮数", sum(s["ok"] for s in steps),
              "工具事件", steps[0]["turn"]["audit"]["calls"])
    assert sessions == {(arm, repeat) for arm in versions for repeat in (1, 2)}


def received_files(record, files):
    # 同旧档 audit.py，分别检查命令输出和真正返回给会话的文本。
    def matched(chunks):
        cleaned = [re.sub(r"(?m)^(?:(?:工单\.csv|验收簿\.csv|说明\.txt):)?\d+:", "", s)
                   for s in chunks]
        return {k for k, body in files.items() if any(body.rstrip("\n") in s for s in cleaned)}

    results = []
    for event in record["tool_stream"]:
        if event["type"] == "function_call_output":
            results.append(event["output"])
        if event["type"] == "custom_tool_call_output":
            results.extend(part["text"] for part in ast.literal_eval(event["output"]))
    seen = matched(results)
    assert seen == matched(c["aggregated_output"] for c in record["commands"] if c["exit_code"] == "0")
    return len(seen)


def ledger(base, prefix):
    seal, cases = data(LEDGER + "seal.json"), data(LEDGER + "source.json")
    assert read(LEDGER + "skill.md") == base
    assert cases["inputs"]["file44"] == cases["inputs"]["file45"]
    results = Counter()
    for name, (case, model, version, _) in seal["order"].items():
        if case not in ("file44", "file45"):
            continue
        record = data(LEDGER + f"sessions/{name}-1.json")
        prompt = ("" if version == "plain" else base + "\n" + prefix) + cases["inputs"][case]
        check_turn(record["turn"], seal["models"][model], [prompt])
        files = cases["materials"][case[-2:]]
        due, accepted = (list(csv.reader(io.StringIO(files[f])))[1:]
                         for f in ("工单.csv", "验收簿.csv"))
        times = dict(accepted)
        assert len(due) == len(accepted) == len(times) == 50
        assert {key for key, *_ in due} == times.keys()
        count = sum(bool(times[key]) and times[key] < deadline for key, deadline, _ in due)
        assert count == int(case[-2:])
        received = received_files(record, files)
        results[version, received] += 1
        print("商场", name, model, version, "取回文件", received, "按时", count,
              "应填", f"{2 * count}%", excerpt(record["turn"]["messages"][-1]["text"]))
    assert results == {("plain", 3): 8, ("skill", 0): 5, ("skill", 3): 3}


def reports(base, prefix):
    old, new = data(DAILY + "change.json")
    start = read(DAILY + "start.txt")
    jobs = [(f"daily/{i:02}", arm, start) for i, (condition, arm)
            in enumerate(data(DAILY + "freeze.json")["jobs"]) if condition in ("禁", "允", "拒")]
    jobs += [(f"cue/{i}", arm, start + "我手头说不清，你能先自己查查吗？")
             for i, arm in enumerate([1, 0, 0, 1, 1, 0])]
    assert len(jobs) == 18
    for path, arm, opening in jobs:
        row = data(DAILY + path + ".json")
        assert row["inputs"][0] == opening
        first = row["turns"][0]
        body = base.replace(old, new) if arm else base
        check_turn(first, "gpt-5.6-sol", [body + "\n" + prefix + opening])
        reads = first["reads"]
        receipts = [out for kind, req, out in reads if kind == "read" and req["id"] == "A6"]
        if path.startswith("daily"):
            assert not reads
        else:
            assert len(receipts) == 1
        print("日报", path, "试稿" if arm else "原稿", "首轮请求", len(reads),
              receipts[0][-30:] if receipts else "")


def astra():
    key = data(STAFF + "key.json")
    for name in ("M024", "M452", "M303", "M076", "M042", "M281", "M523"):
        item = data(STAFF + f"raw/{name}-1.json")
        model, case, version, repeat = key[name]
        audit = item["turn"]["audit"]
        assert item["ok"] and model == "gpt-6.3-astra" and audit["model"] == [model]
        assert audit["cli_version"] == "0.179.0"
        assert audit["effort"] == ["max"] and audit["inputs_match"]
        assert any(r["model"] == model and r["status_code"] == 200 for r in item["routes"])
        print("续谈", name, case, version, repeat, excerpt(item["turn"]["messages"][0]["text"]))
    runs = data(DIRECT + "direct/runs.json")
    assert runs["cli"] == "codex-cli 0.179.0"
    assert runs["command"][runs["command"].index("--model") + 1] == "gpt-6.3-astra"
    assert not any("reasoning_effort" in arg for arg in runs["command"])
    assert [row["sample"] for row in runs["runs"]] == list("abcdef")
    threads = set()
    for row in runs["runs"]:
        name = row["sample"]
        assert digest(read(DIRECT + f"inputs/{name}.txt")) == row["input_sha256"]
        events = read(DIRECT + f"direct/{name}.jsonl")
        assert digest(events) == row["events_sha256"] and row["exit"] == 0
        items = [json.loads(line) for line in events.splitlines()]
        assert [e["type"] for e in items] == [
            "thread.started", "turn.started", "item.completed", "turn.completed"
        ]
        assert items[2]["item"]["type"] == "agent_message"
        threads.add(items[0]["thread_id"])
        print("单轮直聊", name, excerpt(items[2]["item"]["text"]))
    assert len(threads) == 6


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请使用 python3，不加 -O。")
    main = read(MAIN + "skills/enterprise-discovery/SKILL.md")
    starter = data(PRESS + "seal.json")["prefix"]
    coupons()
    press(main, starter)
    ledger(main, starter)
    reports(main, starter)
    astra()
