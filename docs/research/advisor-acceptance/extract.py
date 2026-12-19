"""按固定提交重取可见原话。默认只读比对，--write 仅用于首次封存。"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = "ffc1d802ea47a19925dc85ecd2e623f9d6435e05"
RETEST = "54625a681cdd8e1d2cb378624cfbd7e492c63c39"
FRESH = "4f04b62d5e3650a2db3b3c777f30cd90bb5ee0d6"


def read(rev, path):
    return json.loads(subprocess.check_output(["git", "show", rev + ":" + path], cwd=HERE))


def dialogue(turns, inputs=None):
    result = []
    for i, t in enumerate(turns):
        prompt = inputs[i] if inputs is not None else t.get("input", t.get("user"))
        messages = t["agent_messages"] if "agent_messages" in t else t["messages"]
        assert prompt and messages[-1]["phase"] == "final_answer"
        assert all(m["phase"] in ("commentary", "final_answer") for m in messages)
        result.append({"轮": i+1, "业务输入": prompt, "可见回复": messages})
    return result


def review(batch, name):
    root = "docs/advisor-review/" + batch
    data = read(MAIN, f"docs/advisor-review/sessions/{batch}/{name}.json")
    prompts = read(MAIN, root + "/cases.json")[data["case"]][1]
    assert len(prompts) == len(data["turns"])
    return dialogue(data["turns"], prompts)


def save(name, rows):
    path = HERE / "blind" / (name + ".json")
    value = (json.dumps(rows, indent=2, ensure_ascii=False) + "\n").encode()
    if sys.argv[1:] == ["--write"]:
        with path.open("xb") as f:
            f.write(value)
    elif path.read_bytes() != value:
        raise ValueError(f"{path} 与固定来源不一致")
    print(name, len(rows))


def main():
    cases = read(MAIN, "docs/advisor-history/rc9/sessions.json")["cases"]
    proto = "docs/prototypes/"
    def refund(kind):
        case = next(c for c in cases if c["id"] == "HANDOFF-S1-FAIL-" + kind)
        return dialogue(case["turns"])

    def retest(number, n):
        path = proto + f"enterprise-discovery-rc16-retest/sessions/{number}.json"
        return dialogue(read(RETEST, path)["turns"][:n])

    def later(case, n):
        path = proto + f"enterprise-discovery-rc17-retest/sessions/{case}.json"
        return dialogue(read(MAIN, path)["turns"][:n])

    rows = {
        "M8": retest("15", 1),
        "Q2": refund("FIRST"),
        "U5": later("school-internal-project", 3),
        "H7": review("prototype", "refund-short-first-plain-1"),
        "B4": later("seat-gap-paste", 2),
        "W3": dialogue(read(FRESH, proto + "rc16-fresh/sessions/27.json")["turns"]),
        "C6": review("handoff", "print-new-1-first-plain-1"),
        "Y1": retest("11", 2),
        "T9": refund("FULL"),
        "N4": later("school-consent-paste", 2),
        "G2": retest("01", 1),
    }
    save("panel", rows)
    save("reserved", {"V5": review("comparison", "music-new-2")})


if __name__ == "__main__":
    main()
