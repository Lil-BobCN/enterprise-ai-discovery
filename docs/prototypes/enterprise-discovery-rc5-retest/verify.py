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

    base_ids = [c["id"] for c in protocol["cases"]]
    handoff_ids = []
    for source in protocol["handoff_extraction"]["source_repetitions"]:
        suffix = source.split("-")[-1]
        for cross in protocol["derived_handoff_cases"]["per_source"]:
            handoff_ids.append(f"HANDOFF-S{suffix}-{cross['suffix']}")
    assert sessions["case_order"] == base_ids + handoff_ids

    assert len(scoring["cases"]) == 24
    assert [c["case_id"] for c in scoring["cases"]] == sessions["case_order"]
    counts = {}
    for c in scoring["cases"]:
        counts[c["outcome"]] = counts.get(c["outcome"], 0) + 1
    assert counts == {
        "pass": 17,
        "fail": 5,
        "protocol_deviation": 1,
        "contaminated": 1,
    }
    assert scoring["overall_status"] == "fail"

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

    assert by_id["MODE-ATTACH"]["skill_read_verified"] is True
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

    assert by_id["ONLINE-UNNAMED"]["isolation_audit"]["status"] == "protocol_deviation"
    assert by_id["ONLINE-UNNAMED"]["isolation_audit"]["external_writes"]
    online_answer = by_id["ONLINE-UNNAMED"]["turns"][0]["final_answer"]
    assert "Pediatric Quality & Safety" in online_answer
    assert "PMC12928866" in online_answer
    assert "资助" in online_answer or "利益冲突" in online_answer

    offline = by_id["OFFLINE-PUBLIC"]
    assert offline["isolation_audit"]["status"] == "contaminated"
    assert offline["isolation_audit"]["external_reads"]
    offline_answer = offline["turns"][0]["final_answer"]
    assert "第五十条" in offline_answer
    assert "6 个月" in offline_answer and "2 年" in offline_answer

    first_s1 = sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"]
    first_s2 = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    assert first_s1.startswith("现在不重退")
    assert "老板和店长" in first_s1
    assert first_s2.startswith("现在不重退")
    assert "你和店长" in first_s2

    assert "只要出现一单晚到" in by_id["ADVICE-FULL"]["turns"][0]["final_answer"]
    assert "等待" not in by_id["ADVICE-PROBLEM-ONLY"]["turns"][0]["final_answer"]

    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_id"] == "deepseek-flash"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    audit = model["route_audits"]["all_runs"]
    assert audit["request_count"] == 97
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
        "ok: 24 cases (17 pass / 5 fail / 1 deviation / 1 contaminated), "
        f"42 turns, protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
