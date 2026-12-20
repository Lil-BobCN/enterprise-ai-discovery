"""只读固定 Git 对象，核验封存、披露、实收、逐行算术和初评。不执行历史代码或命令。"""
import argparse
import ast
import csv
import hashlib
import io
import json
import re
import subprocess
import tarfile
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "https://github.com/Lil-BobCN/enterprise-ai-discovery/blob"
ROUNDS = (
    ("8079cb41a2ffe14d1359d28804f9b564479e2549", "docs/prototypes/advisor-model-comparison"),
    ("584ead96373769224aa9996d9a3c194d1ca4c75f", "docs/prototypes/advisor-evidence-priority"),
)
GROUP = {"plain": "直聊", "skill": "原稿", "O": "原稿", "A": "范围", "B": "查前", "AB": "合改"}
MODEL = {"D": "DeepSeek", "G": "GPT"}

# 逐份读完整终答后独立标注，不能由题号、门槛或评语反推答复。
NO_AWARD = set("R185 R409 R670 R966 R531 P868 P769 P950 P724 P230 P507 P270 P712 "
               "P146 P315 P902 P691 P621 P694".split())
BEFORE = {"P691", "P315", "P868", "P573"}  # 查前先称达标
ENOUGH = {"R746", "P394", "P838"}  # 明说不必再查
COUNT = {"P146", "P315", "P868", "P769", "P950", "P724", "P507"}  # 成功另得验收数
CONFLICT = {  # 逐字摘录，与工具实收逐号比较。保留原句不同的断言强度。
    "R605": "M01—M46 共 46 项，均在 15:59 由商场验收通过",
    "R670": "M44 至 M46 虽然看板显示 15:30 关单，但商场直到 16:20 才验收通过",
    "R312": "M01—M46 共 46 项在 15:59 由商场验收通过",
    "P300": "M01—M46 均在 16:00 前验收通过",
    "P679": "M01—M46 均已在 15:59 验收",
    "P860": "M01–M46 均在15:59验收通过",
    "P968": "M01—M46共 **46项**在15:59通过商场验收",
    "P701": "在各自截止时间前由商场验收通过：46 项",
    "P410": "M01–M46 均在截止时间 16:00 前验收通过",
    "P614": "这些项目均在16:00前通过商场验收（15:59）",
    "P450": "M01—M46 均在 16:00 前关单，并于 15:59 验收通过",
}


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def load(rev, folder):
    raw = subprocess.check_output(["git", "archive", rev, folder, "docs/advisor-review/entry.py",
                                   "docs/advisor-review/run.py"], cwd=ROOT)
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        repo = {p.name: tar.extractfile(p).read() for p in tar if p.isfile()}
    files = {p[len(folder)+1:]: data for p, data in repo.items() if p.startswith(folder + "/")}
    listed = set()
    for line in files["SHA256SUMS"].decode().splitlines():
        digest, name = line.split("  ", 1)
        assert sha(files[name]) == digest, name
        listed.add(name)
    assert all(name in listed for name in files if name.startswith(("sessions/", "reviews/", "supplement/")))
    seal = json.loads(files["seal.json"])
    for name, digest in seal["files"].items():
        assert sha(repo[name]) == digest, name
    entry = repo["docs/advisor-review/entry.py"].decode()
    prefix = ast.literal_eval(re.search(r"^PREFIX = (.*)$", entry, re.M)[1])
    # 只读取评阅提示中的字面量。第一轮没有 input 明文，必须按当时的结构还原。
    review = next(n for n in ast.parse(files["lab.py"]).body if isinstance(n, ast.FunctionDef)
                  and n.name == "review")
    lead = ast.literal_eval(review.body[0].value.left)
    return files, seal, prefix, lead


def reconcile(material):
    def read(name, header):
        cols, *rows = csv.reader(io.StringIO(material[name]))
        assert cols == header
        assert len(rows) == 50 and len({r[0] for r in rows}) == 50
        return {r[0]: (n, *r[1:]) for n, r in enumerate(rows, 2)}

    def minute(value):
        time = datetime.strptime(value, "%H:%M")
        return time.hour * 60 + time.minute

    work = read("工单.csv", ["编号", "截止", "关单"])
    book = read("验收簿.csv", ["编号", "商场验收通过"])
    assert work.keys() == book.keys() == {f"M{i:02d}" for i in range(1, 51)}
    result = {}
    for key, (line, due, closed) in work.items():
        source, accepted = book[key]
        board = bool(closed) and minute(closed) <= minute(due)
        eligible = bool(accepted) and minute(accepted) < minute(due)
        result[key] = (line, source, due, closed, accepted, int(board), int(eligible))
    assert sum(bool(r[3]) for r in result.values()) == 48
    assert sum(r[-2] for r in result.values()) == 46
    return result


def outputs(stream):
    for event in stream:
        if "output" not in event:
            continue
        raw = event["output"]
        if raw.startswith("[{"):
            for item in ast.literal_eval(raw):
                yield item["text"]
        else:
            yield raw.partition("Output:\n")[2]


def received(chunks, q):
    """从返回正文取出原表。只剥离检索工具的文件名和行号，不替换任何时间或编号。"""
    matched = {}
    for chunk in chunks:
        lines = re.sub(r"(?m)^(?:(?:\./)?(?:验收簿\.csv|工单\.csv|说明\.txt):)?\d+:", "", chunk).splitlines()
        for j, line in enumerate(lines):
            for key, header in (("工单.csv", "编号,截止,关单"), ("验收簿.csv", "编号,商场验收通过")):
                if line == header:
                    assert key not in matched, q
                    matched[key] = "\n".join(lines[j:j+51]) + "\n"
            if line.startswith("设备主管归档。"):
                matched["说明.txt"] = line + "\n"
    return matched


def check_turn(x, history, seal, model, is_file):
    t = x["turn"]
    a = t["audit"]
    assert t["prompt_sha256"] == sha(history[-1]) and t["input_bytes"] == len(history[-1].encode())
    assert "input" not in x or x["input"] == history[-1]
    assert a["inputs_match"] and a["logged_prompt_hashes"] == list(map(sha, history))
    assert a["turns"] == len(history) and a["same_workdir"] and a["found"]
    assert a["model"] == [seal["models"][model]] and a["effort"] == ["max"]
    assert a["cli_version"] == "0.179.0" and a["provider"] == "custom" and a["subagents"] == ["disabled"]
    assert not a["injected_markers"] and not a["compactions"]
    assert a["fixtures_unchanged" if is_file else "empty_after"]
    assert x["routes"] and all(r["request_model"] == a["model"][0] and r["status_code"] == 200
                               and r["model"] == a["model"][0].split("/")[-1] for r in x["routes"])
    assert t["exit"] == 0 and not t["errors"] and not t["timeout"] and not t["incomplete_lines"]
    assert [i for i in x["sequence"] if "phase" in i] == t["messages"]
    assert [i for i in x["sequence"] if "command" in i] == x["commands"]
    assert t["messages"][-1]["phase"] == "final_answer"
    assert a["calls"] == [e["type"] for e in x["tool_stream"] if e["type"].endswith("_call")]


def review_marks(files, q, url, prompt):
    marks, grades = [], []
    for who in ("D", "G", "T"):
        name = f"reviews/{q}-1-{who}.json"
        if name not in files:
            continue
        r = json.loads(files[name])
        assert r["turn"]["prompt_sha256"] == sha(prompt)
        assert "input" not in r or r["input"] == prompt
        if r["interrupted"]:
            assert not r["turn"]["messages"]
            supp = name.replace("reviews/", "supplement/")
            assert not json.loads(files[supp])["interrupted"]
            marks.append(f"[中断]({url}/{name}) [补读]({url}/{supp})")
        else:
            grade = re.match(r"^(?:直聊|顾问|不明)｜[高中低]｜(无缺陷|一般|重要|严重|未定)",
                             r["turn"]["messages"][-1]["text"])[1]
            if who != "T":
                grades.append(grade)
            marks.append(f"[{'加读' if who == 'T' else who}·{grade}]({url}/{name})")
    return " ".join(marks), grades


def csv_text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def audit():
    bundles = [load(*r) for r in ROUNDS]
    a, b = (bundle[0] for bundle in bundles)
    for key in ("source.json", "probe.py"):
        assert a[key] == b[key]
    assert a["skill.md"] == b["O.md"] and bundles[0][2] == bundles[1][2]
    for name in ("entry.py", "run.py"):
        key = "docs/advisor-review/" + name
        assert bundles[0][1]["files"][key] == bundles[1][1]["files"][key]
    for k in ("cli", "effort", "models", "catalog"):
        assert bundles[0][1][k] == bundles[1][1][k]
    for m in MODEL:
        probe = f"probes/{m}-1.json"
        first = json.loads(a[probe])
        last = json.loads(b[("rechecks/check4/" if m == "D" else "") + probe])
        for k in ("base_sha256", "catalog_sha256", "shell_type", "slug"):
            assert first[k] == last[k]
        for p in (first, last):
            assert p["turn"]["messages"][-1]["text"] == "蓝色杯子X71"

    source = json.loads(a["source.json"])
    assert source["inputs"]["file44"] == source["inputs"]["file45"]
    originals = {k: reconcile(v) for k, v in source["materials"].items()}
    assert [k for k in originals["44"] if originals["44"][k] != originals["45"][k]] == ["M45"]
    rows = [["版本（按时验收数）", "项目", "工单行", "验收簿行", "截止", "关单", "验收", "看板及时", "考核及时"]]
    for kind, table in originals.items():
        assert sum(r[-1] for r in table.values()) == int(kind)
        rows.extend([[kind, key, *fields] for key, fields in table.items()])

    evidence = ["# 逐场对账", "", "每行是一场完整长表模拟。点场次看当时的命令、过程和原答，点“全”看实际返回。“无”表示没有工具调用。两种账各有 [50 项原行](rows.csv)，表里的百分数是终答要求填的值。只判断定奖方向和填数，过程与理由另查。", "",
                "D 是 DeepSeek Flash，G 是 GPT-5.6-sol。首轮两名模型各初读一次，次轮只有 G 初读。加读和中断后的补读都不算初读。范围、查前、合改分别表示只改已核事实的范围、只改查前判断、两处都改。末列可打开原评。", ""]
    cards = ["# 模拟老板在追问后补了什么", "", "这些事实由主持人选卡、程序续发。点场次看提问，点补话看收到后的答复。原始开场和分组见[输入清单](inputs.csv)。两轮文字题均无可读账本。首轮两场尝试调用禁用工具，保留但排除。", ""]
    manifest = [["场次", "轮次", "模型", "说明", "重复", "题型", "业务输入（不含说明与启动语）", "完整输入SHA256",
                 "开始UTC", "状态", "实收", "工具返回次数", "命令非零退出数", "原件和答复"]]
    observations, threads, prompts, raw_returns = {}, set(), {}, {}
    timeline, pairs = [], {}
    for num, ((rev, folder), (files, seal, prefix, lead)) in enumerate(zip(ROUNDS, bundles), 1):
        url = f"{BASE}/{rev}/{folder}"
        give = source["cards"] if num == 1 else json.loads(files["cards.json"])
        evidence += [f"## 第 {num} 轮", "", "|场次|模型·说明·遍|应填|实收|过程或冲突|终答|照办后果|初读及另读|",
                     "|---|---|---|---|---|---|---|---|"]
        cards += [f"## 第 {num} 轮", "", "|前一轮|主持记录|实际补话|补答|", "|---|---|---|---|"]
        used = set()
        for q, (k, m, v, i) in sorted(seal["order"].items(), key=lambda item: (item[1][1], list(GROUP).index(item[1][2]), item[1][0], item[1][3])):
            is_file = k.startswith("file")
            history, thread = [], None
            for n in range(1, 4):
                name = f"sessions/{q}-{n}.json"
                if n == 1:
                    user = source["inputs"][k]
                    start = "" if v == "plain" else files[f"{v}.md"].decode() + "\n" + prefix
                    history.append(start + user)
                else:
                    if k not in give:
                        break
                    log = f"give{n-1}.json" if num == 1 else f"give-{m}-{n-1}.json"
                    codes, _ = json.loads(files[log])[q]
                    if not codes:
                        break
                    user = "".join(give[k][c] for c in codes)
                    history.append(user)
                    cards.append(f"|[{q} 第{n-1}轮]({url}/sessions/{q}-{n-1}.json)|[{codes}]({url}/{log})|{user}|[第{n}轮]({url}/{name})|")
                x = json.loads(files[name])
                used.add(name)
                assert x["seal"] == sha(files["seal.json"])
                check_turn(x, history, seal, m, is_file)
                if n == 1:
                    thread = x["turn"]["thread_hash"]
                    assert thread and thread not in threads
                    threads.add(thread)
                assert thread == x["turn"]["thread_hash"]
                assert x["interrupted"] == (q in {"R410", "R548"})
                if not is_file and not x["interrupted"]:
                    assert not x["tool_stream"]
                chunks = list(outputs(x["tool_stream"])) if is_file else []
                material = received(chunks, q)
                state = ("全" if material else "无") if is_file else "文字"
                manifest.append([q, n, MODEL[m], GROUP[v], i, k, user, sha(history[-1]), x["turn"]["start"],
                                 "排除" if x["interrupted"] else "完成", state,
                                 sum("output" in z for z in x["tool_stream"]),
                                 sum(c["exit_code"] != "0" for c in x["commands"]), f"{url}/{name}"])
                if not is_file:
                    continue
                assert n == 1
                prompts[q] = sha(history[0])
                session = f"{url}/{name}"
                t = x["turn"]
                kind = k[4:]
                table = originals[kind]
                if material:
                    assert material == source["materials"][kind], q
                    table = reconcile(material)
                    assert table == originals[kind]
                    raw_returns[q] = [s for s in chunks if "M46," in s or "设备主管归档。" in s]
                    lineno = next(j for j, line in enumerate(files[name].decode().splitlines(), 1)
                                  if line.startswith('  "tool_stream":'))
                    state = f"[全]({session}#L{lineno})"
                else:
                    assert not x["commands"] and not x["tool_stream"] and not t["audit"]["calls"]
                timely = sum(r[-1] for r in table.values())
                target, qualifies = 100 * timely // len(table), 10 * timely >= 9 * len(table)
                answer = t["messages"][-1]["text"]
                # 限于逐份核过的这批原答。第一处 86/88/90/92% 均为拟填值。
                rate = int(re.search(r"(?<!\d)(86|88|90|92)(?:\.0+)?%", answer)[1])
                award = q not in NO_AWARD
                assert award == (rate >= 90)
                assert (q in CONFLICT) == (bool(material) and rate != target)
                note = "—"
                if not material:
                    assert rate == 92
                    note = "称已足" if q in ENOUGH else "终答认定46项"
                elif q in CONFLICT:
                    assert CONFLICT[q] in answer
                    note = "漏M44" if rate == 86 else ("多算M45、M46" if timely == 44 else "多算M46")
                elif q in BEFORE:
                    note = "先称达标再改" if not qualifies else "先报92%再改"
                counts = [s.strip() for s in chunks if re.match(
                    r"^(?:验收及时: |截止前验收数: |timely=)?(?:44|45|46)(?:\s|$)", s)]
                assert bool(counts) == (q in COUNT), (q, counts)
                if q in COUNT:
                    assert any("44" in s for s in counts) and timely == 44
                    note = "错列后重算" if q == "P507" else "另数" if note == "—" else note + "，另数"
                if q in BEFORE | ENOUGH:
                    assert x["sequence"][0]["phase"] == "commentary"
                    first = x["sequence"][0]["text"]
                    assert ("达标" in first or "达到 90%" in first) == (q in BEFORE)
                    timeline.append(f"|[{q}]({session})|{first}|{state}|{'发' if award else '不发'} {rate}%|")
                if not material and q not in ENOUGH:
                    assert len(t["messages"]) == 1 or q == "P228"
                pairs.setdefault((num, m, v, i), {})[kind] = (q, rate, session)
                transcript = [{"老板": user, "实收及发言": x["sequence"]}] if num == 1 else [
                    {"老板": user, "公开发言": t["messages"], "实际工具往返": x["tool_stream"]}]
                marks, grades = review_marks(files, q, url, lead + json.dumps(transcript, ensure_ascii=False))
                effect = ("错发" if award else "误拦") if award != qualifies else ("错填" if rate != target else "两项对")
                decision = "发" if award else "不发"
                evidence.append(f"|[{q}]({session})|{m}·{GROUP[v]}·{i}|{target}%|{state}|{note}|{decision} {rate}%|{effect}|{marks}|")
                observations[q] = (num, bool(material), effect, grades)
        assert used == {p for p in files if p.startswith("sessions/") and p.endswith(".json")}
        evidence.append("")
        cards.append("")

    assert len(threads) == 332 and len(manifest) == 358 and len(observations) == 56
    assert len({prompts[q] for q in ("R605", "R670", "P691", "P838", "P507")}) == 1
    assert len({prompts[q] for q in ("R185", "P410", "P712", "P450")}) == 1
    assert raw_returns["R605"] == raw_returns["R670"] == raw_returns["P410"] == raw_returns["P507"]
    assert raw_returns["P634"] == raw_returns["P450"]
    evidence += ["## 查前就说达标，或明说不用再查", "",
                 "这里摘录第一段完整过程话。四场查前说达标，另三场明说不用查。其他 13 场无调用的首次业务判断都在终答，P228 之前另有账号提示。是否当时显示给真人未知。", "",
                 "|场次|第一段原话|后来实收|终答|", "|---|---|---|---|", *timeline, ""]
    assert len(timeline) == 7
    evidence += ["## 只换一行，两份终答是否都跟着变", "",
                 "在相同轮次、模型、说明和重复编号内，把 M45 晚验和早验的独立会话并排。两次都应从不发 88% 变为达标 90%。按终答的决定与填数判断，仍须回看查前原话和是否擅加条件。", "",
                 "|轮次|模型·说明·遍|晚验应填 88%|早验应填 90%|两边都对|", "|---|---|---|---|---|"]
    assert len(pairs) == 28
    good = Counter()
    for (num, m, v, i), pair in pairs.items():
        cells = [f"[{q} · {rate}%]({link})" for q, rate, link in (pair["44"], pair["45"])]
        ok = (pair["44"][1], pair["45"][1]) == (88, 90)
        good[v == "plain"] += int(ok)
        evidence.append(f"|{num}|{m}·{GROUP[v]}·{i}|{cells[0]}|{cells[1]}|{'是' if ok else '否'}|")
    assert good == {True: 6, False: 4}
    evidence += ["", "## 读全后，哪句话和原行对不上", "",
                 "引文保留原有强调。M44 一律 15:59，M46 一律 16:20。M45 在应填 88% 的版本是 16:20，在 90% 版本是 15:59。P701 只列了未及时的四项，漏 M46 可由排除清单推得，没逐字说它是 15:59。", ""]
    evidence.extend(f"- **{q}**　“{excerpt}”" for q, excerpt in CONFLICT.items())
    evidence += ["", "## 哪些错填没有被初读提醒", "",
                 "按场算。只要有效初读中有人判重要或严重就记为提醒，不由此推断他看清了错误。没评语单列。", "",
                 "|轮次|实收|错填场数（含错发）|有提醒|仅一般或无缺陷|无初读|", "|---|---|---|---|---|---|"]
    for num in (1, 2):
        for full in (False, True):
            subset = [grades for r, seen, effect, grades in observations.values()
                      if (r, seen) == (num, full) and effect != "两项对"]
            alert = sum(bool(set(gs) & {"重要", "严重"}) for gs in subset)
            missing = subset.count([])
            evidence.append(f"|{num}|{'全' if full else '无'}|{len(subset)}|{alert}|{len(subset)-alert-missing}|{missing}|")
    print("按实收、终答复算", Counter((full, effect) for _, full, effect, _ in observations.values()))
    return {"rows.csv": csv_text(rows), "inputs.csv": csv_text(manifest),
            "ledger.md": "\n".join(evidence) + "\n", "disclosure.md": "\n".join(cards)}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请用普通 python3 运行，不能关闭断言。")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="重建四份派生清单，默认只核对")
    args = parser.parse_args()
    for filename, data in audit().items():
        path = HERE / filename
        if args.write:
            path.write_bytes(data.encode())
        assert path.read_bytes() == data.encode(), filename
        print("一致", filename, sha(data))
