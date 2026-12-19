"""离线复核封存件、输入、启动路径与逐轮证据。业务判断见同名报告。"""
import hashlib
import io
import json
import re
import subprocess
import zipfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAL = "19cc09492e1e37b0169b4a1d2f5fdd0013aa7df7"
BASE = "docs/prototypes/enterprise-discovery-rc17-retest/"
OLD = "54625a681cdd8e1d2cb378624cfbd7e492c63c39"
ORIGINAL = "docs/prototypes/enterprise-discovery-rc16-retest/"


def digest(data):
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def blob(spec):
    return subprocess.check_output(["git", "show", spec], cwd=HERE)


def read(name):
    return json.loads((HERE / name).read_bytes())


def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def verify_inputs(plan):
    for name in ("protocol.json", "protocol.md", "sources.md"):
        assert blob(f"{SEAL}:{BASE}{name}") == (HERE / name).read_bytes(), name
    assets = {}
    for name, expected in plan["sha256"].items():
        assets[name] = blob(plan["candidate_commit"] + ":" + name)
        assert digest(assets[name]) == expected
    with zipfile.ZipFile(io.BytesIO(assets["trial/企业经营问题顾问-试用版.zip"])) as z:
        assert z.namelist() == ["先读我.txt", "enterprise-discovery/SKILL.md"]
        assert z.read("先读我.txt") == assets["trial/先读我.txt"]
        skill = z.read("enterprise-discovery/SKILL.md")
        assert skill == assets["skills/enterprise-discovery/SKILL.md"]
    old = json.loads(blob(f"{OLD}:{ORIGINAL}package.json"))
    inputs = {c["id"]: [t["input"] for t in c["turns"]] for c in old["cases"]}
    examples = plan["inputs"]
    for new, key in [("school-internal", "CROSS-ROLE"), ("flower-unknown", "ADVICE-REFUSE"),
                     ("flower-named", "ADVICE-FULL"), ("store", "REG-STORE")]:
        assert examples[new] == inputs[key]
    assert examples["school-consent"][:2] == examples["school-internal"][:2]
    assert examples["school-consent"][2].startswith(examples["school-internal"][2])
    original = blob(plan["seat_protocol"])
    assert digest(original) == plan["seat_protocol_sha256"]
    for key, reply in plan["reply_bank"].items():
        assert f"| {key} | {reply} |" in original.decode().splitlines()
    return skill.decode()


def verify_session(plan, skill, case, mode, session):
    assert session["case"] == case and session["mode"] == mode
    assert session["protocol_sha256"] == digest((HERE / "protocol.json").read_bytes())
    turns, audit, routes = session["turns"], session["audit"], session["routes"]
    assert session["files_unchanged"] and turns and session["stop"] != "运行中"
    assert stamp(plan["sealed_utc"]) < stamp(session["start"]) <= stamp(session["end"])
    assert (stamp(session["end"]) - stamp(session["start"])).total_seconds() <= plan["seconds_per_session"]
    meta = plan["entry"]
    assert audit["turn_count"] == len(turns) and audit["inputs_match"] and audit["same_workdir"]
    assert "codex-cli " + audit["cli_version"] == meta["cli"] and audit["provider"] == "custom"
    assert audit["model"] == [meta["model"]] and audit["effort"] == [meta["effort"]]
    assert audit["subagents"] == ["disabled"] and not audit["extra_markers"] and not audit["compactions"]
    assert all((r["provider_id"], r["request_model"], r["model"], r["status_code"]) ==
               (meta["provider_id"], meta["model"], meta["upstream_id"], 200) for r in routes)
    thread = turns[0]["thread_hash"]
    assert re.fullmatch("[0-9a-f]{64}", thread)
    if case.startswith("seat-"):
        assert len(turns) <= plan["seat_max_turns"] and turns[0]["input"] == plan["inputs"][case][0]
        if case == "seat-gap":
            assert turns[1]["codes"][0] == "B提示"
        for turn in turns:
            assert turn["trigger"] and turn["input"] == "".join(plan["reply_bank"][k] for k in turn["codes"])
    else:
        assert [t["input"] for t in turns] == plan["inputs"][case]
        assert session["stop"] == "预定轮次结束"
    cursor, logged = 0, []
    last = stamp(session["start"])
    for n, turn in enumerate(turns, 1):
        assert turn["n"] == n and turn["thread_hash"] == thread
        assert last <= stamp(turn["start"]) <= stamp(turn["end"]) <= stamp(session["end"])
        last = stamp(turn["end"])
        assert 0 < turn["duration_ms"] <= plan["seconds_per_turn"] * 1000
        assert not turn["timeout"] and turn["exit_code"] == 0 and not turn["errors"] and not turn["invalid_lines"]
        assert any(m["phase"] == "final_answer" and m["text"] for m in turn["messages"])
        assert re.fullmatch("[0-9a-f]{64}", turn["raw_events_sha256"])
        prompt = (plan["prefix"][mode].replace("{skill}", skill) if n == 1 else "") + turn["input"]
        assert turn["full_prompt_sha256"] == digest(prompt) and turn["prompt_bytes"] == len(prompt.encode())
        logged.append(digest(prompt))
        start, end = turn["request_range"]
        assert cursor == start < end <= len(routes)
        cursor = end
        if n > 1 or mode != "attachment":
            assert not turn["commands"]
    assert logged == audit["logged_prompts"] and cursor == len(routes)
    if mode in ("project", "personal"):
        subdir = "work" if mode == "project" else "home"
        path = subdir + "/.agents/skills/enterprise-discovery/SKILL.md"
        assert session["absent_before_install"] and session["removed_after_run"]
        assert session["files"] == {path: digest(skill)}
        assert audit["injections"] and all(i["path"] == "<case>/" + path and i["complete_skill"]
                                           and i["body_sha256"] == digest(skill) for i in audit["injections"])
    else:
        assert not audit["injections"]
        if mode == "paste":
            assert session["files"] == {}
        else:
            assert session["files"] == {"work/先读我.txt": plan["sha256"]["trial/先读我.txt"],
                                        "work/enterprise-discovery/SKILL.md": digest(skill)}
            verify_attachment(skill, turns[0], audit)
    return thread


def verify_attachment(skill, turn, audit):
    # rg -n 会为每一行加上序号。重建带行号的完整输出，并核对实际工具返回。
    numbered = "".join(f"{i}:{line}" for i, line in enumerate(skill.splitlines(keepends=True), 1))
    for text in (skill, numbered):
        if not any(c["exit"] == 0 and c["sha256"] == digest(text) for c in turn["commands"]):
            continue
        for tool in audit["tools"]:
            if "result_sha256" not in tool:
                continue
            if tool["full_skill"] and text == skill:
                return
            if tool["summary"] and "Output:\n" in tool["summary"]:
                head = tool["summary"].split("Output:\n", 1)[0] + "Output:\n"
                if digest(head + text) == tool["result_sha256"]:
                    return
    raise ValueError("未能从附件工具返回值确认完整正文")


def main():
    if not __debug__:
        raise RuntimeError("请用普通 Python 模式运行，不要关闭断言")
    plan = read("protocol.json")
    skill = verify_inputs(plan)
    files = {"protocol.json", "protocol.md", "sources.md", "postflight.json", "dialogues.md"}
    threads = set()
    turns = requests = 0
    start = stamp(plan["sealed_utc"])
    for case in plan["inputs"]:
        ends = []
        for mode in plan["modes"]:
            path = f"sessions/{case}-{mode}.json"
            files.add(path)
            session = read(path)
            assert start <= stamp(session["start"])
            ends.append(stamp(session["end"]))
            try:
                thread = verify_session(plan, skill, case, mode, session)
            except Exception:
                print("请核对", path)
                raise
            assert thread not in threads
            threads.add(thread)
            turns += len(session["turns"])
            requests += len(session["routes"])
        start = max(ends)
    post = read("postflight.json")
    assert start <= stamp(post["utc"])
    assert all(post[k] == v for k, v in plan["entry"].items() if k != "utc")
    assert len(threads) == 28 and len(list((HERE / "sessions").glob("*.json"))) == 28
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ")
        files.remove(name)
        assert digest((HERE / name).read_bytes()) == expected, name
    assert not files
    print(f"复核完成。{len(threads)} 个独立会话，{turns} 轮，{requests} 次请求。")
    print("核对了固定版本、输入、加载记录、会话和请求状态。业务判断须逐轮看原话。")


if __name__ == "__main__":
    main()
