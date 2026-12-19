"""只查模型目录和路由元数据。模型生成只允许 runner.py 中的 Codex CLI。"""
import datetime, hashlib, json, pathlib, shutil, sqlite3, subprocess, tomllib, urllib.request
from contextlib import closing
HOME = pathlib.Path.home()
MODEL = "ccs-deepseek/deepseek-flash"
PROVIDER = "93dc6e03-d28f-492b-9824-40962ac2f007"
CATALOG = HOME / ".codex/cc-switch-model-catalog.json"
CLI = "codex-cli 0.179.0"
BASE = "http://127.0.0.1:15721/v1"

def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")

def digest(data):
    return hashlib.sha256(data.encode() if isinstance(data,str) else data).hexdigest()

def connection():
    return sqlite3.connect((HOME/".cc-switch/cc-switch.db").as_uri()+"?mode=ro",uri=True,timeout=8)

def config():
    provider = tomllib.loads((HOME/".codex/config.toml").read_text())["model_providers"]["custom"]
    assert provider["base_url"] == BASE and provider["wire_api"] == "responses"
    return provider

def audit_routes(tid):
    with closing(connection()) as db:
        db.row_factory = sqlite3.Row
        return [dict(r) for r in db.execute("""select provider_id,model,request_model,status_code,input_tokens,
            output_tokens,cache_read_tokens,created_at from proxy_request_logs
            where app_type='codex' and session_id in (?,?) order by created_at,rowid""",(tid,"codex_"+tid))]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**kw):
        return None

def check():
    cli = subprocess.check_output(["codex","--version"],text=True).strip()
    assert cli == CLI
    catalog = CATALOG.read_bytes()
    item, = [m for m in json.loads(catalog)["models"] if m["slug"]==MODEL]
    assert "V4.1 Flash" in item["display_name"]
    assert "max" in [x["effort"] for x in item["supported_reasoning_levels"]]
    config()
    with closing(connection()) as db:
        row, = db.execute("select settings_config from providers where id=? and name='DeepSeek' and app_type='codex'",(PROVIDER,)).fetchone()
    upstream = json.loads(row)
    settings = tomllib.loads(upstream["config"])
    prov = settings["model_providers"][settings["model_provider"]]
    assert prov["base_url"] == "https://api.deepseek.com" and prov["wire_api"]=="responses"
    assert settings["model"]=="deepseek-flash"
    url = "https://api.deepseek.com/v1/models"
    request = urllib.request.Request(url,headers={"Authorization":"Bearer "+upstream["auth"]["OPENAI_API_KEY"]})
    with urllib.request.build_opener(NoRedirect).open(request,timeout=20) as resp:
        m, = [r for r in json.load(resp)["data"] if r["id"]=="deepseek-flash"]
    badge = m["client_metadata"]["deepseek-harness"]["badge"]["text"]
    assert m["name"]=="DeepSeek-V4.1-Flash" and badge=="1214" and "max" in m["effort"]["supported_levels"]
    return dict(utc=utc(), cli=cli, cli_sha256=digest(pathlib.Path(shutil.which("codex")).read_bytes()),
        catalog_sha256=digest(catalog),model=MODEL,display=item["display_name"],effort="max",
        provider_id=PROVIDER,provider="DeepSeek",wire=prov["wire_api"],metadata_url=url,
        upstream_id=m["id"],upstream_name=m["name"],badge=badge,efforts=m["effort"],
        context_window=m["context_window"],scope="模型目录和本机转发配置。每次生成另按会话核对代理记录，不据此推定隐藏版本。")

if __name__=="__main__":
    print(json.dumps(check(),ensure_ascii=False,indent=2))
