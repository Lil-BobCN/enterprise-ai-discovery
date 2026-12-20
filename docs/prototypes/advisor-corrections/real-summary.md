# 实答摘要与审计

三种做法均用 `docs/advisor-review/entry.py`，本地代理、独立临时目录、连续同一会话完成。每种做法 7 轮，包含酒店未知/报价/洗涤包干、暂缓、货运旁题和回到酒店的付款更正。完整 JSON 原件在 `sessions/real/`，其中含每轮输入、响应、CLI 审计和原始哈希。

- `plain.json` 现版：未加入回查或记笔记提示。
- `recheck.json` 临用回查：开场仅给行为要求，实际是否回查以审计和答复为准。
- `notes.json` 按问题记：开场仅给行为要求，实际是否记录或查到以审计和答复为准。

这些是开发环境实答，不是目标应用验收。原始失败、中断和未触发记录在每轮 `report` 的 `errors`、`timeout`、`nonmessage_items` 和 `audit` 字段。
