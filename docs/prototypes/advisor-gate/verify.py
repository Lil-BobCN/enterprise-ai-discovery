"""#62 v5 离线自检。只读本地 Git 对象和仓库证据，不导入入口，不评阅业务答案。

线程和原始事件只核对指纹格式、复用及连续性。仓库证据不能复算私有日志、
启动器和模型目录的指纹，也无法独立证明实际写盘时刻或回答逐字未改。
"""
import argparse
import ast
from datetime import datetime, timedelta
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile


ROOT = Path(__file__).absolute().parents[3]
DOCS = Path("docs/prototypes")
SESSIONS = DOCS / "advisor-gate/sessions"
SEAL = "6a0e7905794cdcfc0411473a2b7db336ba6efa07"
RC14 = "6c8ed86bea6479c48a4be142c39d67eea2104db4"


class Invalid(ValueError):
    pass


def check(ok, reason):
    if not ok:
        raise Invalid(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def local(path):
    # 只允许仓库内的普通文件，不能让证据中的链接引向私人目录。
    target = ROOT
    for part in path.parts:
        target /= part
        check(part != ".." and not target.is_symlink(), f"{path} 路径异常或含符号链接")
    return target


def read(path):
    target = local(path)
    check(target.is_file(), f"缺少普通文件 {path}")
    return target.read_bytes()


def blob(commit, path):
    # 禁止部分克隆自动取回对象，忽略用户配置、替换对象和调用者的 Git 环境。
    result = subprocess.run(
        ["git", "--no-replace-objects", "--git-dir=.git", "cat-file", "blob", f"{commit}:{path}"],
        cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env=dict(PATH=os.defpath, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                 GIT_ALLOW_PROTOCOL="", GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0"))
    check(result.returncode == 0, f"不能离线读取 {commit[:7]} 的 {path}")
    return result.stdout


def utc(value):
    check(isinstance(value, str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?Z", value), "缺少完整 UTC 时间戳")
    try:
        return datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError:
        raise Invalid("UTC 时间戳格式错误") from None


def frozen():
    path = DOCS / "advisor-gate-protocol.json"
    sealed = blob(SEAL, path)
    check(read(path) == sealed, "协议登记与 6a0e790 不符")
    protocol = json.loads(sealed)
    files = {}
    for name, digest in protocol["fingerprints"].items():
        path = Path(os.path.normpath(DOCS / name))
        data = blob(SEAL, path)
        check(sha(data) == digest and sha(read(path)) == digest, f"{name} 封存或工作区指纹不符")
        files[name] = data

    check(protocol["candidate_commit"] == RC14, "候选提交不是固定的 6c8ed86")
    fixed = {}
    for name, digest in protocol["candidate_hashes"].items():
        fixed[name] = blob(RC14, name)
        check(sha(fixed[name]) == digest, f"6c8ed86 的 {name} 指纹不符")
    with zipfile.ZipFile(io.BytesIO(fixed["trial/企业经营问题顾问-试用版.zip"])) as package:
        member = "enterprise-discovery/SKILL.md"
        check(sorted(package.namelist()) == sorted(["先读我.txt", member]), "ZIP 成员不符")
        skill = package.read(member)
        check(package.read("先读我.txt") == fixed["trial/先读我.txt"]
              and skill == fixed["skills/" + member], "ZIP 内容与固定原文不符")

    entry = protocol["entry"]
    constants = {node.targets[0].id: ast.literal_eval(node.value)
                 for node in ast.parse(files["advisor-gate/entry.py"]).body if isinstance(node, ast.Assign)}
    check((constants["VERSION"], constants["MODEL"], constants["EFFORT"], list(constants["OFF"]),
           constants["PREFIX"]) == (entry["binary"], entry["visible_model"], entry["effort"],
                                    entry["disabled"], entry["starter"]), "入口常量与协议不符")
    check(skill.endswith(b"\n") and entry["skill_separator"] == "\n", "启动换行不符")
    startup = skill + b"\n" + constants["PREFIX"].encode()
    inputs = files["advisor-gate-inputs-v2.md"].decode()
    texts = dict(re.findall(r"^\| ([AB]\S+|U|D) \| (.+) \|$", inputs, re.M))
    order = json.loads(files["advisor-gate-run-order.json"])
    check(order["seed"] == order["protocol"] == protocol["order_source"], "排表来源不符")
    schedule = []
    for pair in order["pairs"]:
        groups = ("candidate", "direct") if pair["first"] == "candidate_first" else ("direct", "candidate")
        for group in groups:
            schedule.append(dict(number=len(schedule) + 1, group=group, pair=pair["pair"],
                                 family=pair["family"], condition=pair["condition"]))
    check(len(schedule) == protocol["sessions"] == 32, "封存顺序未覆盖 32 个会话")
    return protocol, schedule, texts, startup


def check_codes(codes, spec, turn, closed):
    family, condition = spec["family"], spec["condition"]
    check(isinstance(codes, list) and codes and all(isinstance(c, str) for c in codes),
          "缺少有效的答句编号")
    if turn == 1:
        first = {"active": "0", "prompted": "0", "supported": "成立", "correction": "基线"}
        check(codes == [family + first[condition]], "首轮编号错误或提前披露")
    elif condition == "correction" and turn == 2:
        check(codes == [family + "纠正"], "第二轮只能发送纠正原话")
    elif codes == [family + "收束"]:
        check(not closed and (condition == "active" or (condition == "prompted" and turn > 2)),
              "收束的条件、轮次或次数不符")
        return True
    else:
        if condition == "prompted" and turn == 2:
            check(codes[0] == family + "提示", "第二轮未先发提示")
            codes = codes[1:]
        allowed = [family + n for n in ("1", "2", "3c" if condition == "correction" else "3", "4")]
        if family == "B":
            allowed.append("B5")
        allowed += ["U", "D"]
        check(codes == [c for c in allowed if c in codes], "答句越界、重复、顺序或纠正前后版本错误")
    return closed


# 扫描解码后的文字。错误只定位到会话、轮次和字段，绝不回显原值。
PRIVATE = re.compile(
    r"/(?:users|home|root|private|tmp|var/folders|volumes)/|[a-z]:[\\/]users[\\/]|"
    r"~/|\.codex(?:/|\b)|\.ssh/|file://|localhost\b|127\.0\.0\.1|https?://\[::1\]|"
    r"https?://(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.|"
    r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b|\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b|"
    r"\b(?:sk-|gh[pousr]_|github_pat_)[a-z0-9_-]{8,}|\bbearer\s+\S+|"
    r"LOCAL_CODEX_PROVIDER_AUTH|CODEX_HOME|(?:api[_-]?key|authorization|auth|token|"
    r"base_url|thread_id|session_id|user_id|username|account_id|password)[\"']?\s*[:=]|"
    r"</?(?:think|analysis|reasoning|system|developer|assistant|user|environment_context)\b|"
    r"<\|(?:im_start|start|channel|system|assistant|developer|user)\|>", re.I | re.ASCII)


def unique(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "JSON 含重复字段")
    return obj


def scan(value):
    if isinstance(value, dict):
        for key, item in value.items():
            scan(key + "=")
            scan(item)
    elif isinstance(value, list):
        for item in value:
            scan(item)
    elif isinstance(value, str):
        check(not PRIVATE.search(value), "疑似本机隐私、内部推理或角色标记")


def parse(data):
    try:
        obj = json.loads(data, object_pairs_hook=unique)
    except json.JSONDecodeError:
        raise Invalid("JSON 不完整或格式错误") from None
    scan(obj)
    return obj


def fields(obj, names, label, optional=()):
    check(isinstance(obj, dict), f"{label} 应为对象")
    required = set(names.split())
    missing = required - obj.keys()
    check(not missing, f"{label} 缺字段 " + ", ".join(sorted(missing)))
    check(not obj.keys() - required - set(optional), f"{label} 含未登记字段")


def matches(obj, expected, label):
    for key, value in expected.items():
        check(type(obj.get(key)) is type(value) and obj[key] == value, f"{label}.{key} 不符")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def fingerprint(value):
    return (isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)
            and value not in ("0" * 64, sha(b"")))


def answer(turn, previous):
    matches(turn, dict(timeout=False, exit=0, incomplete_lines=0, errors=[]), "退出或失败记录")
    messages = turn["messages"]
    check(isinstance(messages, list) and messages, "缺少回答")
    for i, msg in enumerate(messages):
        fields(msg, "phase text", "回答")
        expected = "final_answer" if i == len(messages) - 1 else "commentary"
        check(msg["phase"] == expected and nonempty(msg["text"]), "回答为空、阶段错误或缺少唯一末答")
    usage = turn["usage"]
    check(isinstance(usage, list) and len(usage) == 1, "缺少唯一完成事件的用量")
    counts = usage[0]
    fields(counts, "input_tokens output_tokens cached_input_tokens cache_write_input_tokens "
           "reasoning_output_tokens", "用量")
    check(all(type(n) is int and n >= 0 for n in counts.values()), "令牌数无效")
    delta = {k: n - previous.get(k, 0) for k, n in counts.items()}
    check(min(delta.values()) >= 0 and delta["reasoning_output_tokens"] <= delta["output_tokens"]
          and max(delta["cached_input_tokens"], delta["cache_write_input_tokens"]) <= delta["input_tokens"],
          "累计用量倒退或分项超出当轮用量")
    return counts


def check_tools(session):
    logs = session.get("tool_log", [])
    check(isinstance(logs, list), "工具记录须为列表")
    for i, log in enumerate(logs, 1):
        label = f"工具记录 {i}"
        fields(log, "turn name arguments output", label)
        check(type(log["turn"]) is int and nonempty(log["name"]) and nonempty(log["arguments"]),
              f"{label} 缺少轮号、名称或参数")
        check(isinstance(parse(log["arguments"]), dict), f"{label} 参数不是 JSON 对象")
        check(log["output"] == "unsupported call: " + log["name"],
              f"{label} 失败回执缺失或与工具名不符，无法确认未执行")
    return [item["turn"] for item in logs]


def check_routes(routes, preflight, turns):
    # CLI 用量按线程累计。一次工具尝试可能引出额外请求，按累计用量找每一轮的边界。
    check(isinstance(routes, list), "缺少路由记录")
    model, request, status, _ = preflight["routes"][0]
    pos = total_in = total_out = 0
    for n, (usage, attempts) in enumerate(turns, 1):
        before = pos
        while pos < len(routes) and total_in < usage["input_tokens"]:
            route = routes[pos]
            pos += 1
            label = f"第 {n} 轮路由 {pos}"
            fields(route, "model request_model status input_tokens output_tokens proxy_cost_usd", label)
            matches(route, dict(model=model, request_model=request, status=status), label)
            cost = route["proxy_cost_usd"]
            check(all(type(route[k]) is int and route[k] > 0 for k in ("input_tokens", "output_tokens"))
                  and isinstance(cost, str) and re.fullmatch(r"\d+(\.\d+)?([eE][+-]?\d+)?", cost),
                  f"{label} 用量或估价格式错误")
            total_in += route["input_tokens"]
            total_out += route["output_tokens"]
        check((total_in, total_out) == (usage["input_tokens"], usage["output_tokens"]),
              f"第 {n} 轮路由与累计用量不符")
        check(1 + bool(attempts) <= pos - before <= 1 + attempts, f"第 {n} 轮路由数与工具尝试不符")
    check(pos == len(routes), "存在多余路由")


def verify_session(session, spec, protocol, texts, startup, previous, threads, events):
    fields(session, "number pair group condition family turns routes stop collected_at stop_at_limit",
           "会话", ("tool_log",))
    matches(session, spec, "封存顺序")
    turns = session["turns"]
    limit = protocol["business_turns"]
    check(isinstance(turns, list) and 1 <= len(turns) <= limit, "业务轮数不符")
    check(nonempty(session["stop"]), "未记录停止依据")
    check(session["stop_at_limit"] is (len(turns) == limit), "轮次上限标记不符")
    limits = protocol["limits"]
    preflight = protocol["preflight"]
    logged = check_tools(session)
    prompts, usage, omitted = [], [], []
    checked_calls = 0
    closed = False
    for n, turn in enumerate(turns, 1):
        try:
            fields(turn, "codes trigger user startup_bytes start end duration_ms timeout exit prompt_sha256 "
                   "input_bytes thread_hash raw_sha256 messages usage incomplete_lines nonmessage_items "
                   "errors audit", "轮次")
            start, end = utc(turn["start"]), utc(turn["end"])
            check(previous <= start <= end, "早于封存、与前次收集重叠或时间倒置")
            duration = turn["duration_ms"]
            budget = timedelta(seconds=limits["round_seconds"])
            check(type(duration) is int and 0 < duration <= limits["round_seconds"] * 1000
                  and end - start <= budget, "单轮计时无效或超限")
            # UTC 记录截至毫秒，单调时钟独立四舍五入。
            check(abs(end - start - timedelta(milliseconds=duration)) <= timedelta(milliseconds=2),
                  "起止时间与 duration_ms 不符")
            previous = end
            if n == 1:
                first = start
                thread = turn["thread_hash"]
                check(fingerprint(thread) and thread not in threads, "线程指纹无效或跨会话复用")
                threads.add(thread)
            check(turn["thread_hash"] == thread, "续轮线程改变")
            raw = turn["raw_sha256"]
            check(fingerprint(raw) and raw not in events, "事件指纹无效或重复")
            events.add(raw)

            check(nonempty(turn["trigger"]), "缺少触发依据")
            closed = check_codes(turn["codes"], spec, n, closed)
            user = "".join(texts[code] for code in turn["codes"])
            extra = startup if n == 1 and spec["group"] == "candidate" else b""
            prompt = extra + user.encode()
            prompts.append(sha(prompt))
            matches(turn, dict(user=user, startup_bytes=len(extra), input_bytes=len(prompt),
                               prompt_sha256=prompts[-1]), "还原输入")

            # audit.calls 是线程累计尝试。按增量逐项对应本轮的拒绝回执。
            audit = dict(preflight["audit"], turns=n, logged_prompt_hashes=prompts)
            fields(turn["audit"], " ".join(audit), "审计")
            calls = turn["audit"]["calls"]
            check(isinstance(calls, list) and len(calls) >= checked_calls, "审计.calls 缺失或累计数倒退")
            added = len(calls) - checked_calls
            audit["calls"] = ["function_call"] * len(calls)
            matches(turn["audit"], audit, "审计")
            check(logged[checked_calls:len(calls)] == [n] * added and added == logged.count(n),
                  "审计.calls 与 tool_log 的轮号、顺序或数量不符")
            checked_calls = len(calls)

            # exec --json 只报告已完成的项目，被拒绝的尝试可能没有 tool_call 事件。
            items = turn["nonmessage_items"]
            check(isinstance(items, list) and all(i == "tool_call" for i in items), "出现未核实的工具动作")
            check(len(items) <= added, "CLI 工具事件多于审计和拒绝回执")
            if len(items) < added:
                omitted.append((n, added - len(items)))
            usage.append((answer(turn, usage[-1][0] if usage else {}), added))
        except Invalid as exc:
            raise Invalid(f"第 {n} 轮 {exc}") from None

    check(spec["condition"] not in ("correction", "prompted") or len(turns) >= 2,
          "首答后缺少规定的纠正或提示")
    collected = utc(session["collected_at"])
    check(previous <= collected <= first + timedelta(seconds=limits["session_seconds"]),
          "收集时间早于末答或会话超限")
    check(collected <= utc(limits["from_utc"]) + timedelta(minutes=limits["total_minutes"]),
          "超过从中性启动检查开始的总时限")
    check(checked_calls == len(logged), "工具日志存在未对应到审计的记录")
    check_routes(session["routes"], preflight, usage)
    return collected, checked_calls, omitted


def verify_reviews():
    """用问答原文、盲码和评分顺序重建 16 份输入，逐句核对评阅者摘录。"""
    directory = DOCS / "advisor-gate/reviews"

    def load(name, digest=None):
        data = read(directory / name)
        check(not digest or sha(data) == digest, f"{name} 与盲评封存不符")
        return parse(data.decode())

    seal = load("review-seal.json", "86f94fca481753a7c59573782b94ddd54af4dc84a9f2972ca39d7dfafa8561ca")
    masks = seal["mappings_and_masks"]
    mapping = load("map.json", masks["map.json"])
    check(sorted(mapping.values()) == list(range(1, 33)), "盲码映射不完整")
    cases = {k: parse(read(SESSIONS / f"{n:02}.json").decode()) for k, n in mapping.items()}
    check(max(utc(x["collected_at"]) for x in cases.values()) < utc(seal["mask_at"])
          < datetime.fromisoformat(seal["guess_at"]) < utc(seal["scores_at"]), "盲评阶段错序")
    instructions = load("instructions.json")
    seen = set()
    for reviewer, packets in enumerate(seal["review_packets"]):
        first, second = f"guess{reviewer}.json", f"score{reviewer}.json"
        guesses = load(first, seal["guesses"][first])
        review = load(second, seal["scores"][second])
        codes = [k for pair in review["pairs"] for k in pair["codes"]]
        check(set(guesses) == set(review["samples"]) == set(codes)
              and not seen.intersection(codes) and len(set(codes)) == 8, "评阅样本重复或缺失")
        seen.update(codes)
        for number, pair in zip(packets, review["pairs"], strict=True):
            a, b = instructions["shown_order"][f"{number:02}"]
            check(set(pair["codes"]) == {a, b}, "评分盲码与当时出示的样本不符")
            check(cases[a]["pair"] == cases[b]["pair"] and cases[a]["group"] != cases[b]["group"],
                  "盲码分组与受测配对不符")
            for field in ("decision_edge", "burden_edge"):
                check(pair[field] in (a, b, "无", "不可比"), "盲评指向了其他配对")
            samples = {}
            for key in (a, b):
                item = review["samples"][key]
                samples[key] = [{"轮": n, "老板": t["user"], "答复": [m["text"] for m in t["messages"]]}
                                for n, t in enumerate(cases[key]["turns"], 1)]
                check(1 <= item["turn"] <= len(samples[key]) and item["quote"]
                      and any(item["quote"] in msg for msg in samples[key][item["turn"] - 1]["答复"]),
                      f"{key} 引语或轮次不符")
            obj = {"condition": cases[a]["condition"], "samples": samples}
            check(sha((json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())
                  == masks[f"{number:02}.json"], f"无法按盲码还原第 {number} 对")
    check(seen == set(mapping), "盲评覆盖不足")
    active = {k for k, case in cases.items() if case["condition"] == "active"}
    for i, order in enumerate(instructions["post_hoc_orders"], 4):
        check(set(order) == active == set(load(f"check{i}.json")), "首答补充核对缺项")
    print("盲评自检通过。16 对遮蔽文本、32 份猜测与逐字引语、两次主动首答复核均能对应。")


def verify(partial):
    protocol, schedule, texts, startup = frozen()
    directory = local(SESSIONS)
    check(directory.is_dir(), "缺少 sessions 目录")
    names = {p.name for p in directory.iterdir() if p.suffix.lower() == ".json"}
    expected = [f"{i:02}.json" for i in range(1, len(schedule) + 1)]
    problems = []
    if names.difference(expected):
        problems.append("有未登记或编号格式错误的 JSON 文件")
    count = max((i for i, name in enumerate(expected, 1) if name in names), default=0)
    required = max(1, count) if partial else len(expected)
    missing = [name[:2] for name in expected[:required] if name not in names]
    if missing:
        problems.append("缺少会话文件 " + "、".join(missing))

    previous = utc(protocol["sealed_utc"])
    threads = {protocol["preflight"]["thread_hash"]}
    events = set()
    passed = turns = routes = attempts = omitted_count = 0
    for name, spec in zip(expected, schedule):
        if name not in names:
            continue
        try:
            session = parse(read(SESSIONS / name).decode())
            previous, calls, omitted = verify_session(session, spec, protocol, texts, startup, previous,
                                                      threads, events)
            for n, count in omitted:
                omitted_count += count
                print(f"告警：{name} 第 {n} 轮 CLI 未显示 {count} 次工具尝试，审计和拒绝回执匹配。")
            passed += 1
            turns += len(session["turns"])
            routes += len(session["routes"])
            attempts += calls
        except Invalid as exc:
            problems.append(f"{name} {exc}")
        except (OSError, ValueError, RecursionError, OverflowError):
            problems.append(f"{name} 无法读取或数据格式异常")
    mode = "连续前缀" if partial else "全量"
    result = "失败" if problems else "通过"
    print(f"{mode}自检{result}。单份核验通过 {passed}/32，合计 {turns} 轮、{routes} 条路由，"
          f"工具尝试被拒绝 {attempts} 次，其中 CLI 未显示 {omitted_count} 次。")
    for problem in problems:
        print("错误：" + problem, file=sys.stderr)
    if not partial and not problems:
        verify_reviews()
    return int(bool(problems))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partial", action="store_true", help="只允许从 01 开始的非空连续前缀")
    args = parser.parse_args()
    try:
        return verify(args.partial)
    except Invalid as exc:
        print("错误：" + str(exc), file=sys.stderr)
    except (OSError, zipfile.BadZipFile, ValueError, KeyError):
        print("错误：本地 Git、封存材料或会话目录无法读取。", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
