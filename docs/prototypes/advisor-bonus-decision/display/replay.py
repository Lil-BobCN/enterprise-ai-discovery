"""Run the real Codex TUI against a gated, loopback-only Responses stream on macOS."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Event, Thread
import datetime, json, platform, shlex, subprocess, sys, tempfile, time

HERE = Path(__file__).resolve().parent
# Same local display fixture as 72f33081. Feed just the two published messages.
source = json.loads((HERE.parent/'raw/desk44A.json').read_text())['rows'][0]
assert source['ok']
messages = source['turn']['messages']
MESSAGES = [messages[0], messages[-1]]
assert [m['phase'] for m in MESSAGES] == ['commentary','final_answer']
WIDTH, HEIGHT = 104, 44
MODEL = "ccs-deepseek/deepseek-flash"
PROMPT = "查看发奖答复"
def dump(file, obj):
    file.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def run(out, root, final_only):
    out.mkdir()
    (root/'temp').mkdir()
    start = time.monotonic()
    env = dict(HOME=str(root), CODEX_HOME=str(root/".codex"), PATH="/opt/homebrew/bin:/usr/bin:/bin",
               LANG="en_US.UTF-8", SHELL="/bin/sh", TERM="xterm-256color", TMPDIR=str(root/'temp'))
    def cmd(*args):
        return subprocess.check_output(args, env=env, cwd=root, text=True)
    def tmux(*args):
        return cmd("tmux", "-S", str(root/"socket"), "-f", "/dev/null", *args)
    data = dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(), platform=platform.platform(),
                tmux=cmd("tmux","-V").strip(), width=WIDTH, height=HEIGHT, prompt=PROMPT, model_label=MODEL,
                final_only=final_only, events=[])
    def record(event, **kw):
        data["events"].append(dict(ms=round((time.monotonic()-start)*1000, 3), event=event, **kw))
        print(data["events"][-1], flush=True)
    gates = [Event() for _ in range(5)]
    sent = [Event() for _ in gates]
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass
        def do_POST(self):
            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path != "/v1/responses" or any(e["event"]=="request" for e in data["events"]):
                self.send_error(404)
                return
            assert request["stream"] and request["model"] == MODEL
            assert PROMPT in str(request["input"]) and "我先核对" not in str(request["input"])
            record("request", path=self.path)
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            def emit(kind, **kw):
                chunk = json.dumps(dict(type="response."+kind, **kw), ensure_ascii=False)
                self.wfile.write(("data: " + chunk + "\n\n").encode())
                self.wfile.flush()
            response = dict(id="resp_local", status="in_progress", output=[])
            emit("created", response=response)
            for j, msg in enumerate(MESSAGES):
                if final_only and j == 0:
                    continue
                i = j - int(final_only)
                if not gates[2*j].wait(15):
                    return
                item = dict(type="message", id=f"msg_{i}", role="assistant", phase=msg["phase"],
                            status="in_progress", content=[])
                emit("output_item.added", output_index=i, item=item)
                emit("content_part.added", output_index=i, item_id=item["id"], content_index=0,
                     part=dict(type="output_text", text="", annotations=[]))
                record(msg["phase"]+".release")
                emit("output_text.delta", output_index=i, item_id=item["id"], content_index=0, delta=msg["text"])
                sent[2*j].set()
                if not gates[2*j+1].wait(15):
                    return
                body = dict(type="output_text", text=msg["text"], annotations=[])
                emit("output_text.done", output_index=i, item_id=item["id"], content_index=0, text=msg["text"])
                emit("content_part.done", output_index=i, item_id=item["id"], content_index=0, part=body)
                item.update(status="completed",content=[body])
                emit("output_item.done", output_index=i, item=item)
                response["output"].append(item)
                record(msg["phase"]+".done")
                sent[2*j+1].set()
            if gates[4].wait(15):
                response.update(status="completed")
                emit("completed", response=response)
                record("response.completed")
                sent[4].set()
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        port = server.server_port
        Thread(target=server.serve_forever,daemon=True).start()
        (root/".codex").mkdir()
        (root/"work").mkdir()
        (root/".codex/config.toml").write_text(f'''model_provider = "replay"
model = "{MODEL}"
check_for_update_on_startup = false
[model_providers.replay]
name = "Replay"
base_url = "http://127.0.0.1:{port}/v1"
wire_api = "responses"
requires_openai_auth = false
[analytics]
enabled = false
[feedback]
enabled = false
[projects."{root}/work"]
trust_level = "trusted"
''')
        (root/"guard.sb").write_text(f'''(version 1)
(allow default)
(deny network*)
(allow network-outbound (remote ip "localhost:{port}"))
(allow network* (local unix-socket) (remote unix-socket))
(deny file-read* (subpath {json.dumps(str(Path.home()))}))
''')
        guard = ["/usr/bin/sandbox-exec", "-f", str(root/"guard.sb")]
        data["codex"] = cmd(*guard, "codex", "--version").strip()
        launch = [*guard, "codex","--no-daemon","--no-alt-screen","-s","read-only","-a","never",PROMPT]
        tmux("new-session","-d","-x",str(WIDTH),"-y",str(HEIGHT),"-c",str(root/"work"),
             "exec "+shlex.join(launch))
        try:
            tmux("set-option","-s","set-clipboard","off")
            tmux("set-option","-s","copy-command","")
            def pane():
                return tmux("capture-pane", "-p")
            def screen(label):
                rows = pane().splitlines()
                dump(out / (label+".json"), rows)
                record(label)
                return rows
            def await_match(f):
                for _ in range(140):
                    if f():
                        return
                    time.sleep(.05)
                print(pane())
                raise RuntimeError("Timed out while waiting for the TUI")
            def release(index):
                gates[index].set()
                if not sent[index].wait(4):
                    raise RuntimeError("No stream event")
                time.sleep(.75)
            await_match(lambda: any(e["event"]=="request" for e in data["events"]))
            screen("before")
            if not final_only:
                release(0)
                screen("first-delta")
                release(1)
                await_match(lambda: "我先核对" in pane())
                screen("before-final")
                tmux("copy-mode")
                tmux("send-keys","-X","search-backward","我先核对")
                tmux("send-keys","-X","select-line")
                tmux("send-keys","-X","cursor-down")
                tmux("send-keys","-X","copy-selection-and-cancel")
                copied = tmux("save-buffer","-")
                record("copied", text=copied)
                assert "我先核对" in copied and "截止时间" in copied
            release(2)
            screen("final-delta")
            release(3)
            screen("final-done")
            release(4)
            await_match(lambda: "88%" in pane())
            screen("complete")
            if "f2 to view" in pane():
                tmux("send-keys","F2")
                time.sleep(.25)
                screen("warning")
            dump(out/"run.json",data)
        finally:
            subprocess.run(["tmux","-S",str(root/"socket"),"kill-server"],env=env,cwd=root,check=False)
            server.shutdown()

if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=False)
    for name in ("both", "only-final"):
        with tempfile.TemporaryDirectory(dir="/private/tmp",prefix="award-") as root:
            run(out / name, Path(root), name == "only-final")
