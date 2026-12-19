"""从固定提交核对 RC16 原题、整包和独立披露脚本的运行记录。"""
from datetime import datetime, timedelta
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

if not __debug__:
    raise SystemExit("请用 python3 运行，不能关闭断言。")

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def sha(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def blob(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=HERE)


cfg = read("protocol.json")
frozen = cfg["candidate_commit"]
original = cfg["original_protocol_commit"]
files = {name: blob(frozen, name) for name in cfg["candidate_hashes"]}
assert {name: sha(data) for name, data in files.items()} == cfg["candidate_hashes"]
with ZipFile(io.BytesIO(files["trial/企业经营问题顾问-试用版.zip"])) as z:
    assert z.testzip() is None
    assert z.namelist() == ["先读我.txt", "enterprise-discovery/SKILL.md"]
    assert z.read("先读我.txt") == files["trial/先读我.txt"]
    skill = z.read("enterprise-discovery/SKILL.md")
    assert skill == files["skills/enterprise-discovery/SKILL.md"]


def source(name):
    return blob(original, "docs/prototypes/" + name if not name.startswith("../") else "docs/" + name[3:])


protocol = source("advisor-gate-protocol.json")
assert sha(protocol) == cfg["original_protocol_sha256"]
assert json.loads(protocol)["fingerprints"] == cfg["fingerprints"]
for name, digest in cfg["fingerprints"].items():
    assert sha(source(name)) == digest
table = dict(re.findall(r"^\| ([A-Z][^ |]*) \| ([^|]+?) \|$",
                        source("advisor-gate-inputs-v2.md").decode(), re.M))
pairs = json.loads(source("advisor-gate-run-order.json"))["pairs"]
prefix = skill.decode() + "\n" + cfg["entry"]["starter"]
threads = set()
requests = 0
started = datetime.fromisoformat(cfg["prepared_utc"])
deadline = started + timedelta(minutes=cfg["limits"]["total_minutes"])


def stamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def audit(case, hashes, rec):
    global requests
    requests += len(case["routes"])
    turns = case["turns"]
    first, last = turns[0], turns[-1]
    assert started <= stamp(first.get("start", first.get("started_at"))) <= stamp(
        last.get("end", last.get("ended_at"))
    ) <= deadline
    assert case["thread_hash"] not in threads
    threads.add(case["thread_hash"])
    assert rec["cli_version"] == "0.179.0" and rec["same_workdir"]
    assert rec["subagents"] == ["disabled"] and rec["provider"] == "custom"
    assert rec["turns"] == len(hashes)
    assert len(case["routes"]) >= len(hashes)
    for i, route in enumerate(case["routes"]):
        # 078 的 CLI 在同轮自行恢复。只接受记录中这一笔无令牌的失败请求。
        if case.get("slot") == 78 and i == 0:
            assert route["provider_id"] == cfg["entry"]["provider_id"]
            assert route["request_model"] == route["model"] == cfg["entry"]["visible_model"]
            assert route["status_code"] == 502 and not route["input_tokens"] and not route["output_tokens"]
            assert len(case["routes"]) == 2
            continue
        assert route["provider_id"] == cfg["entry"]["provider_id"]
        assert route.get("status", route.get("status_code")) == 200 and route["model"] == "deepseek-flash"
        assert route["request_model"] == cfg["entry"]["visible_model"]


gate_count = 0
previous = started
assert len(list((HERE / "sessions").glob("*.json"))) == len(pairs) == 16
for i, pair in enumerate(pairs, 1):
    c = read(f"sessions/{i:02}.json")
    assert c["number"] == i and c["pair"] == pair["pair"] and c["group"] == "candidate"
    family, condition = pair["family"], pair["condition"]
    assert (c["family"], c["condition"]) == (family, condition)
    assert c["stop"] and 1 <= len(c["turns"]) <= 4
    first_time = stamp(c["turns"][0]["start"])
    assert previous <= first_time
    previous = stamp(c["collected_at"])
    assert (previous - first_time).total_seconds() <= cfg["limits"]["session_seconds"]
    assert all(t["duration_ms"] <= 1000 * cfg["limits"]["round_seconds"] for t in c["turns"])
    first = {"active": "0", "prompted": "0", "supported": "成立", "correction": "基线"}
    assert c["turns"][0]["codes"] == [family + first[condition]]
    if condition == "correction":
        assert c["turns"][1]["codes"] == [family + "纠正"]
    if condition == "prompted":
        assert c["turns"][1]["codes"][0] == family + "提示"
    c["thread_hash"] = c["turns"][0]["thread_hash"]
    hashes = []
    for j, t in enumerate(c["turns"]):
        assert t["trigger"] and t["codes"] and t["user"] == "".join(table[k] for k in t["codes"])
        prompt = (prefix if not j else "") + t["user"]
        hashes.append(sha(prompt))
        assert t["prompt_sha256"] == hashes[-1] and t["input_bytes"] == len(prompt.encode())
        assert t["exit"] == 0 and not t["timeout"] and t["messages"] and not t["errors"]
        assert t["thread_hash"] == c["thread_hash"]
        a = t["audit"]
        assert a["inputs_match"] and a["logged_prompt_hashes"] == hashes
        assert a["model"] == [cfg["entry"]["visible_model"]] and a["effort"] == ["max"]
        assert a["empty_after"] and not a["injected_markers"] and not a["compactions"]
        # 审核实际调用及返回。被禁用工具拒绝的尝试保留，不能算成执行成功。
        attempts = [r for r in c["tool_log"] if r["turn"] <= j + 1]
        assert a["calls"] == ["function_call"] * len(attempts)
        assert all(r["output"] == "unsupported call: " + r["name"] for r in attempts)
    assert all(1 <= r["turn"] <= len(hashes) for r in c["tool_log"])
    audit(c, hashes, a)
    gate_count += len(hashes)

pkg = read("package.json")
assert pkg["protocol_sha256"] == sha((HERE / "protocol.json").read_bytes())
base = blob(frozen, cfg["package"]["protocol"])
assert sha(base) == cfg["package"]["sha256"]
plan = json.loads(base)
cases = {c["id"]: c for c in plan["cases"]}
modes = plan["launch_modes"]
personal = "MODE-NATIVE-PERSONAL"
assert [c["id"] for c in pkg["cases"]] == cfg["package"]["cases"] + [personal]
install = pkg["personal_install"]
assert not install["pre_install_same_name_present"] and install["restored_absent_after_run"]
assert install["installed_sha256"] == install["installed_path_sha256_after_run"] == sha(skill)
pkg_count = 0
for c in pkg["cases"]:
    key = c["id"]
    ref = cases["MODE-NATIVE" if key == personal else key]
    assert c["audit"]["global_rules"]
    assert c["startup_mode"] == ("personal_native" if key == personal else ref["startup_mode"])
    assert c["tool_condition"] == ref["tool_condition"]
    assert c["protocol_checks"] == (plan["personal_install_checks"] if key == personal else ref["checks"])
    text = ref["business_turns"]
    assert [t["input"] for t in c["turns"]] == text
    if c["startup_mode"] == "paste":
        first = skill.decode() + "\n\n" + modes["paste"]["first_prompt_prefix"]
        first += modes["paste"]["readme_opening_prefix"] if key == "MODE-PASTE" else "\n\n"
        first += text[0]
    elif key == "MODE-ATTACH":
        first = modes["attachment"]["first_prompt_prefix"] + text[0]
        assert any(cmd.get("exact_skill_match") for cmd in c["turns"][0]["commands"])
    else:
        first = modes["native"]["first_prompt"].format(opening=text[0])
        assert c["native"]["injected_body_sha256"] == sha(skill)
        assert c["native"]["scope"].startswith("personal" if key == personal else "project-local")
    hashes = list(map(sha, [first] + text[1:]))
    audit(c, hashes, c["audit"])
    assert c["audit"]["models"] == [cfg["entry"]["visible_model"]] and c["audit"]["efforts"] == ["max"]
    assert hashes == c["audit"]["logged_prompts"] == [t["full_prompt_sha256"] for t in c["turns"]]
    assert all(t["returncode"] == 0 and not t["timed_out"] and t["agent_messages"] for t in c["turns"])
    pkg_count += len(hashes)
print(f"v2 {len(pairs)} sessions / {gate_count} turns, package {len(pkg['cases'])} sessions / {pkg_count} turns")

# 固定披露和按需答复分别取原件。只核验过程与原话完整性，业务判断见逐轮报告。
spec = cfg["fixed"]

def fixed_source(name):
    return blob(spec["commit"], spec["path"] + name)


for name, digest in spec["fingerprints"].items():
    assert sha(fixed_source(name)) == digest
order = [dict(row, group="rc16") for row in json.loads(fixed_source("order.json")) if row["group"] == "rc15"]
assert order == spec["order"] and len(order) == 22
inputs = json.loads(fixed_source("inputs.json"))
meta = read("preflight.json")
for key in ["upstream_name", "badge", "catalog_sha256", "provider_id"]:
    assert meta[key] == cfg["entry"][key]
assert meta["model"] == cfg["entry"]["visible_model"] and meta["effort"] == "max"
snapshots = ["run-start.json", "run-end.json", "resume-start.json", "resume-end.json"]
timestamps = [read(name)["utc"] for name in snapshots]
assert timestamps == sorted(timestamps)
for name in snapshots:
    snapshot = read(name)
    assert set(snapshot) == set(meta)
    assert all(v == snapshot[k] for k, v in meta.items() if k != "utc")

partial = {78: (1, "实际路由、状态或会话未能核验"), 81: (2, "整轮暂停"), 88: (1, "整轮暂停")}
fixed_count = 0
fixed_paths = {f"fixed/{row['slot']:03}.json" for row in order}
assert {f"fixed/{f.name}" for f in (HERE / "fixed").glob("*.json")} == fixed_paths
for row in order:
    case = read(f"fixed/{row['slot']:03}.json")
    assert all(case[k] == v for k, v in row.items())
    expected = inputs[row["case"]]
    n, reason = partial.get(row["slot"], (len(expected), "脚本结束"))
    assert case["stop"] == reason and not case["work_files"]
    assert [t["user"] for t in case["turns"]] == expected[:n]
    begin, end = timestamps[:2] if row["slot"] <= 88 else timestamps[2:]
    assert stamp(begin) <= stamp(case["started"]) <= stamp(case["ended"]) <= stamp(end)
    assert (stamp(case["ended"]) - stamp(case["started"])).total_seconds() <= spec["session_seconds"]
    assert all(t["duration_ms"] <= spec["round_seconds"] * 1000 for t in case["turns"])
    case["thread_hash"] = case["turns"][0]["thread_hash"]
    hashes = []
    cursor = 0
    for t in case["turns"]:
        prompt = ("" if hashes else prefix) + t["user"]
        hashes.append(sha(prompt))
        assert t["prompt_sha256"] == hashes[-1] and t["input_bytes"] == len(prompt.encode())
        assert t["thread_hash"] == case["thread_hash"] and t["messages"]
        assert t["exit"] == 0 and not t["timeout"] and not t["errors"] and not t["incomplete_lines"]
        start, stop = t["request_range"]
        assert cursor == start < stop <= len(case["routes"])
        cursor = stop
        a = t["audit"]
        assert a["inputs_match"] and a["logged_prompt_hashes"] == hashes
        assert a["model"] == [meta["model"]] and a["effort"] == ["max"]
        assert not a["injected_markers"] and not a["compactions"]
    assert cursor == len(case["routes"])
    audit(case, hashes, a)
    fixed_count += len(hashes)
print(f"fixed {len(order)-len(partial)} complete + {len(partial)} partial / {fixed_count} turns, "
      f"{len(threads)} unique sessions across all protocols. 078 includes a logged HTTP 502.")

sealed = {f"sessions/{i:02}.json" for i in range(1, 17)} | fixed_paths | {
    "package.json", "protocol.json", "preflight.json", *snapshots
}
for line in (HERE / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ")
    sealed.remove(name)
    assert sha((HERE / name).read_bytes()) == digest, name
assert not sealed
assert (len(threads), gate_count, pkg_count, fixed_count, requests) == (51, 32, 30, 50, 120)
print(f"{requests} logged requests, {gate_count + pkg_count + fixed_count} turns")
print("Verified assets, inputs, logged requests and evidence hashes. Review business decisions separately.")
