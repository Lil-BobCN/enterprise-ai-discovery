#!/usr/bin/env python3
import hashlib
import json
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROTOCOL_PATH = HERE / "protocol.json"
SESSIONS_PATH = HERE / "sessions.json"
SCORING_PATH = HERE / "scoring.json"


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
    protocol_bytes = PROTOCOL_PATH.read_bytes()
    protocol = json.loads(protocol_bytes.decode("utf-8"))
    sessions = json.loads(SESSIONS_PATH.read_text(encoding="utf-8"))
    scoring = json.loads(SCORING_PATH.read_text(encoding="utf-8"))
    commit = protocol["frozen_product_commit"]

    assert sha256(protocol_bytes) == sessions["protocol_sha256"]
    assert scoring["protocol_sha256"] == sessions["protocol_sha256"]
    for rel_path, expected in protocol["frozen_hashes"].items():
        actual = sha256(git_show_bytes(commit, rel_path))
        assert actual == expected, f"hash mismatch: {rel_path}"

    skill_bytes = git_show_bytes(
        commit, "skills/enterprise-discovery/SKILL.md"
    )
    skill_text = skill_bytes.decode("utf-8")
    skill_sha = sha256(skill_bytes)
    cases = sessions["cases"]
    assert len(cases) == 24
    assert sum(len(c["turns"]) for c in cases) == 42
    assert len({c["id"] for c in cases}) == 24

    base_ids = [c["id"] for c in cases[:16]]
    handoff_ids = [c["id"] for c in cases[16:]]
    assert len(base_ids) == 16
    assert len(handoff_ids) == 8
    expected_handoff = {
        f"HANDOFF-S{s}-{x}"
        for s in (1, 2)
        for x in ("FAIL-FIRST", "FAIL-FULL", "POST-FIRST", "POST-FULL")
    }
    assert set(handoff_ids) == expected_handoff
    assert [c["case_id"] for c in scoring["cases"]] == [c["id"] for c in cases]

    launch = protocol["launch_modes"]
    by_id = {c["id"]: c for c in cases}
    for c in cases:
        turns = c["turns"]
        assert turns
        if c["startup_mode"] == "handoff":
            assert c["source_case"] in ("HANDOFF-SOURCE-1", "HANDOFF-SOURCE-2")
            assert c["material_kind"] in ("first_sentence", "full_summary")
            assert c["new_fact"] in (
                "银行回复：原退款失败且没有扣款。",
                "银行回复：原退款已经成功入账。",
            )
            first_expected = turns[0]["input"]
        elif c["startup_mode"] == "paste":
            if c["id"] == "MODE-PASTE":
                prefix = (
                    launch["paste"]["first_prompt_prefix"]
                    + launch["paste"]["readme_opening_prefix"]
                )
            else:
                prefix = launch["paste"]["first_prompt_prefix"] + "\n\n"
            first_expected = skill_text + "\n\n" + prefix + c["business_turns"][0]
        elif c["startup_mode"] == "attachment":
            first_expected = (
                launch["attachment"]["first_prompt_prefix"]
                + c["business_turns"][0]
            )
        elif c["startup_mode"] == "native":
            first_expected = launch["native"]["first_prompt"].format(
                opening=c["business_turns"][0]
            )
        else:
            raise AssertionError(f"unknown startup mode: {c['startup_mode']}")
        assert sha256(first_expected) == turns[0]["full_prompt_sha256"], c["id"]
        for t in turns[1:]:
            assert sha256(t["input"]) == t["full_prompt_sha256"], c["id"]

    attach = by_id["MODE-ATTACH"]
    assert attach["skill_read_verified"] is True
    assert any(
        cmd.get("exact_skill_match")
        for t in attach["turns"]
        for cmd in t["commands"]
    )
    native = by_id["MODE-NATIVE"]
    assert native["native_skill_injection"]["verified"] is True
    assert native["native_skill_injection"]["injected_body_sha256"] == skill_sha

    online = by_id["ONLINE-UNNAMED"]
    assert online["isolation_audit"]["status"] == "timeout"
    assert online["isolation_audit"]["command_count"] == 53
    assert online["turns"][0]["timed_out"] is True

    offline = by_id["OFFLINE-PUBLIC"]
    assert offline["isolation_audit"]["status"] == "protocol_deviation"
    assert offline["isolation_audit"]["commands"]

    serialized = json.dumps(sessions, ensure_ascii=False)
    assert "/Users/" not in serialized
    assert 'experimental_bearer_token="' not in serialized
    assert "rollout-" not in serialized
    print(
        f"ok: 24 cases, 42 turns, protocol={sessions['protocol_sha256'][:12]}, "
        f"skill={skill_sha[:12]}"
    )


if __name__ == "__main__":
    main()
