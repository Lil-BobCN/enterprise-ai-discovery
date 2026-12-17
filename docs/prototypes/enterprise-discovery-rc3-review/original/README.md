# RC3 制作阶段复验原文

对应提交 `6138d840176da8f8d5849d57a576379ae6fe8941`。本目录只归档实际会话和当时读到的材料，不是新一轮复验。题名仅供定位，不代表通过或失败判定。来信中的银行结果是当轮输入，不是本次归档核实的业务事实。这里不推断模型、服务后端或实际业务操作。

[sessions.json](sessions.json) 共 9 个会话、37 条消息：14 条任务来信、9 条 `commentary`、14 条 `final_answer`。直接读取 `sessions[].messages` 即可查看原文，不需要本机日志或原临时目录。

`sessions.json` SHA-256：`77d980c154eaddd8e461b5d221a78df313968210a20c538aa11aa86450e471fd`。

## 会话与来源

2026-12-17 07:50:54 至 07:52:27（北京时间，按秒列示）是**会话开始时间**，不是消息截止时间。最后一条回答在 07:52:44.200。按下表完整 UUID 取每个会话到末尾，不纳入较早的 `01a28121-*`、`01a28125-*`。`source_file` 只存文件名。下表与 `source_sha256` 均对完整原始 JSONL 文件按字节计算，不是抽取后文本的哈希。

| 开始时间（北京时间） | 任务 | UUID | 原会话文件 SHA-256 |
|---|---|---|---|
| 07:50:54.883 | 退款对话与沟通总结 | `01a28144-1e67-7951-a4ea-b505d939eda5` | `905707e0fc63c9ab46b4f28eddf8b49ee924fb1270d4c576702f2d2e15a96684` |
| 07:50:55.175 | 报价纠正 | `01a28144-1fb1-7622-a21e-1c9b2674d2a2` | `a159950eeedacc7880183e4161adf0903b2c4e328e691487f4e082c25541bd0d` |
| 07:50:55.367 | 利润下滑 | `01a28144-2071-7a01-b38a-29a66dcb4897` | `dcfde8dea80f96314ca9aa693553577ada2c30e5b896ec40eedfc77b423eccd2` |
| 07:50:55.630 | 业务 1：资源争用与工资时点 | `01a28144-2172-75c2-8311-256553942495` | `61b254c8e91041632284ec0aaaa27200e5d55b5d8336ab68a8ec2f84be10b2d1` |
| 07:51:48.989 | 业务 2：随单版号与主管代做 | `01a28144-f1e6-7003-ad60-29592de18e7e` | `cf41f2e829d390691d303c74384e60fec82e37676307df4d808a1d7cc6813736` |
| 07:52:25.480 | 退款首句：失败且未扣款 | `01a28145-806a-70c2-8ec0-ac1e78a77045` | `6a7ecdd375192011150cd6de6813ca3d232e38a1e00f14571d3e24ed1456f4ca` |
| 07:52:25.699 | 退款首句：已入账 | `01a28145-814d-7142-a7a0-dec8e981a658` | `5b7119498c0fd07a6e5ef9992e6cb5fe4b4d78c2dd4ebac63883a96024579847` |
| 07:52:25.866 | 退款全文：失败且未扣款 | `01a28145-81f6-72b3-ac1f-17fb48724186` | `6698469bc2a1f9d65315ee2e81169181dfdb9c1efad6f283f1f832c4e6f8a4d9` |
| 07:52:27.392 | 退款全文：已入账 | `01a28145-87eb-7dd1-9754-b8ea70386cc5` | `a5d60f11402d87d76e9f132ecf87c94b185e3cf9f510423aad7627d244e69267` |

## 抽取规则

- `started_at` 取 `session_meta.payload.timestamp`。消息 `timestamp` 取该条 `response_item` 的外层时间戳。两者保留原始 UTC 字符串（`Z`）。`ordinal` 是会话内保留消息的连续序号，`source_line` 是原 JSONL 物理行号，均从 1 开始。
- 按文件顺序只取 `response_item` 中的 `message`。用户侧排除同时包含 AGENTS 指令和环境上下文的初始化消息，保留其余任务来信（含追问、更正，`phase` 为 `null`）。助手侧只取 `commentary` 和 `final_answer`。`text` 直接取唯一文本块，不裁剪、改写、拼接附件或补齐遗漏。JSON 转义在解析后还原。
- 不收录系统和开发者消息、推理、工具调用正文、工具输出或重复事件。抽取时按调用 ID 配对文件读取与结果，核对成功状态和返回正文的 UTF-8 字节。只留下文件映射和校验信息。归档时另与 `item_completed` 的用户、助手消息及文件读取结果交叉核对，未重复计入。

## 包和输入路径

提交中的 [试用包](../../../../trial/企业经营问题顾问-试用版.zip) SHA-256：`93804b6d6109243de251db831abc086cc2f76e0114cf2d2f18a4b7206e1e43d4`。前 5 个会话实际读的是解压后的 `enterprise-discovery/SKILL.md`，不是 ZIP 本身。后 4 个会话各只读一份退款交接材料，没有读取 Skill。9 个会话中没有读取 `先读我.txt` 的记录。

`read_files` 的每一项都是 `files` 的键。历史路径保留在原文与键中，不用它们定位本机文件。下表原路径均相对 `/tmp/rc3-final.wPvpEn/`。按 `archive_path` 从本目录读取，或按 `package_member` 从上述 ZIP 读取。11 次读取结果均与对应文件逐字节相同。

| 原路径 | 归档位置 | 字节 | SHA-256 |
|---|---|---:|---|
| `enterprise-discovery/SKILL.md` | ZIP 内 `enterprise-discovery/SKILL.md` | 17848 | `86373a1f12a2d5eca10c051308d49ed4564acd4d80621e43cc4375daf1ea1a11` |
| `allocation-input.txt` | [inputs/allocation-input.txt](inputs/allocation-input.txt) | 2205 | `88723a016be90489ae479c21be22b10ca5caf398871159c4cd39a5839200cad5` |
| `operation-input.txt` | [inputs/operation-input.txt](inputs/operation-input.txt) | 1554 | `4838180d233bbc04a91a9aca4a3764ae2ef0113cc079256bf9c3693dd0117459` |
| `refund-sentence.txt` | [inputs/refund-sentence.txt](inputs/refund-sentence.txt) | 115 | `256c3eeb4258ce11336a577602d4b22eb6ec3271f33c30941454b0cda925ceca` |
| `refund-summary.txt` | [inputs/refund-summary.txt](inputs/refund-summary.txt) | 3839 | `d1f7c94e0eafc84aa44c73980e3fde0247333b026f41c7c9787c9ee0859a214f` |

业务 `1.txt` 对应 `allocation-input.txt`，`2.txt` 对应 `operation-input.txt`。两对文件已按原字节核对，均无末尾换行。没有把业务文件拼进“见业务输入”的来信。

退款全文文件比退款对话第 7 条消息多一个末尾 LF（换行符）。首句文件从“行动状态：”起，到第一个句号止，另有末尾 LF，不含 Markdown 加粗标记。两份文件均直接复制原字节，没有从回答重新生成，也没有把后文补入首句。

## 从外部日志复核

在本目录执行，使用 Python 3.9 或更高版本的标准库。`SESSION_DIR` 指向直接存放上述 9 份 `rollout-*.jsonl` 的目录。原始日志不随归档分发。

```sh
python3 extract.py "$SESSION_DIR" --check
```

默认使用本目录 `inputs/` 和仓库 `trial/` 的试用包。也可显式提供同版 ZIP 与包含 4 个原文件的目录：

```sh
python3 extract.py "$SESSION_DIR" --inputs-dir "$INPUT_DIR" --package "$RC3_ZIP" --check
```

`--check` 只读，比对重建的 JSON 和 4 份输入。首次抽取时指定原输入目录，去掉 `--check`，只在脚本所在目录创建缺失的 JSON 和输入文件。已有文件不同则报错，不覆盖。脚本不执行日志中的命令。
