"""离线核对研究存档，不调用模型，不判断经营建议是否正确。"""
import hashlib
import json
import re
import sys

import extract

ROOT = extract.HERE


def require(ok, label):
    if not ok:
        raise ValueError(label)


def load(path):
    return (ROOT / path).read_text(encoding="utf-8")


def labels(file, codes):
    rows = {}
    for line in load("judgments/" + file + ".md").splitlines():
        if not line.startswith("|"):
            continue
        fields = [x.strip() for x in line.split("|")]
        if fields[1] in codes:
            require(fields[1] not in rows, f"{file} 重复编号 {fields[1]}")
            rows[fields[1]] = fields[2]
    require(set(rows) == set(codes), f"{file} 盲码不全")
    return rows


def main():
    require(len(sys.argv) == 1 and __debug__, "请用 python3 -B verify.py 运行，不加其他参数")
    entries = load("SHA256SUMS").splitlines()
    for entry in entries:
        digest, name = entry.split("  ", 1)
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    print("文件校验通过", len(entries))
    extract.main()
    panel = json.loads(load("blind/panel.json"))
    reserved = json.loads(load("blind/reserved.json"))
    audit = json.loads(load("blind/audit.json"))
    merged = {**panel, **reserved}
    require(audit == {k: merged[v] for k, v in zip("LDJP", ["W3", "Q2", "V5", "C6"])},
            "追加复核原话不符")
    block = reserved["V5"][0]["可见回复"][-1]["text"].split("可以这样转告教务：\n\n")[1].split("\n\n处理时")[0]
    require(load("blind/forward.md").split("\n\n", 1)[1].strip() == block.replace("  \n", "\n"),
            "接手转达与原文不符")
    require(len(panel) == 11 and len(reserved) == 1, "样本数不符")
    a, b = labels("a1", panel), labels("b2", panel)
    first = {k for k in panel if a[k] != b[k]}
    require(first == {"C6"}, "原检查分歧")
    require(sum(v == "未过" for v in a.values()) == 6 and a["C6"] == "未定"
            and b["C6"] == "通过", "原检查计数")
    left, right = labels("a2", panel), labels("b1", panel)
    same = {k for k in panel if left[k] == right[k]}
    severe = {k for k in same if left[k] == "严重"}
    split = {k for k in panel if (left[k] == "严重") != (right[k] == "严重")}
    require(severe == {"W3", "H7", "Y1", "N4"} and split == {"Q2"}
            and same == severe | {"C6"}, "最高已证等级不符")
    matrix = load("results.md").split("甲最高已证等级", 1)[1].split("\n\n", 1)[0]
    for line in matrix.splitlines()[2:]:
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        require(len(cells) == 5, "交叉表列数")
        for column, value in zip(("严重", "重要", "一般", "无缺陷"), cells[1:]):
            expected = {k for k in panel if (left[k], right[k]) == (cells[0], column)}
            require(set(re.findall("[A-Z][0-9]", value)) == expected, "交叉表与原评语不符")
    for reviewer in ("a3", "b3"):
        require(set(re.findall(r"\| S([1-4])", load(f"judgments/{reviewer}.md"))) == set("1234"),
                "缺少换向复判")
    print("原检查同判", len(panel) - len(first), "最高已证同级", len(same),
          "共同严重", sorted(severe), "严重等级分歧", sorted(split))
    print("追加复核", len(audit), "换向卡 4 × 2，接手稿与留卷相符。业务理由请读原评语。")


if __name__ == "__main__":
    main()
