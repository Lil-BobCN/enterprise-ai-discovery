"""只读检查 #72 的直接子任务。认领前仍需核对前置结论和本票最新状态。"""
import json
import re
import subprocess

QUERY = """
query {
  repository(owner:"Lil-BobCN", name:"enterprise-ai-discovery") {
    issue(number:72) {
      state
      subIssues(first:100) {
        totalCount
        nodes {
          number title state body
          assignees(first:1) { totalCount }
          labels(first:30) { nodes { name } }
          blockedBy(first:100) { totalCount nodes { number state } }
        }
      }
    }
  }
}
"""


def candidates(phase):
    children = phase["subIssues"]
    if phase["state"] != "OPEN":
        return
    if children["totalCount"] != len(children["nodes"]):
        raise SystemExit("子任务未取全，请打开 #72 核实。")
    for task in sorted(children["nodes"], key=lambda item: item["number"]):
        labels = {label["name"] for label in task["labels"]["nodes"]}
        if task["state"] != "OPEN" or task["assignees"]["totalCount"]:
            continue
        if "ready-for-agent" not in labels or "wayfinder:map" in labels:
            continue
        deps = task["blockedBy"]
        if deps["totalCount"] != len(deps["nodes"]):
            raise SystemExit(f"#{task['number']} 依赖未取全，请手动核对。")
        if any(item["state"] != "CLOSED" for item in deps["nodes"]):
            continue
        if re.search(r"^\s*Blocked by\s*[:：]", task["body"], re.I | re.M):
            print(f"#{task['number']} 有正文依赖，需逐项核实，暂不列入。")
            continue
        yield task


def main():
    try:
        result = subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + QUERY], text=True)
        response = json.loads(result)
        if response.get("errors"):
            raise ValueError("GitHub 返回不完整的结果")
        tasks = list(candidates(response["data"]["repository"]["issue"]))
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f"无法核实地图 #72。请检查 gh 登录、仓库权限和网络。{exc}") from exc
    if not tasks:
        print("未找到符合条件的任务。请查看 #72 的最新决定。")
        return
    print("以下任务开放、无人认领、没有未关闭的原生依赖。认领前仍须核对前置结论。")
    for task in tasks:
        print(f"#{task['number']}  {task['title']}")


if __name__ == "__main__":
    main()
