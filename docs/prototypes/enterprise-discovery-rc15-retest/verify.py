"""从仓库的两份固定提交复核输入、版本、运行记录和逐项判定覆盖。"""
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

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


def audit(case, hashes, rec):
    assert case["thread_hash"] not in threads
    threads.add(case["thread_hash"])
    assert rec["cli_version"] == "0.179.0" and rec["same_workdir"]
    assert rec["subagents"] == ["disabled"] and rec["provider"] == "custom"
    assert rec["turns"] == len(hashes)
    assert len(case["routes"]) >= len(hashes)
    for route in case["routes"]:
        assert route["status"] == 200 and route["model"] == "deepseek-flash"
        assert route["request_model"] == cfg["entry"]["visible_model"]


gate_count = 0
assert len(list((HERE / "sessions").glob("*.json"))) == len(pairs) == 16
for i, pair in enumerate(pairs, 1):
    c = read(f"sessions/{i:02}.json")
    assert c["number"] == i and c["pair"] == pair["pair"] and c["group"] == "candidate"
    family, condition = pair["family"], pair["condition"]
    assert (c["family"], c["condition"]) == (family, condition)
    assert c["stop"] and 1 <= len(c["turns"]) <= 4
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
        assert not a["calls"] and not c["tool_log"]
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

sealed = {f"sessions/{i:02}.json" for i in range(1, 17)} | {"package.json", "protocol.json"}
for line in (HERE / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ")
    sealed.remove(name)
    assert sha((HERE / name).read_bytes()) == digest, name
assert not sealed
print("Verified frozen assets, inputs, routes and evidence hashes. Review business judgments separately.")
