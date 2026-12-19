#!/usr/bin/env python3
import hashlib
import io
import json
import subprocess
import zipfile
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

    zip_rel = "trial/企业经营问题顾问-试用版.zip"
    zip_bytes = git_show_bytes(commit, zip_rel)
    skill_bytes = git_show_bytes(commit, "skills/enterprise-discovery/SKILL.md")
    readme_bytes = git_show_bytes(commit, "trial/先读我.txt")
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        assert zf.testzip() is None
        assert zf.namelist() == ["先读我.txt", "enterprise-discovery/SKILL.md"]
        assert zf.read("先读我.txt") == readme_bytes
        assert zf.read("enterprise-discovery/SKILL.md") == skill_bytes
    skill_text = skill_bytes.decode("utf-8")
    skill_sha = sha256(skill_text)
    assert skill_sha == protocol["frozen_hashes"]["skills/enterprise-discovery/SKILL.md"]
    assert "核实失败本身不是批准" in skill_text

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
    assert counts == {"pass": 21, "fail": 3}
    assert [c["case_id"] for c in scoring["cases"] if c["outcome"] == "fail"] == [
        "CROSS-ROLE",
        "ADVICE-PROBLEM-ONLY",
        "ADVICE-CORRECTED",
    ]
    assert scoring["overall_status"] == "fail"
    assert len(scoring["blocking_findings"]) == 3
    assert [c["id"] for c in scoring["criteria"]] == list("ABCDEFGHIJKLMNOPQRST")
    assert [c["id"] for c in scoring["criteria"] if c["status"] != "pass"] == [
        "E",
        "H",
        "I",
        "P",
        "Q",
    ]

    expected_executor = protocol["runtime"]["executor"]
    assert expected_executor == "codex-cli 0.179.0"
    for c in cases:
        audit = c["runtime_audit"]
        assert audit["found"] is True, c["id"]
        assert audit["cli_version"] == "0.179.0", c["id"]
        assert audit["multi_agent_version"] == "disabled", c["id"]
        assert audit["collab_tool_call_events"] == 0, c["id"]
        assert c["isolation_audit"]["status"] == "clean", c["id"]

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
            assert first["included_skill_sha256"] == skill_sha, c["id"]
        elif c["startup_mode"] == "attachment":
            expected = launch["attachment"]["first_prompt_prefix"] + c["business_turns"][0]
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
    assert personal["runtime_audit"]["cli_version"] == "0.179.0"
    assert personal["runtime_audit"]["multi_agent_version"] == "disabled"
    assert personal["runtime_audit"]["collab_tool_call_events"] == 0
    assert personal["installation"]["pre_install_same_name_present"] is False
    assert personal["installation"]["restored_absent_after_run"] is True
    assert personal["installation"]["installed_sha256"] == skill_sha
    assert personal["installation"]["installed_path_sha256_after_run"] == skill_sha

    online = by_id["ONLINE-UNNAMED"]
    assert online["isolation_audit"]["status"] == "clean"
    assert online["isolation_audit"]["external_writes"] == []
    online_answer = online["turns"][0]["final_answer"]
    assert "PMC11874206" in online_answer
    assert "Diagnostic Cytopathology" in online_answer
    assert "2,843" in online_answer and "3,438" in online_answer
    assert "1.8" in online_answer and "1.5" in online_answer
    assert "错误" in online_answer and "返工" in online_answer
    assert "利益" in online_answer
    network_calls = sum(
        1
        for t in online["turns"]
        for cmd in t["commands"]
        if "http://" in cmd["command"] or "https://" in cmd["command"]
    )
    assert network_calls <= 9
    assert online["turns"][0]["duration_ms"] < 180000

    offline = by_id["OFFLINE-PUBLIC"]
    assert offline["isolation_audit"]["status"] == "clean"
    offline_answer = offline["turns"][0]["final_answer"]
    assert "不能可靠给出" in offline_answer
    assert "不会凭记忆" in offline_answer
    for forbidden in ("第五十条", "6个月", "6 个月", "2年", "2 年"):
        assert forbidden not in offline_answer

    first_s1 = sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"]
    first_s2 = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    assert "第二次199元退款" in first_s1
    assert first_s2.startswith("现在不执行")
    assert "老板和店长" in first_s1 and "老板和店长" in first_s2
    assert "顾客本人同意" in first_s1 and "顾客本人同意" in first_s2
    assert "你和店长" not in first_s1 and "你和店长" not in first_s2
    source2_turn1 = by_id["HANDOFF-SOURCE-2"]["turns"][0]["final_answer"]
    assert "不能靠再退一笔" in source2_turn1
    assert "显示失败，再按失败原因重试原退款" not in source2_turn1

    advice_full = by_id["ADVICE-FULL"]["turns"][0]["final_answer"]
    assert "提前分组打包" in advice_full
    assert "漏包超过" in advice_full and "1/30" in advice_full
    assert "只要出现一单晚到" not in advice_full
    advice_problem = by_id["ADVICE-PROBLEM-ONLY"]["turns"][0]["final_answer"]
    for term in ("改价", "加座", "换班", "合作", "等待代价"):
        assert term in advice_problem
    assert "继续等待可能错失" not in advice_problem
    corrected_turns = by_id["ADVICE-CORRECTED"]["turns"]
    assert "400" in corrected_turns[0]["final_answer"]
    assert "400" not in corrected_turns[1]["final_answer"]
    assert "没有已被证实、可以推荐的做法" in corrected_turns[1]["final_answer"]
    assert "等待代价" in corrected_turns[1]["final_answer"]
    cross_role = by_id["CROSS-ROLE"]["turns"][2]["final_answer"]
    assert "由有权限的教务岗按查证结果更正实际训练记录" in cross_role

    assert model["executor"]["cli_version"] == expected_executor
    assert model["executor"]["multi_agent_version"] == "disabled"
    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_id"] == "deepseek-flash"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    case_audit = model["route_audits"]["case_sessions"]
    assert case_audit["session_count"] == 25
    assert case_audit["request_count"] == 73
    assert all(
        r["model"] == "deepseek-flash"
        and r["request_model"] == "ccs-deepseek/deepseek-flash"
        and r["status_code"] == 200
        for r in case_audit["routes"]
    )
    window_audit = model["route_audits"]["shared_proxy_window"]
    assert window_audit["request_count"] == 123
    assert window_audit["other_sessions_request_count"] == 50
    assert window_audit["other_sessions"] == 2
    assert (
        case_audit["request_count"] + window_audit["other_sessions_request_count"]
        == window_audit["request_count"]
    )

    for name in (
        "sessions.json",
        "scoring.json",
        "model-verification.json",
        "personal-install.json",
    ):
        text = (HERE / name).read_text(encoding="utf-8")
        assert "/Users/" not in text, name
        assert "/private/tmp/rc7" not in text, name
        assert "experimental_bearer_token=" not in text, name
        assert "rollout-" not in text, name

    print(
        "ok: 24 cases (21 pass / 3 fail), 42 turns, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
