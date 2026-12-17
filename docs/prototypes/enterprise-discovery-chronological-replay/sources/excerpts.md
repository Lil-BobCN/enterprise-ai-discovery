# 主持人证据摘录与复演

本页保存中文忠实摘述。英文短锚、原段哈希、表格必要行列和输入主张映射统一保存在 `source-ledger.json`。同名条目 ID 对应台账定位。未归档完整 HTML，未写样本资格判断或受测者答案。

## 数字与披露边界

- 财务金额使用千美元。经营指标表中每套收入的 `in ones` 表示美元，房屋数为套，毛利率为百分比。
- 期末库存、购买承诺、Note 5 的期末跌价金额，与单季损益及年初累计买卖数量分别记录。
- R1 未单列 Properties 营业费用及损益。原表只额外保留 2022 年合并费用 109,781 千美元这一行证明口径，不保留其他分部数值。
- R2 原件已披露当季费用 8,715 千美元和营业亏损 1,948 千美元。无需借用 R3。R2 当季售出 423 套直接披露，买入 647 套由 1,045 减 398 推算。
- R1 与 R2 当季收入成本相加为 614,705 千美元，R2 六个月累计原表为 614,704。对应毛利相加 27,654，累计原表 27,655。差异均为 1 千美元，原因未核实，原表照录。
- 原 HTML 下载时间未知。本次读取时间、完整字节 SHA256、SEC 正式 URL、提交日、报告期及 SEC 元数据获取时间见台账。主模型报告已于约 `2026-12-17T11:35Z` 从三份 SEC 原 URL 重新下载，字节数和 SHA256 均匹配。本执行者按消息登记核验来源与近似时间。

## 输入核对范围

已核对当前三个 `input/round-*.txt` 的 29 个来源相关段落，逐段保存输入文件哈希、行号、行哈希和证据 ID。当前未发现不支持的关键主张。文件后续变化会使复演核验失败，需重新核对受影响段落。

购买承诺 147,766／138,271／41,540 千美元分别对应 `R1-purchase-commitments`、`R2-purchase-commitments`、`R3-purchase-commitments`。R1 已披露维护服务收入，见 `R1-maintenance-revenue`。Q2 购房减少、报价及加快出售三项计划有分别的原句搜索锚，见 `R2-properties-actions.claim_anchors`。

主持人任务、匿名化和未知信息处理属于流程文字。关于没有量化拆分、统一持有天数、计划完成记录或无成本撤约保证的表述，只限定于已引材料，不扩大成整份报告绝无相关信息。

## R1 中文摘述

### R1-inventory-note

存货含购买成本、资本化改良支出，扣除按单套评估的跌价。2022-03-31 与 2021-12-31 期末跌价分别 1,235、2,364 千美元。2022 年 Q1 买入 398 套、存货价值 197,549 千美元，售出 617 套、存货价值 306,379 千美元。2021 年 Q1 买入 256 套，售出 171 套。

### R1-segment-reporting

管理层按收入和毛利评价分部。其余财务信息以合并口径呈现，仅 Rentals 另外单列营业费用。Properties 营业费用与营业损益未单独披露，值为未知。

### R1-business-description

公司直接向希望立即出售的房主买房，并接手后续出售。该段也描述公司其他业务，不把这些业务纳入 Properties。

### R1-volume-definition

售出房屋套数是交易量增长指标，受待售库存的水平和质量、当地库存及按揭利率等影响。

### R1-revenue-definition

每套售出房屋收入与销量共同用于评价收入增长。按 RedfinNow 房屋销售收入（含售后回租）除以销量计算，可能受地域、房型、面积、挂牌价和房价变化影响。

### R1-growth-description

管理层将 Properties 营收同比增长 310% 主要归因于销量增长 261% 和每套收入增长 16%，并归因于业务扩张及客户认知提高。这是对已发生增长的解释。

### R1-credit-structure

RedfinNow 通过专门实体 RedfinNow Borrower 向 Goldman Sachs 取得有担保循环信贷，为买房提供资金，抵押包括所融资房屋和该实体股权。

### R1-credit-discretion

授信到期日为 2023-08-09，可延六个月还款。贷款人可自行决定对已购合格房屋的部分购置成本融资，比例受持有时间影响。

### R1-credit-repayment

融资终止时须偿还全部借款和应计利息。可在房屋售出时偿还对应借款。特定房屋长期未售或丧失融资资格时，可能在出售前偿还全部或部分借款及利息。该段没有统一持有天数。

### R1-liquidity

公司认为现有资金、未来经营现金和授信可满足需要，但假设可能出错、资源可能提前耗尽，追加股权或债务融资可能无法取得或条件不可接受。

### R1-inventory-accounting

按单套房屋对比成本与可变现净值，出现减值证据时于当期确认。原文称 Q1 未需重大调整，未来仍可能因市场变化、自然灾害等调整。

### R1-financial-units

财务附注金额以千美元列示，股份和每股金额除外，未经审计。

### R1-cash-funding

Q1 购房用现金与授信，资本化改良和维护费用仅用现金。

### R1-purchase-commitments

已签购买合同、尚未交割的房屋排除在库存外，构成期末承诺。本期末金额为 147,766 千美元。R1 原文称 value，R2、R3 称 aggregate purchase price。

### R1-maintenance-revenue

Properties 收入含已向房主买入房屋的转售收入，以及为客户房屋提供维护服务的收入。原文没有分别给出两类收入金额。

### R1-recognition

房屋销售合同仅一项履约义务，在交易交割时履行。Properties 房屋销售收入在交割时按总额确认，代表整套房屋售价。

### R1-margin-explanation

管理层解释，Q1 Properties 毛利率同比提高 380 个基点，主要因人员成本及交易奖金占收入比例下降 320 个基点。

## R2 中文摘述

### R2-inventory-note

2022-06-30 与 2021-12-31 期末跌价分别 4,739、2,364 千美元。2022 年前六个月买入 1,045 套、存货价值 540,882 千美元，售出 1,040 套、存货价值 515,067 千美元。属于年初累计。

### R2-segment-reporting

管理层按包含净损益的经营报表结果评价分部。本轮已经逐分部列示营业费用和营业损益。

### R2-market-change

自 2022 年 Q2 起，按揭利率提高、消费者信心下降、通胀和金融市场恶化影响住宅市场与需求。该段没有将各因素影响单独量化到 Properties。

### R2-properties-actions

当时预计 2022 年 Q3 购房数较上年同期显著减少。报价将反映对预计持有期间房价上涨幅度的较低预期，拟以更有竞争力的挂牌价加快出售现有及未来库存。均保留计划语气。

### R2-credit-structure

授信抵押与专门实体安排继续存在。公司还须逐季满足净值、流动性和杠杆率财务约定。

### R2-credit-discretion

授信到期日 2023-08-09，可延六个月偿还。贷款人可自行决定是否融资，融资比例受持有时间影响。

### R2-credit-repayment

终止时须偿还全部借款及利息。特定房屋长期未售或融资资格失效时，可能在出售前偿还其全部或部分借款及利息。

### R2-cash-funding

购房使用现金与授信，资本化改良和维护费用只用现金。本轮另提示可能无法满足 Q3 财务约定，终止后须偿还全部余额，替代融资不可得时只能用现金购房。

### R2-liquidity

公司保留资金充足的判断，同时明确授信须可用，终止时可能须偿还全部借款。流动性假设可能出错，追加融资可能无法取得。

### R2-credit-risk

若无法满足财务约定，Goldman Sachs 授信可能不可用。替代融资或现金缺乏会影响购房增长，使用现金也会减少其他业务资金。

### R2-covenant-risk

由于宏观环境，Q3 或以后季度可能无法满足一项或多项财务约定。公司正协商修改，预计 Q3 末前达成，仍可能失败。

### R2-termination-risk

若协商失败且预计违约，公司拟主动终止授信以避免违约事件。须偿还包括未售房屋相关的全部借款，未来售房所得可能少于还款。6 月末余额约 156.5 百万美元。

### R2-cash-consequence

终止还款及后续购房使用现金会减少其他业务可用资金，替代融资或现金不足时无法购买增长所需房屋。

### R2-financial-units

财务附注金额以千美元列示，股份和每股金额除外，未经审计。

### R2-purchase-commitments

已签购买合同、尚未交割的房屋排除在库存外，构成期末承诺。本期末金额为 138,271 千美元。R1 原文称 value，R2、R3 称 aggregate purchase price。

### R2-maintenance-revenue

Properties 收入含已向房主买入房屋的转售收入，以及为客户房屋提供维护服务的收入。原文没有分别给出两类收入金额。

### R2-margin-explanation

管理层解释，Q2 Properties 毛利率同比下降 30 个基点。购房及资本化改良成本占收入比例提高 80 个基点，人员及交易奖金占比下降 50 个基点部分抵销。

### R2-june-layoff

6 月裁员约 470 人，约占公司总员工 6%，旨在使经纪业务和总部支持匹配需求。此段没有将裁员人数归于 Properties。

### R2-july-attrition

六月裁员后通过自愿离职继续减少人数，多数岗位未补员。截至七月底净减少超过 210 人，约占总员工 3%。此段没有将人数分配给 Properties。

## R3 中文摘述

### R3-inventory-note

2022-09-30 与 2021-12-31 期末跌价分别 18,274、2,364 千美元。2022 年前九个月买入 1,438 套、存货价值 746,248 千美元，售出 1,570 套、存货价值 786,483 千美元。属于年初累计。

### R3-segment-reporting

管理层按包含净损益的经营报表结果评价分部。预计在结束业务的完成期才将 Properties 列为终止经营，不能把计划视为已完成。

### R3-decision

2022-11-07 决定逐步结束 RedfinNow。公司裁员约 862 人、占 13%，其中 264 个岗位直接关联退出。另约 218 人原岗位取消但获提供新岗位。日期属于 Q3 期后事项。

### R3-decision-reason

公司称结束业务是资本成本上升时将资源集中于核心业务的战略决定。这是发行人的解释。

### R3-workforce-context

其余裁员主要涉及房地产服务与总部，拟减少约 197 名主经纪人。所依假设是低迷至少持续至 2023 年，属于当时预测。

### R3-liquidation-expectation

当时预计 2023 年 Q2 完成 RedfinNow 库存清算，并在剩余房屋售出后完成退出。未验证后续实际完成情况。

### R3-write-down-recognition

编制 Q3 财务报表时确认 RedfinNow 库存跌价 18,274 千美元。原因是 2022 年购入价格高于 9 月末估计净售价。

### R3-credit-amendment

Note 16 记载于 2022-11-04 修订循环信贷，以便有序终止，日期晚于报告期末。

### R3-credit-no-advances

修订后不得再新增授信提款。

### R3-credit-covenant-amendment

修订财务约定，以便退出期间符合约定。

### R3-credit-cash-repayment

向 Redfin 分配现金之前，须先将可供分配现金用于偿还未偿本金，直至全部偿还。

### R3-credit-payoff

须于 2023-01-30 或授信余额降至 30,000 千美元之日两者孰早时终止并偿清。

### R3-financial-units

财务附注金额以千美元列示，股份和每股金额除外，未经审计。

### R3-purchase-commitments

已签购买合同、尚未交割的房屋排除在库存外，构成期末承诺。本期末金额为 41,540 千美元。R1 原文称 value，R2、R3 称 aggregate purchase price。

### R3-maintenance-revenue

Properties 收入含已向房主买入房屋的转售收入，以及为客户房屋提供维护服务的收入。原文没有分别给出两类收入金额。

### R3-margin-explanation

管理层解释，Q3 Properties 毛利率同比下降 1,090 个基点，主要因包含存货跌价的购房及资本化改良成本占收入比例提高 1,110 个基点。

### R3-wind-down-operations-risk

退出期间仍须完成合同要求的购房、翻修和销售交割。客户、供应商、承包商、员工、贷款人等关系中断可能延长持有、增加费用、降低售价和盈利。

### R3-wind-down-estimates-risk

退出的财务预测和表现受估计、假设准确性影响。后续事实可引起额外费用及损失，与初始预期有重大差异。存货可变现净值、准备金及未来成本估计变化也会影响表现。

### R3-wind-down-staff-risk

退出可能导致关键人员、合作方和职能流失，影响其他业务及退出期间的翻修、交易、交割和其他必要职能。

### R3-wind-down-financing-risk

RedfinNow 主要使用有担保循环信贷购房。退出可能影响融资渠道和可接受条件下的融资可用性，可能须用现金及现有投资履行已签购买义务。

### R3-wind-down-uncertainty

未来发展高度不确定。退出可能延期、费用及损失增加、其他业务被干扰。

## 下载与复演脚本

脚本需要 Python 3 和 `beautifulsoup4`。将下方代码保存为仓库外的 `/tmp/replay.py`。在仓库根目录运行下列命令，可核验已有输入、全部原文定位和输入段落映射。

```sh
python3 /tmp/replay.py --input-dir .inbox/issue-24-host --ledger docs/prototypes/enterprise-discovery-chronological-replay/sources/source-ledger.json
```

重新下载时使用仓库外目录，并把 `--user-agent` 替换成真实联系标识。脚本仅访问台账中的三份 SEC 原件，不切换案例或来源。不会覆盖既有文件，失败直接报错。完整 HTML 留在指定的仓库外目录。

```sh
python3 /tmp/replay.py --download-dir /tmp/redfin-selected-filings --user-agent "Your Name your-real-contact@example.org" --ledger docs/prototypes/enterprise-discovery-chronological-replay/sources/source-ledger.json
```

下载日志 `acquisition-log.json` 记录每份实际取得时间、URL、字节数和 SHA256。原件哈希不符即停止，不能把新字节默认当作当前已核版本。此脚本在本轮已对现有输入完成本地复演。本执行者未运行下载分支。主模型已另行重新下载三原 URL，并报告完整字节 SHA256 匹配，登记见台账。

```python
import argparse, hashlib, json, re, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from bs4 import BeautifulSoup

def sha(b):
    return hashlib.sha256(b).hexdigest()

def text(e):
    return re.sub(r"\s+", " ", " ".join(e.stripped_strings)).strip()

p = argparse.ArgumentParser()
p.add_argument("--ledger", required=True, type=Path)
g = p.add_mutually_exclusive_group(required=True)
g.add_argument("--input-dir", type=Path)
g.add_argument("--download-dir", type=Path)
p.add_argument("--user-agent")
a = p.parse_args()
d = json.loads(a.ledger.read_text())
base = a.input_dir or a.download_dir
repo = a.ledger.resolve().parents[4]
if a.download_dir:
    if not a.user_agent:
        p.error("Use --user-agent with real SEC contact details")
    base = base.resolve()
    if base == repo or repo in base.parents:
        p.error("Download directory must be outside repository")
    base.mkdir(parents=True, exist_ok=True)
    targets = [base / (s["id"] + ".html") for s in d["sources"]]
    log = base / "acquisition-log.json"
    if log.exists() or any(t.exists() for t in targets):
        p.error("Refusing to overwrite downloads or log")
    acquired = []
    try:
        for s, target in zip(d["sources"], targets):
            req = urllib.request.Request(s["sec_url"], headers={"User-Agent": a.user_agent})
            with urllib.request.urlopen(req, timeout=60) as r:
                data, final_url = r.read(), r.geturl()
            target.write_bytes(data)
            acquired.append(dict(id=s["id"], requested_url=s["sec_url"], final_url=final_url,
                acquired_at_utc=datetime.now(timezone.utc).isoformat(),
                bytes=len(data), sha256=sha(data)))
            time.sleep(0.25)
    finally:
        log.write_text(json.dumps(acquired, indent=2) + "\n")

soups = {}
for s in d["sources"]:
    raw = (base / (s["id"] + ".html")).read_bytes()
    assert sha(raw) == s["sha256"], s["id"] + " original hash mismatch"
    soups[s["id"]] = BeautifulSoup(raw, "html.parser")
for e in d["excerpts"]:
    soup, loc = soups[e["source_id"]], e["locator"]
    if e["kind"] == "paragraph":
        matches = [x for x in soup.find_all(["div", "p"])
            if not x.find(["div", "p", "table"]) and loc["anchor"] in text(x)]
        assert len(matches) == loc["matches"], e["id"]
        raw = text(matches[loc["occurrence"] - 1])
        assert sha(raw.encode()) == e["original_paragraph_sha256"], e["id"]
        assert all(x in raw for x in e.get("claim_anchors", {}).values()), e["id"]
    else:
        table = soup.find_all("table")[loc["table"] - 1]
        assert loc["anchor"] in text(table), e["id"]
        if "separate_corporate_column_anchor" in e:
            assert e["separate_corporate_column_anchor"] in text(table), e["id"]
        values = []
        for saved in e["rows"]:
            row = table.find_all("tr")[saved["row_index_1based"] - 1]
            cells = [text(c) for c in row.find_all(["td", "th"], recursive=False)]
            cells = [c for c in cells if c]
            selected = [cells[i] for i in saved["source_cell_indexes_0based"]]
            assert selected == saved["cells"], e["id"]
            values.append(selected)
        payload = json.dumps(values, ensure_ascii=False, separators=(",", ":")).encode()
        assert sha(payload) == e["excerpt_sha256"], e["id"]
known = {e["id"] for e in d["excerpts"]} | {s["id"] for s in d["sources"]}
claims = 0
for item in d["input_claim_map"]:
    data = (repo / item["path"]).read_bytes()
    assert sha(data) == item["sha256"], item["path"] + " changed after review"
    lines = data.decode().splitlines()
    for c in item["claims"]:
        assert sha(lines[c["line"] - 1].encode()) == c["line_sha256"], c
        assert set(c["evidence"]) <= known, c
        assert all(ref.startswith("R" + str(d["input_claim_map"].index(item) + 1))
            for ref in c["evidence"]), "Evidence from wrong disclosure round"
        claims += 1
assert not d["unsupported_input_claims"]
print("Verified", len(d["sources"]), "originals,", len(d["excerpts"]),
      "source selections and", claims, "input paragraph mappings")
```
