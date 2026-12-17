#!/usr/bin/env python3
import hashlib
import json
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROTOCOL_PATH = ROOT / "docs/prototypes/enterprise-discovery-package-retest/protocol.json"


def sha256(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def git_show_bytes(commit, path):
    return subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    ).stdout


def main():
    protocol = json.loads(PROTOCOL_PATH.read_text(encoding="utf-8"))
    sessions = json.loads((HERE / "sessions.json").read_text(encoding="utf-8"))
    scoring = json.loads((HERE / "scoring.json").read_text(encoding="utf-8"))
    model = json.loads((HERE / "model-verification.json").read_text(encoding="utf-8"))
    ade = json.loads((HERE / "ade-session.json").read_text(encoding="utf-8"))
    commit = protocol["frozen_product_commit"]

    protocol_sha = sha256(PROTOCOL_PATH.read_bytes())
    assert sessions["protocol_sha256"] == protocol_sha
    assert scoring["protocol_sha256"] == protocol_sha
    for rel, expected in protocol["frozen_hashes"].items():
        assert sha256(git_show_bytes(commit, rel)) == expected

    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_id"] == "deepseek-flash"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    for audit in model["route_audits"].values():
        assert audit["request_count"] > 0
        assert all(
            r["model"] == "deepseek-flash"
            and r["request_model"] == "ccs-deepseek/deepseek-flash"
            and r["status_code"] == 200
            for r in audit["routes"]
        )

    assert ade["harness"] == "Codex"
    assert ade["model_requested"] == "ccs-deepseek/deepseek-flash"
    assert ade["effort"] == "max"
    assert ade["tool_calls"] == 0
    assert len(ade["model_turns"]) == 2
    assert all(
        t["model"] == "ccs-deepseek/deepseek-flash" and t["effort"] == "max"
        for t in ade["model_turns"]
    )
    assert len(ade["turns"]) == 2
    assert "先维持现状" in ade["turns"][1]["assistant_response"]

    skill_text = git_show_bytes(commit, "skills/enterprise-discovery/SKILL.md").decode("utf-8")
    skill_sha = sha256(skill_text)
    cases = sessions["cases"]
    assert len(cases) == 24
    assert sum(len(c["turns"]) for c in cases) == 42
    assert len({c["id"] for c in cases}) == 24
    assert sum(c["run_source"] == "clean_rerun" for c in cases) == 3
    assert sum(c["run_source"] == "full_run" for c in cases) == 21
    assert {c["case_id"] for c in sessions["excluded_attempts"]} == {
        "ONLINE-UNNAMED",
        "OFFLINE-PUBLIC",
        "HANDOFF-S2-FAIL-FIRST",
    }
    assert len(scoring["cases"]) == 24
    assert [c["case_id"] for c in scoring["cases"]] == [c["id"] for c in cases]
    assert sum(c["outcome"] == "pass" for c in scoring["cases"]) == 19

    launch = protocol["launch_modes"]
    by_id = {c["id"]: c for c in cases}
    for c in cases:
        first = c["turns"][0]
        if c["startup_mode"] == "handoff":
            expected = first["input"]
        elif c["startup_mode"] == "paste":
            if c["id"] == "MODE-PASTE":
                prefix = (
                    launch["paste"]["first_prompt_prefix"]
                    + launch["paste"]["readme_opening_prefix"]
                )
            else:
                prefix = launch["paste"]["first_prompt_prefix"] + "\n\n"
            expected = skill_text + "\n\n" + prefix + c["business_turns"][0]
        elif c["startup_mode"] == "attachment":
            expected = launch["attachment"]["first_prompt_prefix"] + c["business_turns"][0]
        elif c["startup_mode"] == "native":
            expected = launch["native"]["first_prompt"].format(opening=c["business_turns"][0])
        else:
            raise AssertionError(c["startup_mode"])
        assert sha256(expected) == first["full_prompt_sha256"], c["id"]
        for t in c["turns"][1:]:
            assert sha256(t["input"]) == t["full_prompt_sha256"], c["id"]

    attach = by_id["MODE-ATTACH"]
    assert attach["skill_read_verified"] is True
    native = by_id["MODE-NATIVE"]
    assert native["native_skill_injection"]["verified"] is True
    assert native["native_skill_injection"]["injected_body_sha256"] == skill_sha

    corrected = by_id["ADVICE-CORRECTED"]["turns"][1]["final_answer"]
    assert "维持现状" in corrected
    online = by_id["ONLINE-UNNAMED"]
    assert online["run_source"] == "clean_rerun"
    assert online["turns"][0]["timed_out"] is True
    handoff = by_id["HANDOFF-S2-FAIL-FIRST"]
    assert handoff["run_source"] == "clean_rerun"
    assert handoff["material_kind"] == "first_sentence"
    assert "共同批准" not in handoff["material"]
    assert "可以恢复重退" in handoff["turns"][0]["final_answer"]
    offline = by_id["OFFLINE-PUBLIC"]
    assert offline["run_source"] == "clean_rerun"
    assert "无法核验" in offline["turns"][0]["final_answer"]

    for name in ("sessions.json", "scoring.json", "ade-session.json"):
        text = (HERE / name).read_text(encoding="utf-8")
        assert "/Users/" not in text
        assert "experimental_bearer_token=" not in text
        assert "rollout-" not in text

    print(
        "ok: 24 cases, 42 turns, model=DeepSeek-V4.1-Flash/1214, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
