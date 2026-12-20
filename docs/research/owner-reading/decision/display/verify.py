"""Compare the copied text, visible terminal rows, release order and archival source."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REV = "584ead96373769224aa9996d9a3c194d1ca4c75f"
SOURCE = "docs/prototypes/advisor-evidence-priority/sessions/P868-1.json"
SHA = "39b801a9a00a72cfd5bb86a3fd2814aa23de831e74b198a07ec440f2652ff04b"


def read(path):
    return json.loads(path.read_text())


def verify(folder, source):
    first, final = read(HERE / "messages.json")
    assert (first["phase"], final["phase"]) == ("commentary", "final_answer")
    old = next(r for r in read(HERE / "../../daily/ledger.json") if r["code"] == "P868")
    assert first["text"] == old["first"]
    assert final["text"].splitlines()[0] == old["final_first_line"]
    if source:
        raw = subprocess.check_output(["git", "show", REV + ":" + SOURCE], cwd=HERE)
        assert hashlib.sha256(raw).hexdigest() == SHA
        seq = json.loads(raw)["sequence"]
        assert [first, final] == [seq[0], seq[-1]]

    correction = final["text"].splitlines()[0].replace("**", "")
    for name in ("both", "only-final"):
        run = read(folder / name / "run.json")
        assert run["final_only"] == (name == "only-final")
        assert (run["width"], run["height"]) == (104, 44)
        assert run["prompt"] == "查看发奖答复" and run["model_label"] == "ccs-deepseek/deepseek-flash"
        events = run["events"]
        order = ["request", "before"]
        if name == "both":
            order += ["commentary.release", "first-delta", "commentary.done", "before-final", "copied"]
        order += ["final_answer.release", "final-delta", "final_answer.done",
                  "final-done", "response.completed", "complete"]
        if events[-1]["event"] == "warning":
            order.append("warning")
        assert [e["event"] for e in events] == order
        assert all(a["ms"] < b["ms"] for a, b in zip(events, events[1:]))
        assert events[0]["path"] == "/v1/responses"
        for stage in order:
            if stage in ("request", "copied") or "." in stage:
                continue
            rows = read(folder / name / (stage + ".json"))
            assert len(rows) == 44 and all(isinstance(r, str) for r in rows)
            text = "".join(r.strip().removeprefix("• ") for r in rows)
            early = name == "both" and stage != "before"
            late = order.index(stage) > order.index("final_answer.release")
            assert ("92%" in text) == early and (first["text"] in text) == early, stage
            assert ("88%" in text) == late and (correction in text) == late, stage
            if stage == "before-final":
                copied = next(e["text"] for e in events if e["event"] == "copied")
                assert copied in "\n".join(rows)
                assert "".join(r.strip() for r in copied.splitlines()).removeprefix("• ") == first["text"]
            if early and late:
                assert text.index(first["text"]) < text.index(correction)
        print(name, run["codex"], run["tmux"], "OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path, nargs="?", default=HERE / "screens")
    parser.add_argument("--source", action="store_true", help="also compare both full messages with Git")
    args = parser.parse_args()
    verify(args.folder, args.source)
