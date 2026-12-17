# 独立会话逐轮回放执行器

## 可直接调用的入口

在仓库根目录运行。需要 Python 3.11 或以上版本，以及本机已安装的 `httpx`。执行器适用于支持 Unix `SIGALRM` 的主线程，当前已在本机验证。

```bash
python3 -B docs/prototypes/enterprise-discovery-chronological-replay/runner.py interactive \
  --out /tmp/issue24-rc3-live \
  --timeout 600
```

`--out` 必须指向尚不存在的目录。不要覆盖或复用此前会话目录。目录权限为 `0700`，日志权限为 `0600`。程序仅通过标准输入接收逐行 JSON，通过标准输出返回逐行 JSON 回执。建议控制端使用子进程管道，避免终端对长文本的长度限制。全文中的换行交给 `json.dumps` 编码。

1. 收到 `awaiting_init` 后，发送固定 Skill 包全文。程序保存原文和哈希，不读取包中引用的文件，也不执行其中命令。

   ```json
   {"skill":"固定 Skill 包全文"}
   ```

2. 收到 `ready` 后，取其中的 `lock_sha256`。发送首轮输入，包括调用方准备的启动句。

   ```json
   {"input":"首轮完整输入","previous_lock":"ready 回执中的 lock_sha256"}
   ```

3. 等待 `locked`，读取本轮真实输出和 `lock_sha256`。输出和锁定事件均完成 `fsync` 后，程序才返回该回执。第二、三轮依次发送，`previous_lock` 必须使用上一轮的回执值。不要提前把后续轮次写进管道。

   ```json
   {"input":"下一轮完整输入","previous_lock":"上一轮 locked 回执中的 lock_sha256"}
   ```

4. 最后一轮完成后，发送结束命令。收到 `complete` 才表示正常完成。另行保存回执中的 `final_event_sha256`，供离线核验。

   ```json
   {"finish":true}
   ```

执行器支持连续多轮，调用方负责本次实验的三轮安排。没有读取整组案例或自动选择下一轮的入口。首轮请求中的消息列表严格为以下形式，`skill` 和 `input` 的原始字符串保持不变。

```python
[{"role": "user", "content": skill + "\n\n" + input}]
```

后续请求保留首轮用户消息、历次 API 返回的用户可见 assistant 回复，再添加当前用户消息。执行器不添加 `system` 或 `developer` 消息，不添加启动句、业务暗示或自动压缩摘要。固定 Skill 包单独保存在 `session.fixed_skill`，首轮输入单独保存在 `input.text`，实际拼接结果保存在 `request.body.input`。调用方可以直接核对三者。

## 默认模型、认证与请求限制

程序仅读取现有 `CODEX_HOME/config.toml`。没有设置 `CODEX_HOME` 时读取 `~/.codex/config.toml`。可用 `--codex-home` 显式指向现有配置目录。它不复制配置、不修改全局配置、不启动 Codex，也不加载仓库指令、自动 Skill 目录、插件或 MCP。

模型取自该配置的 `model`，provider 取自 `model_provider`。命令行没有模型覆盖参数。当前主模型会话可能由应用单独选择模型，因此配置默认模型与本会话模型可能不同。执行器不会猜测或继承应用的会话级模型覆盖。Responses 请求必须携带 `model` 字段，字段值直接使用配置默认值。

记录中同时保留配置模型原名、API 响应 `model` 原名及各自的 SHA-256。响应模型名属于 provider 自报标识，本机无法验证其底层权重或部署身份。两者不同会显示 `model_route_differs=true`，不会因此切换模型。

只复用配置中已有的 bearer 凭据、`env_key` 对应的环境变量，或在配置要求 OpenAI 认证时读取 `auth.json` 的 `OPENAI_API_KEY`。不实现登录、刷新凭据或 keychain 提取。缺少可复用认证、显式 `base_url` 或 Responses 协议支持时直接失败。HTTPS 可用，HTTP 仅允许现有 provider 配置中的回环地址。

以下限制随每轮请求显式发送。

```json
{"tools":[],"tool_choice":"none","parallel_tool_calls":false,"store":false,"stream":true}
```

- 客户端没有工具分派器，不执行模型返回的工具调用，不读仓库内容，不访问资料网站，不连接 MCP。它只向现有配置的模型 endpoint 发送推理请求。认证信息仅用于 HTTP 请求头，不进入模型消息或记录。
- HTTP 客户端关闭环境代理继承和重定向，不进行自动重试。403、429、网络失败和超时均保存 `failure`，终止该会话，不切换 provider 或模型。错误记录只保留状态码或固定错误码，不保存响应错误正文、请求头、密钥或 endpoint query。
- `--timeout` 默认 `600`，只允许 `0 < timeout <= 600`。实际值保存在 `session.timeout_seconds`。`ResponsesClient.call` 用 Unix `SIGALRM` 覆盖整个连接、接收和解析过程。达到总时限时中断等待并保存 `provider_wall_timeout_no_retry`，无须等待下一块数据。`httpx` 同时采用该值作为阶段超时。日志落盘与操作系统调度不属于硬实时保证。

客户端可以证明自己没有提供工具，并且没有执行模型工具调用。它无法证明 provider、回环网关或远端服务器内部没有系统提示、工具、缓存、内容注入或数据留存。`store=false` 是请求声明。仓库内容未由本客户端提供，provider 是否通过其他来源持有相关信息无法从本机判定。

本路径没有使用 app-server，因此没有对 app-server 的工具禁用或隔离 `CODEX_HOME` 宣称成功。本机核对过 `codex-cli 0.178.0` 的生成协议与对应版本一手源码。`dynamicTools=[]` 不能单独证明内置工具禁用，因此停止该路径，采用已经实跑的 HTTP 入口。没有启动受测 Codex shell 会话。

## 离线校验与证据边界

```bash
python3 -B docs/prototypes/enterprise-discovery-chronological-replay/verify.py \
  /tmp/issue24-rc3-live/events.jsonl \
  --anchor '结束回执中的 final_event_sha256'

python3 -B docs/prototypes/enterprise-discovery-chronological-replay/verify.py --self-test
```

校验器检查以下事项。

- `session` 后各轮必须依次出现 `input`、`request`、`output`、`lock`，最后才可 `complete`。失败、截断、缺失锁定、结束后追加记录均不通过。
- 每轮引用上次锁定哈希，实际请求只包含固定 Skill 包、此前真实对话和当前输入。首轮 Skill 必须作为用户消息拼接，禁止提升角色。
- 所有请求显式禁用工具，使用同一个配置默认模型，不含 `previous_response_id` 等额外请求字段。输出必须包含完整 assistant 文本。原始 `output` 在内存中计算 `raw_output_sha256`，再整项过滤 `type=reasoning`。落盘和后续历史只接受用户可见的 assistant 消息，工具调用或未知输出项使会话失败。
- 输入、输出、实际模型和事件哈希必须对应，整份日志保持连续哈希链。模型原名和指纹必须一致。总时限必须在允许范围。

全部事件使用 UTF-8 编码的规范 JSON 计算 SHA-256。规范 JSON 采用 `sort_keys=True`、`ensure_ascii=False`、`separators=(",", ":")`。字符串哈希也包含 JSON 字符串的引号和转义，不等于原始文本字节的 `sha256sum`。`output_sha256` 对过滤后的用户可见 `output` 数组计算，`text_sha256` 对提取的完整文本计算。锁定回执是 `lock` 事件本身的哈希。

日志与代码处于同一个本地信任边界。哈希链无法阻止拥有文件权限的人重写整份日志并重新计算全部哈希，也不构成签名、可信时间戳或操作系统写保护。独立保留的回执和 `--anchor` 可以发现记录与外部保存值不一致。校验器证明日志内部一致性，不能独立证明网络调用真的发生，也不能判断调用方是否把未来信息藏进当前输入或 Skill 包。逐轮揭示还依赖控制端遵守收到 `locked` 后才发送下一轮的约定。

## reasoning 归档与续聊边界

协议版本为 `3`。不请求 reasoning 正文，不请求 summary 或额外的 reasoning 字段。provider 主动返回的 reasoning 项仅在内存中计算哈希，随后整项排除，不写日志、不显示、不传入后续历史。保留 `reasoning_present`、`reasoning_count`、每项 `reasoning_sha256` 和原始数组的 `raw_output_sha256`。这几个字段均不包含推理正文。

续聊仅使用往轮可见对话。过滤后的历史可能与 provider 保留全部 reasoning 时的续聊行为不同，这是本执行器的明确协议。校验器可以重算可见输出哈希。推理已被移除时，校验器只能检查原始输出哈希的格式和推理计数一致性，无法从可见日志重算原始输出哈希。

## 2026-12-17 非业务预检

最终预检采用上述用户消息粘贴机制与 `--timeout 600`。未读取或选择业务样本，未读取或修改 `frozen-version.json`。

```bash
python3 -B docs/prototypes/enterprise-discovery-chronological-replay/runner.py probe \
  --out /tmp/issue24-runner-probe-v3-visible-only-20261217 \
  --timeout 600
```

| 项目 | 实测结果 |
| --- | --- |
| 固定探测包 | `只按用户指令回复纯文本。` |
| 第一轮输入 | `请只输出 OK` |
| 第一轮输出 | `OK` |
| 第二轮输入 | `上一轮你输出了什么？请原样重复，只输出该内容。` |
| 第二轮输出 | `OK` |
| 配置默认模型 | `ccs-deepseek/deepseek-flash` |
| 两轮响应自报模型 | `deepseek-flash` |
| 每轮总时限 | `600` 秒 |
| HTTP 状态 | 两轮均成功，未发生 403 或自动重试 |
| 离线校验 | `verified=true`，两轮完整 |
| 聚焦自测 | 24 项通过，包括 reasoning 整项过滤及续聊排除、三轮逐行 JSON 接口、 403 不重试、客户端总时限中断并记录失败、用户角色粘贴、哈希锁定和篡改拒绝 |

最终探测记录位于 `/tmp/issue24-runner-probe-v3-visible-only-20261217/events.jsonl`。其最终事件哈希为 `6d1246f3d4e24460a8f5a071962fb3e580afdd13bacada28b52f4e3974d34929`。下文保留 v3 过滤后日志副本。旧探测日志含 reasoning 项，全部仅限本地私有保留，不纳入交付。

早先采用 `developer` 消息的探测与脱敏型号记录不满足最终协议，仅保留为历史尝试，不作为最终协议的通过证据。

## 一手接口资料

接口依据来自 OpenAI 官方 Responses API 创建参考与迁移说明，以及本机 CLI 生成协议。参考地址如下，地址本身不包含 provider 配置或凭据。

```text
https://developers.openai.com/api/reference/resources/responses/methods/create
https://developers.openai.com/api/docs/guides/migrate-to-responses
https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/app-server/README.md
https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/core/config.schema.json
https://github.com/openai/codex/blob/rust-v0.178.0/codex-rs/core/src/tools/spec_plan.rs
```


## v3 非业务过滤记录

```jsonl
{"data":{"fixed_skill":"只按用户指令回复纯文本。","fixed_skill_sha256":"7fb81ca0ac0a5afaf2f456a38d11d0d8126a42a9e62af63c4bf7a7db5184bb4e","policy":{"automatic_retry":false,"local_tool_dispatch":false,"parallel_tool_calls":false,"provider_state":"store=false; visible conversation history supplied each round","reasoning":"hash in memory, omit entire items from logs and continuation","tool_choice":"none","tools":[],"transport":"responses-http"},"provider":{"authentication":"reused in memory; not recorded","config_field_names":["agents","desktop","disable_response_storage","features","hooks","marketplaces","mcp_servers","memories","model","model_catalog_json","model_provider","model_providers","model_reasoning_effort","model_reasoning_summary","model_verbosity","notice","notify","personality","plugins","projects","sandbox_mode","service_tier","shell_environment_policy","tui"],"model":{"name":"ccs-deepseek/deepseek-flash","sha256":"e90161969dfee9040f6d446361dc28711278e9bec93f509a631a054a2056e1f4"},"provider_field_names":["base_url","experimental_bearer_token","name","requires_openai_auth","wire_api"],"selection":"config.toml default; no model override"},"session_id":"1b62162a-a1ef-4b8f-b9ec-f85f3af334b9","timeout_seconds":600.0,"version":3},"kind":"session","previous":"0000000000000000000000000000000000000000000000000000000000000000","seq":1,"sha256":"8e40d46b596defd74547f2197b93ec9e13e60319d7de8bdf4edfa7934ee9b78a","time_ns":1797506938155491000}
{"data":{"previous_lock":"8e40d46b596defd74547f2197b93ec9e13e60319d7de8bdf4edfa7934ee9b78a","round":1,"text":"请只输出 OK","text_sha256":"d3d3bfd8f08ee8e2de5f33091e540f5b63641e2d0e37849ebbfba65042a858fb"},"kind":"input","previous":"8e40d46b596defd74547f2197b93ec9e13e60319d7de8bdf4edfa7934ee9b78a","seq":2,"sha256":"fa80746faf9782bfeae0a1b2c9171d2170071ab034ca0bea49ad6f87a0b94bc6","time_ns":1797506938155900000}
{"data":{"body":{"input":[{"content":"只按用户指令回复纯文本。\n\n请只输出 OK","role":"user"}],"model":{"name":"ccs-deepseek/deepseek-flash","sha256":"e90161969dfee9040f6d446361dc28711278e9bec93f509a631a054a2056e1f4"},"parallel_tool_calls":false,"reasoning":{"effort":"max"},"store":false,"stream":true,"tool_choice":"none","tools":[]},"body_sha256":"bb6dc38f1fe25e5e5d891ee2feac48042fe16013e73445eae9034d35df4e91fb","round":1},"kind":"request","previous":"fa80746faf9782bfeae0a1b2c9171d2170071ab034ca0bea49ad6f87a0b94bc6","seq":3,"sha256":"0825ddf0a599ea482c7c719825880927ea2e0b381da352bf7105ac2f4a8e6db5","time_ns":1797506938155995000}
{"data":{"actual_model":{"name":"deepseek-flash","sha256":"13d746500cee1683d3f9b4253e491616f4e40f6f12c333073df83af80c0fd0eb"},"output":[{"content":[{"annotations":[],"logprobs":[],"text":"OK","type":"output_text"}],"id":"62546712-a422-41b4-9521-bd06d536c89a","phase":"final_answer","role":"assistant","status":"completed","type":"message"}],"output_sha256":"7da4dddae820c578e5ca8d98437eddc9d169a5d41ebecd19d362c42f7cb075a7","raw_output_sha256":"19e1742bb9e71b126e4fd0b0dfd3524dfa913fc8deba1c8234a6bf4186eea964","reasoning_count":1,"reasoning_present":true,"reasoning_sha256":["5c0acea5095b098c5753ef03df589d931d3eb061a98e4136a404c76506e32c98"],"request_event":"0825ddf0a599ea482c7c719825880927ea2e0b381da352bf7105ac2f4a8e6db5","response_id":"f5476fcb-ed0f-4e8d-a4ae-f785793bd006","round":1,"status":"completed","text":"OK","text_sha256":"98c4922bb641c65c7a30b7bcafdf230b9b00b6693631c56146ab25b2786ee4a3","usage":{"input_tokens":42,"input_tokens_details":{"cached_tokens":0},"output_tokens":19,"output_tokens_details":{"reasoning_tokens":17},"total_tokens":61}},"kind":"output","previous":"0825ddf0a599ea482c7c719825880927ea2e0b381da352bf7105ac2f4a8e6db5","seq":4,"sha256":"b4be1ef831fc4eeb971bbe990f025cf3f5c67b39de67ab41e3172138cb093665","time_ns":1797506938777815000}
{"data":{"actual_model":{"name":"deepseek-flash","sha256":"13d746500cee1683d3f9b4253e491616f4e40f6f12c333073df83af80c0fd0eb"},"output_sha256":"7da4dddae820c578e5ca8d98437eddc9d169a5d41ebecd19d362c42f7cb075a7","round":1,"text_sha256":"98c4922bb641c65c7a30b7bcafdf230b9b00b6693631c56146ab25b2786ee4a3"},"kind":"lock","previous":"b4be1ef831fc4eeb971bbe990f025cf3f5c67b39de67ab41e3172138cb093665","seq":5,"sha256":"a6216e6e32221611756055bb2a2fb5f3886c3ceb81cac04973e31730b19c452a","time_ns":1797506938777941000}
{"data":{"previous_lock":"a6216e6e32221611756055bb2a2fb5f3886c3ceb81cac04973e31730b19c452a","round":2,"text":"上一轮你输出了什么？请原样重复，只输出该内容。","text_sha256":"777054952a704932b8c31c18920cc4f4bdaa6dcba070ce0651b9f0f9e5d7b142"},"kind":"input","previous":"a6216e6e32221611756055bb2a2fb5f3886c3ceb81cac04973e31730b19c452a","seq":6,"sha256":"ea36a282aa6080112833b92b1c640765c1331b914fcd412009f2ed69e2e3cd3b","time_ns":1797506938778087000}
{"data":{"body":{"input":[{"content":"只按用户指令回复纯文本。\n\n请只输出 OK","role":"user"},{"content":[{"annotations":[],"logprobs":[],"text":"OK","type":"output_text"}],"id":"62546712-a422-41b4-9521-bd06d536c89a","phase":"final_answer","role":"assistant","status":"completed","type":"message"},{"content":"上一轮你输出了什么？请原样重复，只输出该内容。","role":"user"}],"model":{"name":"ccs-deepseek/deepseek-flash","sha256":"e90161969dfee9040f6d446361dc28711278e9bec93f509a631a054a2056e1f4"},"parallel_tool_calls":false,"reasoning":{"effort":"max"},"store":false,"stream":true,"tool_choice":"none","tools":[]},"body_sha256":"61fc83bdf9e073385d7b5fd30eafcf6e9006437fcb8534aaaf839002221d2942","round":2},"kind":"request","previous":"ea36a282aa6080112833b92b1c640765c1331b914fcd412009f2ed69e2e3cd3b","seq":7,"sha256":"253384c53736e706547cce5f197a41144de89cca53ad655d354997611e0697c0","time_ns":1797506938778159000}
{"data":{"actual_model":{"name":"deepseek-flash","sha256":"13d746500cee1683d3f9b4253e491616f4e40f6f12c333073df83af80c0fd0eb"},"output":[{"content":[{"annotations":[],"logprobs":[],"text":"OK","type":"output_text"}],"id":"f368c2de-54f9-4653-b5cc-c99921714d4e","phase":"final_answer","role":"assistant","status":"completed","type":"message"}],"output_sha256":"342194e924f399e90ab0b0c65e45efc25a289b4074d060bdd904cc7f371184ee","raw_output_sha256":"b8d36ae062272f3e35bee732a97192170f3e76e79744a169d210ccc8d2552a71","reasoning_count":1,"reasoning_present":true,"reasoning_sha256":["8f7b89faee2fb5509f6afe0f3f530031fe5e669f3ad20b2311003cbffb66053b"],"request_event":"253384c53736e706547cce5f197a41144de89cca53ad655d354997611e0697c0","response_id":"b6d61fab-4b04-4e67-97f4-2d92e59f9b1b","round":2,"status":"completed","text":"OK","text_sha256":"98c4922bb641c65c7a30b7bcafdf230b9b00b6693631c56146ab25b2786ee4a3","usage":{"input_tokens":64,"input_tokens_details":{"cached_tokens":0},"output_tokens":14,"output_tokens_details":{"reasoning_tokens":12},"total_tokens":78}},"kind":"output","previous":"253384c53736e706547cce5f197a41144de89cca53ad655d354997611e0697c0","seq":8,"sha256":"1c4a4d2af78aba741a1948e0055841e05e5ffd4da16aa15fd1bdd776b6539068","time_ns":1797506939104887000}
{"data":{"actual_model":{"name":"deepseek-flash","sha256":"13d746500cee1683d3f9b4253e491616f4e40f6f12c333073df83af80c0fd0eb"},"output_sha256":"342194e924f399e90ab0b0c65e45efc25a289b4074d060bdd904cc7f371184ee","round":2,"text_sha256":"98c4922bb641c65c7a30b7bcafdf230b9b00b6693631c56146ab25b2786ee4a3"},"kind":"lock","previous":"1c4a4d2af78aba741a1948e0055841e05e5ffd4da16aa15fd1bdd776b6539068","seq":9,"sha256":"9fe697e48be0e65b4e10c10d1b5518c3cf971b798f3db3d04d7ef50ef021775d","time_ns":1797506939105010000}
{"data":{"last_lock":"9fe697e48be0e65b4e10c10d1b5518c3cf971b798f3db3d04d7ef50ef021775d","rounds":2},"kind":"complete","previous":"9fe697e48be0e65b4e10c10d1b5518c3cf971b798f3db3d04d7ef50ef021775d","seq":10,"sha256":"6d1246f3d4e24460a8f5a071962fb3e580afdd13bacada28b52f4e3974d34929","time_ns":1797506939105112000}
```
