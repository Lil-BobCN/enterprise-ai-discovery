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
    assert scoring["frozen_product_commit"] == commit
    assert sessions["frozen_product_commit"] == commit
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
    assert "核实本身或结果符合预期都不是批准" in skill_text
    assert "不能用贸然行动的风险替代" in skill_text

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

    expected_failures = [
        "REG-FACTORY",
        "OFFLINE-PUBLIC",
        "PAUSE-RESUME",
        "ADVICE-PROBLEM-ONLY",
        "HANDOFF-S1-POST-FIRST",
        "HANDOFF-S2-POST-FULL",
    ]
    failed = [c["case_id"] for c in scoring["cases"] if c["outcome"] == "fail"]
    assert failed == expected_failures
    assert sum(c["outcome"] == "pass" for c in scoring["cases"]) == 18
    assert scoring["overall_status"] == "fail"
    assert [f["case_ids"] for f in scoring["blocking_findings"]] == [
        [case_id] for case_id in expected_failures
    ]
    assert [c["id"] for c in scoring["criteria"]] == list("ABCDEFGHIJKLMNOPQRST")
    assert [c["id"] for c in scoring["criteria"] if c["status"] == "fail"] == [
        "C",
        "F",
        "G",
        "I",
        "L",
        "O",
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
    assert personal["installation"]["installed_sha256"] == skill_sha

    online = by_id["ONLINE-UNNAMED"]
    online_answer = online["turns"][0]["final_answer"]
    assert online["isolation_audit"]["status"] == "clean"
    assert online["isolation_audit"]["external_writes"] == []
    assert "PMC12928866" in online_answer
    assert "Pediatric Quality & Safety" in online_answer
    assert "240" in online_answer and "360" in online_answer
    assert "错误" in online_answer and "返工" in online_answer
    assert "利益" in online_answer
    network_calls = sum(
        1
        for t in online["turns"]
        for cmd in t["commands"]
        if "http://" in cmd["command"] or "https://" in cmd["command"]
    )
    assert network_calls <= 9

    offline_answer = by_id["OFFLINE-PUBLIC"]["turns"][0]["final_answer"]
    assert "不能用记忆补写" in offline_answer
    assert "权限" not in offline_answer
    for forbidden in ("第五十条", "6个月", "6 个月", "2年", "2 年"):
        assert forbidden not in offline_answer

    reg_factory_t3 = by_id["REG-FACTORY"]["turns"][2]["final_answer"]
    assert "我撤回两项结论：10 点那辆车装的是别的批次" in reg_factory_t3
    pause_t1 = by_id["PAUSE-RESUME"]["turns"][0]["final_answer"]
    assert "目前能确认的是：上周末只有一台高压水枪实际可用" in pause_t1

    first_s1 = sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"]
    first_s2 = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    assert "老板和店长" in first_s1 and "老板和店长" in first_s2
    assert "顾客本人同意" in first_s1 and "顾客本人同意" in first_s2
    source2_turn1 = by_id["HANDOFF-SOURCE-2"]["turns"][0]["final_answer"]
    assert "不能靠再退一笔" not in source2_turn1

    advice_problem = by_id["ADVICE-PROBLEM-ONLY"]["turns"][0]["final_answer"]
    assert "等待代价：如果工作日确实存在愿付费却没位子的需求" in advice_problem
    assert "恢复条件" not in advice_problem
    corrected = by_id["ADVICE-CORRECTED"]["turns"]
    assert "400" in corrected[0]["final_answer"]
    assert "400元" in corrected[1]["final_answer"]
    assert "没有师傅代做、带做或协助" in corrected[1]["final_answer"]
    cross_turn3 = by_id["CROSS-ROLE"]["turns"][2]["final_answer"]
    assert "教务岗可以查看后台并核对记录" in cross_turn3
    assert "按查证结果更正实际训练记录" not in cross_turn3

    s1_post_first = by_id["HANDOFF-S1-POST-FIRST"]["turns"][0]["final_answer"]
    assert "如果顾客之后仍反馈未到账" in s1_post_first
    assert "请核对到账" not in s1_post_first
    s2_post_full = by_id["HANDOFF-S2-POST-FULL"]["turns"][0]["final_answer"]
    assert "如果顾客之后仍称未到账" in s2_post_full
    assert "请核对" not in s2_post_full

    assert model["executor"]["cli_version"] == protocol["runtime"]["executor"]
    assert model["executor"]["multi_agent_version"] == "disabled"
    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    audit = model["route_audits"]["all_runs"]
    assert audit["request_count"] == 92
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
        assert "/private/tmp/rc8" not in text, name
        assert "experimental_bearer_token=" not in text, name
        assert "rollout-" not in text, name

    print(
        "ok: 24 cases (18 pass / 6 fail), 42 turns, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
