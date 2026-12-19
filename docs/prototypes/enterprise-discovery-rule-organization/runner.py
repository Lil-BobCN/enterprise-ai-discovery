"""仅在本轮已有额度获准后运行。每个样本单独使用 codex exec，记录时删去会话编号。"""
import concurrent.futures, sys, threading, time, shutil, json, subprocess
from pathlib import Path
import entry
from preflight import check, utc, digest, config, audit_routes, CATALOG, PROVIDER, MODEL, BASE
from prepare import HERE

stop = threading.Event()
sessions = HERE/"sessions"
read = lambda p: json.loads((HERE/p).read_text())
def write(p, data):
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")

def contents(directory):
    return {str(p.relative_to(directory)):digest(p.read_bytes()) for p in directory.rglob("*") if p.is_file()}

def valid(a, prompts):
    return (a["found"] and a["inputs_match"] and a["model"]==[MODEL] and a["effort"]==["max"]
      and a["turns"]==len(prompts) and a["same_workdir"] and not a["injected_markers"]
      and a["cli_version"]=="0.179.0" and a["subagents"]==["disabled"] and not a["compactions"]
      and a["provider"]=="custom" and a["logged_prompt_hashes"]==list(map(digest,prompts)))

def collect(tid, before):
    # 本地代理可能晚于 CLI 写入日志。按会话等，绝不按共享时间窗计数。
    for i in range(25):
        rows = audit_routes(tid)
        if len(rows)>before: break
        time.sleep(0.4)
    return rows

def good(routes):
    return bool(routes) and all((r["provider_id"],r["request_model"],r["model"],r["status_code"])
        ==(PROVIDER,MODEL,"deepseek-flash",200) for r in routes)

def one(row):
    if stop.is_set(): return
    root = entry.new_space()
    out = sessions / ("%03d.json" % row["slot"])
    item = dict(row, started=utc(), turns=[],stop="未完成",routes=[])
    try:
        group = row["group"]
        bundle = HERE/"variants"/group
        if group=="core":
            shutil.copytree(bundle/"rules",root/"work/rules")
        start_files = contents(root/"work")
        item["work_files"] = start_files
        prefix = "" if group=="direct" else (bundle/"SKILL.md").read_text()+"\n"+entry.PREFIX
        item["startup_bytes"]=len(prefix.encode())
        tid, prompts = None,[]
        end = min(deadline,time.monotonic()+600)
        for t, user in enumerate(cases[row["case"]],1):
            remaining = end-time.monotonic()
            if stop.is_set() or remaining<=0:
                item["stop"] = "整轮暂停" if stop.is_set() else "达到时限"
                break
            if digest(CATALOG.read_bytes())!=meta["catalog_sha256"]:
                item["stop"]="模型目录变化，暂停复核"
                stop.set()
                break
            prompt = (prefix if t==1 else "")+user
            thread, report=entry.turn(root,CATALOG,BASE,config()["experimental_bearer_token"],
                   prompt,prompts,root/"private"/str(t),tid,min(180,remaining))
            prompts.append(prompt)
            report["user"]=user
            item["turns"].append(report)
            previous = len(item["routes"])
            item["routes"]=collect(thread,previous) if thread else []
            report["request_range"]=[previous,len(item["routes"])]
            if not thread or (tid and thread!=tid) or not good(item["routes"][previous:]):
                item["stop"]="实际路由、状态或会话未能核验"
                stop.set()
                break
            tid=thread
            if report["timeout"] or report["exit"]!=0 or report["errors"] or not report["messages"]:
                item["stop"]="超时" if report["timeout"] else "运行失败"
                break
            if not valid(report["audit"],prompts) or contents(root/"work")!=start_files:
                item["stop"]="输入、配置或会话隔离异常"
                stop.set()
                break
            write(out,item)
        else:
            item["stop"]="脚本结束"
    except Exception as exc:
        item["stop"]="技术异常 "+type(exc).__name__
        stop.set()
        raise
    finally:
        item["ended"]=utc()
        write(out,item)
        print(row["slot"],item["stop"],len(item["turns"]),len(item["routes"]),flush=True)
        shutil.rmtree(root)

if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1]!="--run-approved":
        sys.exit("只核对材料可用 verify.py。正式运行须有本轮额度授权。")
    subprocess.run([sys.executable,"-B",str(HERE/"verify.py"),"--sealed"],check=True)
    cases,order=read("inputs.json"),read("order.json")
    meta=check()
    expected=read("preflight.json")
    assert {k:v for k,v in meta.items() if k!="utc"}=={k:v for k,v in expected.items() if k!="utc"}
    sessions.mkdir(exist_ok=False)
    write(HERE/"run-start.json",meta)
    deadline=time.monotonic()+240*60
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        for i in range(0,len(order),5):
            if stop.is_set() or time.monotonic()>=deadline: break
            list(pool.map(one,order[i:i+5]))
    write(HERE/"run-end.json",check())
