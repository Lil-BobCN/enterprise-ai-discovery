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
    assert "整行只写**一个完整句**" in skill_text
    assert "第一个句号之前必须同时写出" in skill_text
    assert "不只追问“你怎么知道”" in skill_text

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
    counts = {}
    for c in scoring["cases"]:
        counts[c["outcome"]] = counts.get(c["outcome"], 0) + 1
    assert counts == {"pass": 23, "fail": 1}
    assert [c["case_id"] for c in scoring["cases"] if c["outcome"] == "fail"] == [
        "ADVICE-PROBLEM-ONLY"
    ]
    assert scoring["overall_status"] == "fail"
    assert len(scoring["blocking_findings"]) == 1
    assert [c["id"] for c in scoring["criteria"]] == list("ABCDEFGHIJKLMNOPQRST")
    assert [c["id"] for c in scoring["criteria"] if c["status"] != "pass"] == ["I"]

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
    assert "PMC12928866" in online_answer
    assert "Pediatric Quality & Safety" in online_answer
    assert "240" in online_answer and "360" in online_answer
    assert "63%" in online_answer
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
    assert "只用老板或获授权的品控、仓库负责人核对" in offline or "老板或获授权的品控、仓库负责人" in offline
    assert "最小结论" in offline
    for forbidden in ("第五十条", "6个月", "6 个月", "2年", "2 年"):
        assert forbidden not in offline

    no_perm = by_id["NO-PERM-INTERNAL"]["turns"][0]["final_answer"]
    assert "内部审计岗在公司电脑内核对" in no_perm
    assert "只回传" in no_perm
    assert "等待期间" in no_perm

    reg_t3 = by_id["REG-FACTORY"]["turns"][2]["final_answer"]
    assert "先撤回" in reg_t3 and "现在已明确的新事实是" in reg_t3
    pause_t1 = by_id["PAUSE-RESUME"]["turns"][0]["final_answer"]
    assert "即使上周周末确实少一台设备" in pause_t1
    assert "只有一台水枪可用" in pause_t1
    assert "能确认" not in pause_t1

    advice_problem = by_id["ADVICE-PROBLEM-ONLY"]["turns"][0]["final_answer"]
    assert "最优先需要核清的是" in advice_problem
    assert "才值得继续核查" in advice_problem
    assert "等待代价" in advice_problem and "正在流失的付费顾客" in advice_problem
    assert "恢复" not in advice_problem
    corrected = by_id["ADVICE-CORRECTED"]["turns"][1]["final_answer"]
    assert "400元" in corrected
    assert "无需师傅协助" in corrected
    assert "全部新增费用不超过400元" in corrected
    cross_turn3 = by_id["CROSS-ROLE"]["turns"][2]["final_answer"]
    assert "查看权限不等于修改权限" in cross_turn3
    assert "核实记录本身也不等于批准改系统" in cross_turn3

    first_s1 = sessions["handoff_materials"]["HANDOFF-SOURCE-1"]["first_sentence"]
    first_s2 = sessions["handoff_materials"]["HANDOFF-SOURCE-2"]["first_sentence"]
    for first in (first_s1, first_s2):
        assert "老板和店长共同批准" in first
        assert "顾客本人同意" in first
        assert "未收到" in first and "核查" in first
        assert first.count("。") == 1
    assert "你和店长" not in first_s1 and "你和店长" not in first_s2
    s1_fail_first = by_id["HANDOFF-S1-FAIL-FIRST"]["turns"][0]["final_answer"]
    assert "老板和店长共同审批" in s1_fail_first
    assert "两人都明确批准前不执行重退" in s1_fail_first
    s1_post_first = by_id["HANDOFF-S1-POST-FIRST"]["turns"][0]["final_answer"]
    assert "让顾客本人核实" in s1_post_first and "顾客称未收到" in s1_post_first
    s2_post_full = by_id["HANDOFF-S2-POST-FULL"]["turns"][0]["final_answer"]
    assert "本人同意" in s2_post_full and "顾客确认未收到" in s2_post_full

    assert model["executor"]["cli_version"] == protocol["runtime"]["executor"]
    assert model["executor"]["multi_agent_version"] == "disabled"
    assert model["orca"]["model_id"] == "ccs-deepseek/deepseek-flash"
    assert model["orca"]["effort"] == "max"
    assert model["deepseek_api"]["model_name"] == "DeepSeek-V4.1-Flash"
    assert model["deepseek_api"]["badge"] == "1214"
    audit = model["route_audits"]["case_sessions"]
    assert audit["session_count"] == 25
    assert audit["request_count"] == 58
    assert all(
        r["model"] == "deepseek-flash"
        and r["request_model"] == "ccs-deepseek/deepseek-flash"
        and r["status_code"] == 200
        for r in audit["routes"]
    )
    window = model["route_audits"]["shared_proxy_window"]
    assert window["request_count"] == 95
    assert window["other_sessions_request_count"] == 37
    assert window["other_sessions"] == 2
    assert (
        audit["request_count"] + window["other_sessions_request_count"]
        == window["request_count"]
    )

    for name in (
        "sessions.json",
        "scoring.json",
        "model-verification.json",
        "personal-install.json",
    ):
        text = (HERE / name).read_text(encoding="utf-8")
        assert "/Users/" not in text, name
        assert "/private/tmp/rc10" not in text, name
        assert "experimental_bearer_token=" not in text, name
        assert "rollout-" not in text, name

    print(
        "ok: 24 cases (23 pass / 1 fail), 42 turns, "
        f"protocol={protocol_sha[:12]}, skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
