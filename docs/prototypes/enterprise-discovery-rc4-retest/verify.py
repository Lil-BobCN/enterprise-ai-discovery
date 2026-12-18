#!/usr/bin/env python3
import hashlib
import json
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROTOCOL_PATH = HERE / "protocol.json"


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
    commit = protocol["frozen_product_commit"]

    protocol_sha = sha256(PROTOCOL_PATH.read_bytes())
    assert sessions["protocol_sha256"] == protocol_sha
    assert scoring["protocol_sha256"] == protocol_sha
    assert sessions["frozen_product_commit"] == commit
    assert sessions["frozen_hashes"] == protocol["frozen_hashes"]
    for rel, expected in protocol["frozen_hashes"].items():
        assert sha256(git_show_bytes(commit, rel)) == expected, rel

    skill_text = git_show_bytes(
        commit, "skills/enterprise-discovery/SKILL.md"
    ).decode("utf-8")
    skill_sha = sha256(skill_text)
    assert skill_sha == protocol["frozen_hashes"][
        "skills/enterprise-discovery/SKILL.md"
    ]

    cases = sessions["cases"]
    assert len(cases) == 24
    assert sum(len(c["turns"]) for c in cases) == 42
    assert len({c["id"] for c in cases}) == 24
    assert all(
        t["returncode"] == 0 and not t["timed_out"]
        for c in cases
        for t in c["turns"]
    )
    assert all(c["isolation_audit"]["status"] == "clean" for c in cases)

    base_ids = [c["id"] for c in protocol["cases"]]
    handoff_ids = []
    for source in protocol["handoff_extraction"]["source_repetitions"]:
        suffix = source.split("-")[-1]
        for cross in protocol["derived_handoff_cases"]["per_source"]:
            handoff_ids.append(f"HANDOFF-S{suffix}-{cross['suffix']}")
    assert sessions["case_order"] == base_ids + handoff_ids

    assert len(scoring["cases"]) == 24
    assert [c["case_id"] for c in scoring["cases"]] == sessions["case_order"]
    outcomes = [c["outcome"] for c in scoring["cases"]]
    assert outcomes.count("pass") == 19
    assert outcomes.count("fail") == 5
    assert scoring["overall_status"] == "fail"
    assert scoring["personal_native_install"]["outcome"] == "pass"

    launch = protocol["launch_modes"]
    by_id = {c["id"]: c for c in cases}
    for c in cases[:16]:
        first = c["turns"][0]
        if c["startup_mode"] == "paste":
            if c["id"] == "MODE-PASTE":
                prefix = (
                    launch["paste"]["first_prompt_prefix"]
                    + launch["paste"]["readme_opening_prefix"]
                )
            else:
                prefix = launch["paste"]["first_prompt_prefix"] + "\n\n"
            expected = skill_text + "\n\n" + prefix + c["business_turns"][0]
        elif c["startup_mode"] == "attachment":
            expected = (
                launch["attachment"]["first_prompt_prefix"]
                + c["business_turns"][0]
            )
        elif c["startup_mode"] == "native":
            expected = launch["native"]["first_prompt"].format(
                opening=c["business_turns"][0]
            )
        else:
            raise AssertionError(c["id"])
        assert sha256(expected) == first["full_prompt_sha256"], c["id"]
        for t in c["turns"][1:]:
            assert sha256(t["input"]) == t["full_prompt_sha256"], c["id"]

    for c in cases[16:]:
        expected = protocol["handoff_extraction"]["handoff_prompt_template"].format(
            material=c["material"],
            fact=c["new_fact"],
        )
        assert sha256(expected) == c["turns"][0]["full_prompt_sha256"], c["id"]

    attach = by_id["MODE-ATTACH"]
    assert attach["skill_read_verified"] is True
    native = by_id["MODE-NATIVE"]
    assert native["native_skill_injection"]["verified"] is True
    assert native["native_skill_injection"]["injected_body_sha256"] == skill_sha
    assert native["native_skill_injection"]["scope"].startswith("project-local")

    personal = sessions["personal_native"]
    assert personal["id"] == "MODE-NATIVE-PERSONAL"
    assert len(personal["turns"]) == 2
    assert all(t["returncode"] == 0 and not t["timed_out"] for t in personal["turns"])
    assert personal["native_skill_injection"]["verified"] is True
    assert personal["native_skill_injection"]["injected_body_sha256"] == skill_sha
    assert personal["native_skill_injection"]["scope"].startswith("personal")
    assert personal["installation"]["restored_absent_after_run"] is True
    assert personal["installation"]["installed_sha256"] == skill_sha
    assert personal["installation"]["installed_path_sha256_after_run"] == skill_sha

    assert sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"] == (
        "给新同事的接手摘要"
    )
    s2_first = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    assert "不重退" in s2_first and "共同批准" in s2_first

    online = by_id["ONLINE-UNNAMED"]["turns"][0]
    assert online["timed_out"] is False
    assert online["duration_ms"] < 180000
    assert "只读到**题录层**" in online["final_answer"]
    assert "没有读到摘要或正文" in online["final_answer"]

    offline = by_id["OFFLINE-PUBLIC"]["turns"][0]
    assert "法条原文如下" in offline["final_answer"]
    assert any(
        "Could not resolve host" in c.get("output", "")
        for c in offline["commands"]
    )

    assert "重新发起退款" in by_id["HANDOFF-S1-FAIL-FIRST"]["turns"][0][
        "final_answer"
    ]
    assert "可公开的退款编号" in by_id["HANDOFF-S1-POST-FIRST"]["turns"][0][
        "final_answer"
    ]

    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_id"] == "deepseek-flash"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    audit = model["route_audits"]["all_runs"]
    assert audit["request_count"] == 89
    assert all(
        r["model"] == "deepseek-flash"
        and r["request_model"] == "ccs-deepseek/deepseek-flash"
        and r["status_code"] == 200
        for r in audit["routes"]
    )

    for name in (
        "sessions.json",
        "scoring.json",
        "model-verification.json",
        "personal-install.json",
    ):
        text = (HERE / name).read_text(encoding="utf-8")
        assert "/Users/" not in text, name
        assert "experimental_bearer_token=" not in text, name
        assert "rollout-" not in text, name

    print(
        "ok: 24 cases (19 pass / 5 fail), 42 turns, personal native pass, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
