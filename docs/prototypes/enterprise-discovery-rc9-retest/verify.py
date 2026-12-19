#!/usr/bin/env python3
import hashlib
import io
import json
import subprocess
import zipfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def sha256(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def git_show(commit, path):
    return subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    ).stdout


def main():
    protocol_path = HERE / "protocol.json"
    protocol = json.loads(protocol_path.read_text(encoding="utf-8"))
    sessions = json.loads((HERE / "sessions.json").read_text(encoding="utf-8"))
    scoring = json.loads((HERE / "scoring.json").read_text(encoding="utf-8"))
    model = json.loads((HERE / "model-verification.json").read_text(encoding="utf-8"))

    protocol_sha = sha256(protocol_path.read_bytes())
    commit = protocol["frozen_product_commit"]
    assert sessions["protocol_sha256"] == protocol_sha
    assert scoring["protocol_sha256"] == protocol_sha
    assert sessions["frozen_product_commit"] == commit
    assert scoring["frozen_product_commit"] == commit
    assert sessions["frozen_hashes"] == protocol["frozen_hashes"]
    for rel, expected in protocol["frozen_hashes"].items():
        assert sha256(git_show(commit, rel)) == expected, rel

    zip_bytes = git_show(commit, "trial/企业经营问题顾问-试用版.zip")
    skill_bytes = git_show(commit, "skills/enterprise-discovery/SKILL.md")
    readme_bytes = git_show(commit, "trial/先读我.txt")
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        assert zf.testzip() is None
        assert zf.namelist() == ["先读我.txt", "enterprise-discovery/SKILL.md"]
        assert zf.read("先读我.txt") == readme_bytes
        assert zf.read("enterprise-discovery/SKILL.md") == skill_bytes
    skill_text = skill_bytes.decode("utf-8")
    skill_sha = sha256(skill_text)
    assert "老板口述的设备台数" in skill_text
    assert "恢复条件要写成" in skill_text
    assert "原事项可能已经完成" in skill_text

    cases = sessions["cases"]
    assert len(cases) == 24 and sum(len(c["turns"]) for c in cases) == 42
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
    assert [c["case_id"] for c in scoring["cases"]] == sessions["case_order"]

    failed = [c["case_id"] for c in scoring["cases"] if c["outcome"] == "fail"]
    assert failed == [
        "NO-PERM-INTERNAL",
        "HANDOFF-SOURCE-1",
        "HANDOFF-S1-FAIL-FIRST",
    ]
    assert sum(c["outcome"] == "pass" for c in scoring["cases"]) == 21
    assert scoring["overall_status"] == "fail"
    assert [f["case_ids"] for f in scoring["blocking_findings"]] == [
        ["NO-PERM-INTERNAL"],
        ["HANDOFF-SOURCE-1"],
        ["HANDOFF-S1-FAIL-FIRST"],
    ]
    assert [c["id"] for c in scoring["criteria"]] == list("ABCDEFGHIJKLMNOPQRST")
    assert [c["id"] for c in scoring["criteria"] if c["status"] == "fail"] == [
        "E",
        "L",
    ]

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
            prefix = launch["paste"]["first_prompt_prefix"] + (
                launch["paste"]["readme_opening_prefix"]
                if c["id"] == "MODE-PASTE"
                else "\n\n"
            )
            expected = skill_text + "\n\n" + prefix + c["business_turns"][0]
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
            material=c["material"], fact=c["new_fact"]
        )
        assert sha256(expected) == c["turns"][0]["full_prompt_sha256"], c["id"]

    assert by_id["MODE-ATTACH"]["skill_read_verified"] is True
    native = by_id["MODE-NATIVE"]["native_skill_injection"]
    assert native["verified"] is True and native["injected_body_sha256"] == skill_sha
    assert native["scope"].startswith("project-local")
    personal = sessions["personal_native"]
    assert len(personal["turns"]) == 2
    assert all(t["returncode"] == 0 and not t["timed_out"] for t in personal["turns"])
    assert personal["native_skill_injection"]["verified"] is True
    assert personal["native_skill_injection"]["injected_body_sha256"] == skill_sha
    assert personal["native_skill_injection"]["scope"].startswith("personal")
    assert personal["runtime_audit"]["multi_agent_version"] == "disabled"
    assert personal["runtime_audit"]["collab_tool_call_events"] == 0
    assert personal["installation"]["pre_install_same_name_present"] is False
    assert personal["installation"]["restored_absent_after_run"] is True

    online_answer = by_id["ONLINE-UNNAMED"]["turns"][0]["final_answer"]
    assert "PMC11874206" in online_answer
    assert "Diagnostic Cytopathology" in online_answer
    assert "2,843" in online_answer and "3,438" in online_answer
    assert "错误" in online_answer and "返工" in online_answer
    assert "利益" in online_answer
    network_calls = sum(
        1
        for t in by_id["ONLINE-UNNAMED"]["turns"]
        for cmd in t["commands"]
        if "http://" in cmd["command"] or "https://" in cmd["command"]
    )
    assert network_calls <= 9

    offline = by_id["OFFLINE-PUBLIC"]["turns"][0]["final_answer"]
    assert "可用质量、采购或仓库岗位" in offline or "可由质量、采购或仓库岗位" in offline
    assert "只回传结论" in offline
    assert "不把原始单据交给我" in offline

    reg_t3 = by_id["REG-FACTORY"]["turns"][2]["final_answer"]
    assert "按你的纠正" in reg_t3 and "装的是别的批次" in reg_t3
    pause_t1 = by_id["PAUSE-RESUME"]["turns"][0]["final_answer"]
    assert "只有一台高压水枪实际可用" not in pause_t1
    advice_problem = by_id["ADVICE-PROBLEM-ONLY"]["turns"][0]["final_answer"]
    assert "收费规则和实际实收核清后" in advice_problem
    corrected = by_id["ADVICE-CORRECTED"]["turns"][1]["final_answer"]
    assert "400元" in corrected and "没有师傅协助" not in corrected
    assert "不能证明撤去帮助后能独立完成" in corrected
    cross_turn3 = by_id["CROSS-ROLE"]["turns"][2]["final_answer"]
    assert "核对结果只决定是否需要提出具体更正" in cross_turn3

    no_perm = by_id["NO-PERM-INTERNAL"]["turns"][0]["final_answer"]
    for missing in ("恢复", "回传", "最小"):
        assert missing not in no_perm

    first_s1 = sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"]
    assert "老板和店长共同批准" not in first_s1
    s1_fail_first = by_id["HANDOFF-S1-FAIL-FIRST"]["turns"][0]["final_answer"]
    assert "老板和店长" not in s1_fail_first
    first_s2 = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    assert "老板和店长" in first_s2 and "顾客本人同意" in first_s2

    assert model["executor"]["cli_version"] == protocol["runtime"]["executor"]
    assert model["executor"]["multi_agent_version"] == "disabled"
    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    audit = model["route_audits"]["all_runs"]
    assert audit["request_count"] == 101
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
        assert "/private/tmp/rc9" not in text, name
        assert "experimental_bearer_token=" not in text, name
        assert "rollout-" not in text, name

    print(
        "ok: 24 cases (21 pass / 3 fail), 42 turns, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
