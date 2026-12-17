#!/usr/bin/env python3
"""离线校验回放事件、完整历史、无工具声明和每轮锁定顺序。"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import runner


class VerificationError(Exception):
    pass


def require(condition, code):
    if not condition:
        raise VerificationError(code)


def valid_model(value):
    return (isinstance(value, dict) and set(value) == {"name", "sha256"}
            and isinstance(value["name"], str) and bool(value["name"])
            and value["sha256"] == runner.digest(value["name"]))


def verify(path, anchor=None):
    path = Path(path)
    previous = "0" * 64
    phase = "session"
    history = []
    fixed_skill = None
    round_number = 0
    locked = None
    input_text = None
    request_event = None
    output_data = None
    configured_model = None
    actual_models = []
    reasoning = None
    complete = False
    with path.open(encoding="utf-8") as source:
        for sequence, line in enumerate(source, 1):
            try:
                event = json.loads(line)
                require(set(event) == {"seq", "previous", "time_ns", "kind", "data", "sha256"}, "event_fields")
                require(event["seq"] == sequence and event["previous"] == previous, "event_chain_order")
                unsigned = {k: v for k, v in event.items() if k != "sha256"}
                require(event["sha256"] == runner.digest(unsigned), "event_hash")
                require(isinstance(event["time_ns"], int) and event["time_ns"] > 0, "event_time")
                previous = event["sha256"]
                data = event["data"]
                kind = event["kind"]
                require(not complete, "event_after_complete")
                if phase == "session":
                    require(kind == "session" and data["version"] == runner.VERSION, "session_required")
                    require(data["policy"] == runner.POLICY, "tool_policy")
                    require(0 < data["timeout_seconds"] <= 600, "timeout_limit")
                    require(isinstance(data["fixed_skill"], str) and data["fixed_skill"].strip(), "skill_empty")
                    require(runner.digest(data["fixed_skill"]) == data["fixed_skill_sha256"], "skill_hash")
                    configured_model = data["provider"]["model"]
                    require(valid_model(configured_model), "default_model_identity")
                    require(data["provider"]["selection"] == "config.toml default; no model override", "model_selection")
                    fixed_skill = data["fixed_skill"]
                    history = []
                    locked = previous
                    phase = "input"
                elif phase == "input" and kind == "complete":
                    require(round_number > 0 and data == {"rounds": round_number, "last_lock": locked}, "completion")
                    complete = True
                elif phase == "input":
                    require(kind == "input", "next_input_requires_prior_lock")
                    round_number += 1
                    require(data["round"] == round_number and data["previous_lock"] == locked, "round_lock_dependency")
                    input_text = data["text"]
                    require(isinstance(input_text, str) and bool(input_text.strip()), "input_empty")
                    require(data["text_sha256"] == runner.digest(input_text), "input_hash")
                    phase = "request"
                elif phase == "request":
                    require(kind == "request" and data["round"] == round_number, "request_order")
                    body = data["body"]
                    expected_keys = {"model", "input", "tools", "tool_choice", "parallel_tool_calls", "store", "stream"}
                    require(set(body) in (expected_keys, expected_keys | {"reasoning"}), "request_fields")
                    require(body["tools"] == [] and body["tool_choice"] == "none"
                            and body["parallel_tool_calls"] is False, "tools_not_disabled")
                    require(body["store"] is False and body["stream"] is True, "transport_policy")
                    require(body["model"] == configured_model, "model_overridden")
                    require(body["input"] == history + [{"role": "user", "content": fixed_skill + "\n\n" + input_text if round_number == 1 else input_text}], "history_or_future_input")
                    require(data["body_sha256"] == runner.digest(body), "request_body_hash")
                    if round_number == 1:
                        reasoning = body.get("reasoning")
                    require(body.get("reasoning") == reasoning, "reasoning_settings_changed")
                    request_event = previous
                    phase = "output"
                elif phase == "output":
                    require(kind == "output" and data["round"] == round_number, "output_order")
                    require(data["request_event"] == request_event and data["status"] == "completed", "output_request_binding")
                    require(valid_model(data["actual_model"]), "actual_model_identity_missing")
                    require(runner.check_output(data["output"]) == data["text"], "output_text")
                    count = data["reasoning_count"]
                    require(type(count) is int and count >= 0, "reasoning_count")
                    require(type(data["reasoning_present"]) is bool and data["reasoning_present"] == (count > 0), "reasoning_presence")
                    hashes = data["reasoning_sha256"]
                    require(isinstance(hashes, list) and len(hashes) == count, "reasoning_hash_count")
                    for fingerprint in [data["raw_output_sha256"]] + hashes:
                        require(isinstance(fingerprint, str) and len(fingerprint) == 64
                                and all(c in "0123456789abcdef" for c in fingerprint), "raw_output_fingerprint")
                    if count == 0:
                        require(data["raw_output_sha256"] == data["output_sha256"], "raw_visible_hash")
                    require(runner.digest(data["output"]) == data["output_sha256"], "output_hash")
                    require(runner.digest(data["text"]) == data["text_sha256"], "output_text_hash")
                    output_data = data
                    phase = "lock"
                elif phase == "lock":
                    require(kind == "lock" and data["round"] == round_number, "lock_order")
                    for key in ("output_sha256", "text_sha256", "actual_model"):
                        require(data[key] == output_data[key], "lock_output_mismatch")
                    history += [{"role": "user", "content": fixed_skill + "\n\n" + input_text if round_number == 1 else input_text}] + output_data["output"]
                    actual_models.append(data["actual_model"])
                    locked = previous
                    phase = "input"
                else:
                    raise VerificationError("invalid_state")
            except VerificationError:
                raise
            except Exception:
                raise VerificationError("malformed_event") from None
    require(complete and phase == "input", "session_incomplete_or_failed")
    if anchor:
        require(previous == anchor, "external_anchor_mismatch")
    return {"verified": True, "rounds": round_number, "last_lock": locked,
            "final_event_sha256": previous, "configured_model": configured_model,
            "actual_models": actual_models,
            "model_route_differs": any(m != configured_model for m in actual_models),
            "scope": "client transcript, declared tool surface, history and durable lock order; provider internals unverified"}


class FakeClient:
    """仅用于离线测试。实跑入口不接受替代 client 参数。"""
    def __init__(self, output=None, failure=None):
        self.timeout = 600
        self.calls = []
        self.output = output
        self.failure = failure

    def call(self, body):
        self.calls.append(copy.deepcopy(body))
        if self.failure:
            raise self.failure
        return {"status": "completed", "model": "test-model", "id": "test-response",
                "output": self.output if self.output is not None else [
                    {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "OK"}]}]}


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="replay-self-test-")
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.provider = {"model": "test-model", "reasoning_effort": None,
                         "evidence": {"model": runner.model_ref("test-model"),
                                      "selection": "config.toml default; no model override"}}

    def completed(self, count=2):
        client = FakeClient()
        session = runner.Replay(self.base / "run", "TEST SKILL", self.provider, client)
        self.addCleanup(session.log.close)
        for _ in range(count):
            session.turn("TEST INPUT", session.lock)
        session.finish()
        return session, client

    def rewrite(self, mutate):
        session, _ = self.completed()
        events = [json.loads(x) for x in session.log.path.read_text().splitlines()]
        mutate(events)
        previous = "0" * 64
        for i, event in enumerate(events, 1):
            event["seq"] = i
            event["previous"] = previous
            event.pop("sha256", None)
            event["sha256"] = runner.digest(event)
            previous = event["sha256"]
        path = self.base / "changed.jsonl"
        path.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in events))
        return path

    def test_two_rounds(self):
        session, client = self.completed()
        self.assertEqual(verify(session.log.path)["rounds"], 2)
        self.assertEqual(client.calls[1]["input"][1]["role"], "assistant")
        self.assertEqual(client.calls[1]["tools"], [])
        self.assertNotIn("previous_response_id", client.calls[1])

    def test_lock_receipt_required_before_request(self):
        client = FakeClient()
        session = runner.Replay(self.base / "run", "TEST", self.provider, client)
        self.addCleanup(session.log.close)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", "wrong-lock")
        self.assertEqual(client.calls, [])

    def test_fsync_happens_before_receipt(self):
        session = runner.Replay(self.base / "run", "TEST", self.provider, FakeClient())
        self.addCleanup(session.log.close)
        with patch.object(runner.os, "fsync", side_effect=OSError("disk failed")):
            with self.assertRaises(OSError):
                session.turn("TEST", session.lock)
        self.assertEqual(len(session.client.calls), 0)

    def test_tool_call_rejected_and_session_poisoned(self):
        session = runner.Replay(self.base / "run", "TEST", self.provider,
                                FakeClient(output=[{"type": "function_call", "name": "shell"}]))
        self.addCleanup(session.log.close)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)
        self.assertTrue(session.failed)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)
        with self.assertRaises(VerificationError):
            verify(session.log.path)

    def test_missing_model_rejected(self):
        class NoModel(FakeClient):
            def call(self, body):
                result = super().call(body)
                result.pop("model")
                return result
        session = runner.Replay(self.base / "run", "TEST", self.provider, NoModel())
        self.addCleanup(session.log.close)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)

    def test_tools_in_rehashed_log_rejected(self):
        def mutate(events):
            data = events[2]["data"]
            data["body"]["tools"] = [{"type": "web_search"}]
            data["body_sha256"] = runner.digest(data["body"])
        with self.assertRaises(VerificationError):
            verify(self.rewrite(mutate))

    def test_future_input_rejected(self):
        def mutate(events):
            data = events[2]["data"]
            data["body"]["input"].append({"role": "user", "content": "FUTURE"})
            data["body_sha256"] = runner.digest(data["body"])
        with self.assertRaises(VerificationError):
            verify(self.rewrite(mutate))

    def test_missing_lock_rejected(self):
        with self.assertRaises(VerificationError):
            verify(self.rewrite(lambda events: events.pop(4)))

    def test_raw_tamper_rejected(self):
        session, _ = self.completed()
        path = self.base / "tampered.jsonl"
        path.write_text(session.log.path.read_text().replace("TEST SKILL", "TAMPERED"))
        with self.assertRaises(VerificationError):
            verify(path)

    def test_partial_log_rejected(self):
        session, _ = self.completed()
        path = self.base / "partial.jsonl"
        path.write_text("\n".join(session.log.path.read_text().splitlines()[:-1]) + "\n")
        with self.assertRaises(VerificationError):
            verify(path)

    def test_external_anchor(self):
        session, _ = self.completed()
        result = verify(session.log.path)
        self.assertTrue(verify(session.log.path, result["final_event_sha256"])["verified"])
        with self.assertRaises(VerificationError):
            verify(session.log.path, "0" * 64)

    def test_no_retry(self):
        client = FakeClient(failure=runner.ReplayError("provider_transport_failed_no_retry"))
        session = runner.Replay(self.base / "run", "TEST", self.provider, client)
        self.addCleanup(session.log.close)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)
        self.assertEqual(len(client.calls), 1)

    def test_skill_pasted_in_first_user_message(self):
        session, client = self.completed()
        self.assertEqual(client.calls[0]["input"], [{"role": "user", "content": "TEST SKILL\n\nTEST INPUT"}])
        self.assertEqual(client.calls[1]["input"][0], client.calls[0]["input"][0])
        self.assertEqual(client.calls[1]["input"][-1], {"role": "user", "content": "TEST INPUT"})
        self.assertFalse(any(item.get("role") in {"developer", "system"} for item in client.calls[1]["input"]))

    def test_finished_session_cannot_continue(self):
        session, client = self.completed()
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)
        self.assertEqual(len(client.calls), 2)

    def test_model_name_and_hash_recorded(self):
        session, _ = self.completed()
        result = verify(session.log.path)
        self.assertEqual(result["actual_models"][0], runner.model_ref("test-model"))
        self.assertIn("name", result["configured_model"])

    def test_timeout_limit(self):
        for timeout in (0, -1, 601, float("nan"), float("inf")):
            with self.assertRaises(runner.ReplayError):
                runner.ResponsesClient(self.provider, timeout)

    def test_wall_timeout(self):
        import time
        with self.assertRaisesRegex(runner.ReplayError, "wall_timeout"):
            with runner.wall_timeout(0.01):
                time.sleep(0.1)

    def test_client_403_has_no_retry_or_secret_error(self):
        import httpx
        provider = dict(self.provider, endpoint="https://provider.invalid/responses", headers={"Authorization": "Bearer DO-NOT-LOG"})
        client = runner.ResponsesClient(provider)
        self.addCleanup(client.close)
        calls = []
        def denied(request):
            calls.append(request)
            return httpx.Response(403, json={"error": "DO-NOT-LOG"})
        client.http.close()
        client.http = httpx.Client(transport=httpx.MockTransport(denied))
        session = runner.Replay(self.base / "run", "TEST", provider, client)
        self.addCleanup(session.log.close)
        with self.assertRaisesRegex(runner.ReplayError, "^provider_http_403$"):
            session.turn("TEST", session.lock)
        self.assertEqual(len(calls), 1)
        self.assertNotIn("DO-NOT-LOG", session.log.path.read_text())
        self.assertEqual(json.loads(session.log.path.read_text().splitlines()[-1])["kind"], "failure")

    def test_client_total_timeout_persists_failure(self):
        import httpx
        import time
        provider = dict(self.provider, endpoint="https://provider.invalid/responses", headers={})
        client = runner.ResponsesClient(provider, timeout=0.02)
        self.addCleanup(client.close)
        calls = []
        def delayed(request):
            calls.append(request)
            time.sleep(0.2)
            return httpx.Response(200, json={})
        client.http.close()
        client.http = httpx.Client(transport=httpx.MockTransport(delayed))
        session = runner.Replay(self.base / "run", "TEST", provider, client)
        self.addCleanup(session.log.close)
        with self.assertRaisesRegex(runner.ReplayError, "provider_wall_timeout_no_retry"):
            session.turn("TEST", session.lock)
        self.assertEqual(len(calls), 1)
        event = json.loads(session.log.path.read_text().splitlines()[-1])
        self.assertEqual(event["data"]["code"], "provider_wall_timeout_no_retry")

    def test_interactive_json_lines_interface(self):
        import argparse
        from collections import deque
        pending = deque([json.dumps({"skill": "TEST SKILL"}) + "\n"])
        receipts = []
        class Input:
            def readline(self):
                return pending.popleft() if pending else ""
        def receive(event):
            receipts.append(event)
            if event["event"] == "ready" or (event["event"] == "locked" and event["round"] < 3):
                pending.append(json.dumps({"input": "TEST INPUT", "previous_lock": event["lock_sha256"]}) + "\n")
            elif event["event"] == "locked":
                pending.append('{"finish":true}\n')
        client = FakeClient()
        client.close = lambda: None
        args = argparse.Namespace(out=str(self.base / "interactive"), codex_home=None, timeout=600)
        with patch.object(runner, "load_default_provider", return_value=self.provider), \
             patch.object(runner, "ResponsesClient", return_value=client), \
             patch.object(runner.sys, "stdin", Input()), patch.object(runner, "emit", side_effect=receive):
            self.assertEqual(runner.interactive(args), 0)
        self.assertEqual(len(client.calls), 3)
        self.assertEqual(receipts[-1]["event"], "complete")
        result = verify(self.base / "interactive" / "events.jsonl", receipts[-1]["final_event_sha256"])
        self.assertEqual(result["rounds"], 3)

    def test_reasoning_removed_from_log_receipt_and_continuation(self):
        raw = [{"type": "reasoning", "id": "private-reasoning-id", "summary": [],
                "content": [{"type": "reasoning_text", "text": "PRIVATE-REASONING-DO-NOT-PERSIST"}]}]
        raw += FakeClient().call({})["output"]
        client = FakeClient(output=raw)
        session = runner.Replay(self.base / "reasoning", "TEST", self.provider, client)
        self.addCleanup(session.log.close)
        receipt = session.turn("TEST", session.lock)
        session.turn("TEST AGAIN", session.lock)
        session.finish()
        self.assertNotIn("PRIVATE-REASONING", session.log.path.read_text())
        self.assertNotIn("private-reasoning-id", session.log.path.read_text())
        self.assertNotIn("PRIVATE-REASONING", json.dumps(receipt))
        self.assertNotIn("PRIVATE-REASONING", json.dumps(client.calls[1]))
        self.assertFalse(any(item.get("type") == "reasoning" for item in session.history))
        events = [json.loads(line) for line in session.log.path.read_text().splitlines()]
        output = next(event["data"] for event in events if event["kind"] == "output")
        self.assertEqual(output["raw_output_sha256"], runner.digest(raw))
        self.assertEqual(output["reasoning_count"], 1)
        self.assertTrue(output["reasoning_present"])
        self.assertEqual(output["reasoning_sha256"], [runner.digest(raw[0])])
        self.assertTrue(verify(session.log.path)["verified"])

    def test_reasoning_only_response_fails_without_persisting_body(self):
        client = FakeClient(output=[{"type": "reasoning", "content": "PRIVATE-REASONING"}])
        session = runner.Replay(self.base / "reasoning", "TEST", self.provider, client)
        self.addCleanup(session.log.close)
        with self.assertRaises(runner.ReplayError):
            session.turn("TEST", session.lock)
        self.assertNotIn("PRIVATE-REASONING", session.log.path.read_text())

    def test_existing_directory_refused(self):
        with self.assertRaises(FileExistsError):
            runner.Journal(self.base)

    def test_logs_private(self):
        session, _ = self.completed()
        self.assertEqual(session.log.path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(session.log.directory.stat().st_mode & 0o777, 0o700)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?")
    parser.add_argument("--anchor", help="外部保存的最终事件 SHA-256")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests)).wasSuccessful() else 1
    if not args.path:
        parser.error("需要 events.jsonl 路径或 --self-test")
    try:
        print(json.dumps(verify(args.path, args.anchor), ensure_ascii=False, indent=2))
        return 0
    except (VerificationError, OSError) as error:
        print(json.dumps({"verified": False, "code": str(error) if isinstance(error, VerificationError) else "cannot_read_log"}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
