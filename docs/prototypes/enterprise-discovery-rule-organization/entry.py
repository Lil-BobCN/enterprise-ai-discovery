"""沿用同入口对照的单轮执行器，统一开放隔离目录只读工具。输入只含当轮文字。模型和本地提供方须已由操作者获准使用。"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from datetime import datetime, timezone

MODEL = "ccs-deepseek/deepseek-flash"
EFFORT = "max"
VERSION = "codex-cli 0.179.0"
PREFIX = "请按这份《企业经营问题顾问》说明直接和我对话，不要总结文件。最近我想改善的一件事是："
OFF = ("plugins", "apps", "browser_use", "computer_use", "enable_mcp_apps",
       "multi_agent", "multi_agent_v2", "memories", "hooks", "in_app_browser")


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def sha(value):
    if isinstance(value, str):
        value = value.encode()
    return hashlib.sha256(value).hexdigest()


def new_space():
    root = Path(tempfile.mkdtemp(dir="/private/tmp")).resolve()
    for sub in ("home", "state", "work", "tmp"):
        (root / sub).mkdir(mode=0o700)
    return root


def argv(root, catalog, base_url, thread=None):
    work = root / "work"
    args = ["codex", "exec"]
    args += ["resume"] if thread else ["--no-subagents", "-C", str(work)]
    args += ["--skip-git-repo-check", "--ignore-user-config", "--json", "-m", MODEL]
    args += ["--enable", "shell_tool", "--enable", "unified_exec"]
    for flag in OFF:
        args.extend(["--disable", flag])
    settings = {
        "approval_policy": "never", "model_provider": "custom", "model_reasoning_effort": EFFORT,
        "model_catalog_json": str(catalog), "model_providers.custom.name": "custom",
        "model_providers.custom.base_url": base_url, "model_providers.custom.wire_api": "responses",
        "model_providers.custom.requires_openai_auth": False,
        "model_providers.custom.env_key": "LOCAL_CODEX_PROVIDER_AUTH",
        "skills.include_instructions": False, "project_doc_max_bytes": 0, "web_search": "disabled",
        "shell_environment_policy.inherit": "none", "default_permissions": "isolated",
        "permissions.isolated.extends": ":read-only", "permissions.isolated.network.enabled": False,
    }
    for key, value in settings.items():
        args += ["-c", key + "=" + json.dumps(value, ensure_ascii=False)]
    rules = '"/Users"="deny","/private/tmp"="deny","/tmp"="deny","/private/var/folders"="deny",'
    args += ["-c", "permissions.isolated.filesystem={" + rules + json.dumps(str(work)) + '="read"}',
             "-c", "mcp_servers={}"]
    if thread:
        args.append(thread)
    return args + ["-"]


def audit(root, thread, expected):
    records = list((root / "state/sessions").glob("**/*" + thread + ".jsonl")) if thread else []
    if len(records) != 1:
        return {"found": False}
    events = [json.loads(line) for line in records[0].read_text().splitlines() if line]
    meta = next(e["payload"] for e in events if e["type"] == "session_meta")
    ctx = [e["payload"] for e in events if e["type"] == "turn_context"]
    items = [e["payload"] for e in events if e["type"] == "response_item"]
    msgs = [part["text"] for i in items if i.get("role") == "user"
            for part in i.get("content", []) if part.get("type") == "input_text"
            and not part.get("text", "").startswith("<environment_context>")]
    injected = [i for i in items if i.get("role") in ("developer", "system", "user")]
    extra = [b.get("text", "") for i in injected for b in i.get("content", [])
             if b.get("type") == "input_text" and b.get("text", "") not in msgs]
    known_markers = ("advisor-gate", "enterprise-discovery-rule-organization", "inputs.json", "enterprise-ai-discovery", "GLOSSARY.md",
                     "单事实纠正", "记忆文件", "AGENTS.md instructions", "盲评判据")
    return {
        "found": True, "cli_version": meta.get("cli_version"),
        "provider": meta.get("model_provider"), "turns": len(ctx),
        "model": sorted({str(v.get("model")) for v in ctx}),
        "effort": sorted({str(v.get("effort")) for v in ctx}),
        "subagents": sorted({str(v.get("multi_agent_version")) for v in ctx}),
        "same_workdir": all(v.get("cwd") == str(root / "work") for v in ctx),
        "inputs_match": msgs == expected, "logged_prompt_hashes": list(map(sha, msgs)),
        "injected_markers": [s for s in known_markers if any(s in t for t in extra)],
        "calls": [i["type"] for i in items if i.get("type","").endswith("_call")],
        "compactions": sum(e["type"] == "compacted" for e in events),
        "permissions": sorted({str(v.get("approval_policy")) for v in ctx})
    }


def turn(root, catalog, base_url, auth, prompt, previous, private, thread=None, timeout=120):
    assert not private.exists()
    private.mkdir(mode=0o700, parents=True)
    args = argv(root, catalog, base_url, thread)
    env = {k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL", "SHELL", "TERM") if k in os.environ}
    env.update(HOME=str(root / "home"), CODEX_HOME=str(root / "state"),
               TMPDIR=str(root / "tmp"), LOCAL_CODEX_PROVIDER_AUTH=auth)
    assert subprocess.check_output(["codex", "--version"], env=env, text=True).strip() == VERSION
    start = utc()
    then = time.monotonic()
    try:
        run = subprocess.run(args, input=prompt.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             cwd=root / "work", env=env, timeout=timeout)
        out, err, rc = run.stdout, run.stderr, run.returncode
    except subprocess.TimeoutExpired as exc:
        out, err, rc = exc.stdout or b"", exc.stderr or b"", None
    elapsed = round((time.monotonic() - then)*1000)
    end = utc()
    for name, data in (("events.jsonl", out), ("stderr.txt", err)):
        (private / name).write_bytes(data.replace(auth.encode(), b"[redacted]"))
    events, partial = [], 0
    for line in out.splitlines():
        try:
            events.append(json.loads(line))
        except (ValueError, UnicodeError):
            partial += 1
    tid = next((e.get("thread_id") for e in events if e.get("type") == "thread.started"), thread)
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    messages = [{"phase": i.get("phase"), "text": i.get("text", "")} for i in items
                if i.get("type") == "agent_message"]
    usage = [e.get("usage") for e in events if e.get("type") == "turn.completed"]
    report = dict(start=start, end=end, duration_ms=elapsed, timeout=rc is None, exit=rc,
                  prompt_sha256=sha(prompt), input_bytes=len(prompt.encode()),
                  thread_hash=sha(tid) if tid else None, raw_sha256=sha((private / "events.jsonl").read_bytes()),
                  messages=messages, usage=usage, incomplete_lines=partial,
                  nonmessage_items=[i.get("type") for i in items if i.get("type") != "agent_message"],
                  errors=[e["type"] for e in events if e["type"] in ("error", "turn.failed")],
                  audit=audit(root, tid, previous+[prompt]))
    report["tools"] = []
    for item in items:
        if item["type"] != "command_execution":
            continue
        output = item.get("aggregated_output", "")
        modules = sorted((root / "work/rules").glob("*.md"))
        report["tools"].append(dict(
            command=item.get("command","").replace(str(root),"<isolated>"),
            exit=item.get("exit_code"), output_sha256=sha(output), output_chars=len(output),
            full=[m.stem for m in modules if m.read_text().strip() in output],
            partial=[m.stem for m in modules if m.read_text().strip() not in output and
                     any(line in output for line in m.read_text().splitlines() if len(line)>35)]))
    return tid, report
