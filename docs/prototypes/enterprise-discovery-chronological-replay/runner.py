#!/usr/bin/env python3
"""逐轮、无工具的默认 provider Responses API 执行器。Python 3.11 + httpx。"""
from __future__ import annotations

import argparse
import copy
from contextlib import contextmanager
import hashlib
import json
import os
import math
import signal
from pathlib import Path
import sys
import time
import tomllib
import uuid

VERSION = 3
POLICY = {
    "transport": "responses-http",
    "tools": [],
    "tool_choice": "none",
    "parallel_tool_calls": False,
    "local_tool_dispatch": False,
    "automatic_retry": False,
    "provider_state": "store=false; visible conversation history supplied each round",
    "reasoning": "hash in memory, omit entire items from logs and continuation",
}
MAX_RESPONSE_BYTES = 32 * 1024 * 1024


class ReplayError(Exception):
    pass


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def model_ref(name):
    if not isinstance(name, str) or not name:
        raise ReplayError("model_identity_missing")
    return {"name": name, "sha256": digest(name)}


@contextmanager
def wall_timeout(seconds):
    """CLI 每轮绝对时限，涵盖连接、响应和解析。仅支持 POSIX 主线程。"""
    def expired(signum, frame):
        raise ReplayError("provider_wall_timeout_no_retry")
    try:
        previous_handler = signal.signal(signal.SIGALRM, expired)
    except (AttributeError, ValueError):
        raise ReplayError("wall_timeout_requires_posix_main_thread") from None
    previous_timer = signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)
        if previous_timer[0] or previous_timer[1]:
            signal.setitimer(signal.ITIMER_REAL, *previous_timer)


class Journal:
    """单写者追加日志。每个事件 fsync 后才允许继续。"""
    def __init__(self, directory):
        self.directory = Path(directory).absolute()
        self.directory.mkdir(mode=0o700, parents=True, exist_ok=False)
        self.path = self.directory / "events.jsonl"
        self.file = open(self.path, "x", encoding="utf-8", opener=lambda p, f: os.open(p, f, 0o600))
        self.seq = 0
        self.previous = "0" * 64

    def add(self, kind, **data):
        self.seq += 1
        event = {"seq": self.seq, "previous": self.previous, "time_ns": time.time_ns(),
                 "kind": kind, "data": data}
        event["sha256"] = digest(event)
        self.file.write(canonical(event).decode("utf-8") + "\n")
        self.file.flush()
        os.fsync(self.file.fileno())
        self.previous = event["sha256"]
        return event["sha256"]

    def close(self):
        self.file.close()


def load_default_provider(home=None):
    """仅读取默认选择及认证。禁止打印配置值或把配置复制到记录目录。"""
    from urllib.parse import urlsplit, urlunsplit
    home = Path(home or os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    config = tomllib.loads((home / "config.toml").read_text(encoding="utf-8"))
    # Session-only app overrides are deliberately not guessed.
    if not config.get("model"):
        raise ReplayError("default_model_missing_in_config")
    provider_id = config.get("model_provider", "openai")
    provider = config.get("model_providers", {}).get(provider_id, {})
    if provider.get("wire_api", "responses") != "responses":
        raise ReplayError("default_provider_is_not_responses")
    base = provider.get("base_url")
    if not base:
        raise ReplayError("explicit_default_provider_base_url_required")
    url = urlsplit(base)
    is_loopback = url.hostname in {"localhost", "127.0.0.1", "::1"}
    if (url.scheme != "https" and not (url.scheme == "http" and is_loopback)) or not url.hostname or url.username or url.password or url.fragment:
        raise ReplayError("unsupported_provider_url")
    endpoint = urlunsplit((url.scheme, url.netloc, url.path.rstrip("/") + "/responses", url.query, ""))
    credential = provider.get("experimental_bearer_token")
    if not credential and provider.get("env_key"):
        credential = os.environ.get(provider["env_key"])
    # API-key file authentication is reusable. ChatGPT refresh/keychain flows fail closed.
    if not credential and provider.get("requires_openai_auth"):
        auth_file = home / "auth.json"
        if auth_file.is_file():
            credential = json.loads(auth_file.read_text()).get("OPENAI_API_KEY")
    if not credential:
        raise ReplayError("reusable_bearer_unavailable")
    headers = dict(provider.get("http_headers", {}))
    for name, env_name in provider.get("env_http_headers", {}).items():
        if env_name not in os.environ:
            raise ReplayError("required_header_environment_missing")
        headers[name] = os.environ[env_name]
    headers["Authorization"] = "Bearer " + credential
    headers["Content-Type"] = "application/json"
    return {"endpoint": endpoint, "headers": headers, "model": config["model"],
            "reasoning_effort": config.get("model_reasoning_effort"),
            "evidence": {"selection": "config.toml default; no model override",
                         "model": model_ref(config["model"]),
                         "config_field_names": sorted(config.keys()),
                         "provider_field_names": sorted(provider.keys()),
                         "authentication": "reused in memory; not recorded"}}


def check_output(output):
    if not isinstance(output, list) or not output:
        raise ReplayError("response_output_missing")
    messages = []
    for item in output:
        if item.get("type") != "message" or item.get("role") != "assistant":
            raise ReplayError("unexpected_response_item_or_tool_call")
        for part in item.get("content", []):
            if part.get("type") == "output_text" and isinstance(part.get("text"), str):
                messages.append(part["text"])
            elif part.get("type") == "refusal" and isinstance(part.get("refusal"), str):
                messages.append(part["refusal"])
            else:
                raise ReplayError("unexpected_response_content")
    if not messages:
        raise ReplayError("assistant_text_missing")
    return "\n".join(messages)


def visible_output(raw_output):
    """原始推理只在内存中取指纹，整项排除出记录和续聊。"""
    if not isinstance(raw_output, list):
        raise ReplayError("response_output_missing")
    raw_hash = digest(raw_output)
    reasoning = [item for item in raw_output if isinstance(item, dict) and item.get("type") == "reasoning"]
    filtered = [item for item in raw_output if not (isinstance(item, dict) and item.get("type") == "reasoning")]
    metadata = {"raw_output_sha256": raw_hash, "reasoning_present": bool(reasoning),
                "reasoning_count": len(reasoning), "reasoning_sha256": [digest(item) for item in reasoning]}
    return filtered, metadata


def normalize_request(body):
    recorded = copy.deepcopy(body)
    recorded["model"] = model_ref(body["model"])
    return recorded


class ResponsesClient:
    def __init__(self, provider, timeout=600):
        import httpx
        if not math.isfinite(timeout) or not 0 < timeout <= 600:
            raise ReplayError("timeout_must_be_positive_and_at_most_600")
        self.timeout = timeout
        self.provider = provider
        self.http = httpx.Client(timeout=timeout, trust_env=False, follow_redirects=False)

    def call(self, body):
        with wall_timeout(self.timeout):
            return self._call(body)

    def _call(self, body):
        if body.get("tools") != [] or body.get("tool_choice") != "none":
            raise ReplayError("tools_not_disabled")
        try:
            with self.http.stream("POST", self.provider["endpoint"], headers=self.provider["headers"],
                                  json=body) as response:
                if response.status_code != 200:
                    # Never echo errors, headers, URL, or credential-bearing config.
                    raise ReplayError("provider_http_" + str(response.status_code))
                raw = bytearray()
                for chunk in response.iter_bytes():
                    raw.extend(chunk)
                    if len(raw) > MAX_RESPONSE_BYTES:
                        raise ReplayError("response_too_large")
        except ReplayError:
            raise
        except Exception:
            raise ReplayError("provider_transport_failed_no_retry") from None
        try:
            if raw.lstrip().startswith(b"data:") or raw.lstrip().startswith(b"event:"):
                result = None
                for block in bytes(raw).replace(b"\r\n", b"\n").split(b"\n\n"):
                    data = b"\n".join(line[5:].lstrip() for line in block.splitlines() if line.startswith(b"data:"))
                    if not data or data == b"[DONE]":
                        continue
                    event = json.loads(data)
                    if event.get("type") == "response.completed":
                        if result is not None:
                            raise ReplayError("multiple_completed_responses")
                        result = event["response"]
                    if event.get("type") in {"error", "response.failed", "response.incomplete"}:
                        raise ReplayError("provider_stream_failed")
                if result is None:
                    raise ReplayError("completed_response_missing")
                return result
            return json.loads(raw)
        except (KeyError, ValueError, TypeError):
            raise ReplayError("invalid_provider_response") from None

    def close(self):
        self.http.close()


class Replay:
    def __init__(self, out, skill, provider, client):
        if not isinstance(skill, str) or not skill.strip():
            raise ReplayError("fixed_skill_text_required")
        self.log = Journal(out)
        self.client = client
        self.provider = provider
        self.skill = skill
        self.history = []
        self.round = 0
        self.failed = False
        self.finished = False
        self.lock = self.log.add("session", version=VERSION, session_id=str(uuid.uuid4()),
                                 policy=POLICY, provider=provider["evidence"], fixed_skill=skill,
                                 timeout_seconds=client.timeout,
                                 fixed_skill_sha256=digest(skill))

    def turn(self, text, previous_lock):
        if self.failed or self.finished:
            raise ReplayError("session_already_closed")
        if previous_lock != self.lock:
            raise ReplayError("previous_lock_mismatch")
        if not isinstance(text, str) or not text.strip():
            raise ReplayError("nonempty_round_input_required")
        self.round += 1
        user = {"role": "user", "content": self.skill + "\n\n" + text if self.round == 1 else text}
        body = {"model": self.provider["model"], "input": self.history + [user],
                "tools": [], "tool_choice": "none", "parallel_tool_calls": False,
                "store": False, "stream": True}
        if self.provider.get("reasoning_effort"):
            body["reasoning"] = {"effort": self.provider["reasoning_effort"]}
        recorded = normalize_request(body)
        self.log.add("input", round=self.round, previous_lock=previous_lock, text=text,
                     text_sha256=digest(text))
        request_hash = self.log.add("request", round=self.round, body=recorded,
                                    body_sha256=digest(recorded))
        try:
            result = self.client.call(body)
            if result.get("status") != "completed" or result.get("error") or result.get("incomplete_details"):
                raise ReplayError("response_not_completed")
            output, raw_metadata = visible_output(result.get("output"))
            answer = check_output(output)
            actual_model = model_ref(result.get("model"))
            # Only visible assistant messages are persisted or used for continuation.
            response_data = {"round": self.round, "request_event": request_hash,
                             "response_id": result.get("id"), "status": result["status"],
                             "actual_model": actual_model, "output": output,
                             "output_sha256": digest(output), **raw_metadata, "text": answer,
                             "text_sha256": digest(answer), "usage": result.get("usage")}
            self.log.add("output", **response_data)
            self.lock = self.log.add("lock", round=self.round, output_sha256=digest(output),
                                     text_sha256=digest(answer), actual_model=actual_model)
            self.history += [user] + output
            # The caller receives a receipt only after both output and lock have been fsynced.
            return {"event": "locked", "round": self.round, "text": answer,
                    "lock_sha256": self.lock, "output_sha256": digest(output),
                    "actual_model": actual_model}
        except Exception as error:
            self.failed = True
            code = str(error) if isinstance(error, ReplayError) else "internal_failure"
            self.log.add("failure", round=self.round, code=code)
            raise ReplayError(code) from None

    def finish(self):
        if self.failed or self.finished or not self.round:
            raise ReplayError("cannot_finish_failed_or_empty_session")
        final_hash = self.log.add("complete", rounds=self.round, last_lock=self.lock)
        self.finished = True
        return final_hash


def emit(value):
    print(json.dumps(value, ensure_ascii=False), flush=True)


def interactive(args):
    # Do not pre-read a multi-round fixture. Each readline occurs after the prior durable lock.
    provider = load_default_provider(args.codex_home)
    client = ResponsesClient(provider, args.timeout)
    replay = None
    try:
        emit({"event": "awaiting_init", "input": {"skill": "paste the complete fixed package"}})
        first = json.loads(sys.stdin.readline())
        if set(first) != {"skill"}:
            raise ReplayError("first_line_must_contain_only_skill")
        replay = Replay(args.out, first["skill"], provider, client)
        emit({"event": "ready", "lock_sha256": replay.lock, "default_model": provider["evidence"]["model"]})
        while True:
            line = sys.stdin.readline()
            if not line:
                raise ReplayError("unexpected_eof_session_incomplete")
            command = json.loads(line)
            if command == {"finish": True}:
                final_hash = replay.finish()
                emit({"event": "complete", "rounds": replay.round, "path": str(replay.log.path),
                      "final_event_sha256": final_hash})
                return 0
            if set(command) != {"input", "previous_lock"}:
                raise ReplayError("round_requires_input_and_previous_lock_only")
            emit(replay.turn(command["input"], command["previous_lock"]))
    finally:
        if replay:
            replay.log.close()
        client.close()


def probe(args):
    provider = load_default_provider(args.codex_home)
    client = ResponsesClient(provider, args.timeout)
    replay = Replay(args.out, "只按用户指令回复纯文本。", provider, client)
    try:
        one = replay.turn("请只输出 OK", replay.lock)
        emit(one)
        if one["text"].strip() != "OK":
            raise ReplayError("probe_expected_OK")
        two = replay.turn("上一轮你输出了什么？请原样重复，只输出该内容。", replay.lock)
        emit(two)
        if two["text"].strip() != "OK":
            raise ReplayError("probe_context_check_failed")
        replay.finish()
        emit({"event": "probe_complete", "path": str(replay.log.path)})
    finally:
        replay.log.close()
        client.close()
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["interactive", "probe"])
    parser.add_argument("--out", required=True, help="新建本地记录目录，必须尚不存在")
    parser.add_argument("--codex-home", help="默认读取现有 CODEX_HOME，仅取默认 provider 与认证")
    parser.add_argument("--timeout", type=float, default=600, help="每轮绝对时限，单位秒，0 < timeout <= 600")
    args = parser.parse_args()
    try:
        return probe(args) if args.mode == "probe" else interactive(args)
    except (ReplayError, FileExistsError) as error:
        emit({"event": "failed", "code": str(error) if isinstance(error, ReplayError) else "output_directory_exists"})
        return 1
    except Exception:
        emit({"event": "failed", "code": "invalid_input_or_local_environment"})
        return 1


if __name__ == "__main__":
    sys.exit(main())
