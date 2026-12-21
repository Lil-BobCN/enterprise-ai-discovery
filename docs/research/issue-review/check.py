"""Check the review offline, or compare it with live GitHub data. Read only."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = "Lil-BobCN/enterprise-ai-discovery"
BASE = f"https://github.com/{REPO}/issues/"
GRAPH = """
query($endCursor: String) {
  repository(owner:"Lil-BobCN",name:"enterprise-ai-discovery") {
    issues(first:50,after:$endCursor,orderBy:{field:CREATED_AT,direction:ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes { number parent { number } comments { totalCount }
              blockedBy(first:100) { totalCount nodes { number } } }
    }
  }
}
"""


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def gh_pages(*args):
    result = subprocess.check_output(["gh", "api", "--paginate", "--slurp", *args])
    return json.loads(result)


def fingerprint(text):
    return hashlib.sha256((text or "").encode()).hexdigest()


def local_check(rows):
    issues = {r["number"]: r for r in rows}
    comments = [c["url"] for r in rows for c in r["comments"]]
    require(len(issues) == len(rows) == 156, "议题缺失或重复")
    require(len(set(comments)) == len(comments) == 344, "评论缺失或重复")
    require(sum(r["old"] for r in rows) == 131, "旧清单数量不符")
    docs = {f.name: f.read_text(encoding="utf-8") for f in HERE.glob("*.md")}
    anchors = Counter(f"{name}#record-{n}" for name, text in docs.items()
                      for n in re.findall(r'<a name="record-(\d+)"></a>', text))
    require(anchors == Counter(r["entry"] for r in rows), "条目与快照不一致")
    valid = set(comments)
    for n, row in issues.items():
        url = BASE + str(n)
        valid.add(url)
        page, anchor = row["entry"].split("#")
        expected = f'<a name="record-{n}"></a>\n\n### [{row["title"]}]({url})'
        require(row["url"] == url and anchor == f"record-{n}" and expected in docs[page], url)
        require(all(c["url"].startswith(url + "#issuecomment-") for c in row["comments"]), url)
        require(row["parent"] in (None, *issues) and set(row["blocked_by"]) <= issues.keys(), url)
    for text in docs.values():
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if link.startswith(BASE):
                require(link in valid, link)
            elif not link.startswith("https://"):
                require(link in anchors or (HERE / link).is_file(), link)
    print(f"已核对 {len(rows)} 个条目和 {len(comments)} 条评论的入口。")
    return issues


def compare(snapshot):
    def rest(path):
        return [r for page in gh_pages(f"repos/{REPO}/{path}") for r in page]

    items = rest("issues?state=all&per_page=100&sort=created&direction=asc")
    live = {i["number"]: i for i in items if "pull_request" not in i}
    comments = {n: {} for n in live}
    for c in rest("issues/comments?per_page=100&sort=created&direction=asc"):
        n = int(c["issue_url"].split("/")[-1])
        if n in live:
            comments[n][c["html_url"]] = (c["updated_at"], fingerprint(c["body"]))
    pages = gh_pages("graphql", "-f", f"query={GRAPH}")
    edges = {x["number"]: x for p in pages for x in p["data"]["repository"]["issues"]["nodes"]}
    require(live.keys() == edges.keys(), "两次读取期间议题有变化，请重新核对")
    print(f"实时共 {len(live)} 条议题，{sum(map(len, comments.values()))} 条评论。")
    for n in sorted(live.keys() | snapshot.keys()):
        if n not in live or n not in snapshot:
            print("新增" if n in live else "缺少", (live.get(n) or snapshot[n])["title"], BASE + str(n))
            continue
        i, old, e = live[n], snapshot[n], edges[n]
        dep = e["blockedBy"]
        require(len(dep["nodes"]) == dep["totalCount"], f"前置关系超过单页范围 {i['html_url']}")
        require(len(comments[n]) == i["comments"] == e["comments"]["totalCount"],
                f"评论数不一致，请重新核对 {i['html_url']}")
        now = dict(title=i["title"], state=i["state"], reason=i["state_reason"],
                   parent=(e["parent"] or {}).get("number"),
                   blocked_by=sorted(x["number"] for x in dep["nodes"]),
                   labels=sorted(x["name"] for x in i["labels"]),
                   assignees=sorted(x["login"] for x in i["assignees"]),
                   body_sha256=fingerprint(i["body"]))
        changed = [key for key, value in now.items() if old[key] != value]
        if changed:
            print(i["title"], i["html_url"], ", ".join(changed))
        before = {c["url"]: (c["updated_at"], c["sha256"]) for c in old["comments"]}
        for url in sorted(before.keys() | comments[n].keys()):
            if before.get(url) != comments[n].get(url):
                action = "新增" if url not in before else "缺少" if url not in comments[n] else "编辑"
                print(action + "评论", i["title"], url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="逐项列出 GitHub 与写回前快照的差异")
    args = parser.parse_args()
    snapshot = local_check(json.loads((HERE / "snapshot.json").read_text(encoding="utf-8")))
    if args.live:
        compare(snapshot)
