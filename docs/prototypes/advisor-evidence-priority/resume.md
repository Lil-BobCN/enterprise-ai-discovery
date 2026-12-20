# DeepSeek Flash 接续记录

**充值后，原入口的文字和文件探测均通过。封存的 110 场已全部完成，另有一次按需补答。** 之前的 [GPT 阶段记录](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/2ce04dc861680ed9425a2a6a721a356f805a8f66)保留了当时尚未投放的状态。

1. [初探](probes/)、[第一次](rechecks/check1/probes/)、[第二次](rechecks/check2/probes/)和[第三次复查](rechecks/check3/probes/)的 DeepSeek 文字与只读入口均返回 402。没有业务输出，未计入重复次数。其间只完成 GPT 部分。
2. [第四次复查](rechecks/check4/probes/)分别返回“就绪”和原文件中的“蓝色杯子X71”。请求为 `ccs-deepseek/deepseek-flash`，日志为 `deepseek-flash`。CLI 0.179.0、max、工具配置、基础说明与模型目录摘要符合[事前协议](plan.md)。随即按[原清单](seal.json)的底账、按问、固定条件顺序投放各组首轮。原始 [110 份答复已单独提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/c655fc11a5aba29c90716955958dc3fd0f51f117)。没有重抽 GPT。
3. 逐份核对按问组 30 场的匿名原话。[首轮发卡记录](give-D-1.json)中只有[一份](sessions/P402-1.json)请主管核两项。等该轮[独读完成](reviews/P402-1-G.json)后，只在原会话给 R 卡。其间其他独立会话可继续评阅。[补答](sessions/P402-2.json)没有待答问题，[第二轮发卡](give-D-2.json)留空，未投第三轮。续问用的临时目录已清理。
4. 两模型均从同一个本机入口进入。模型目录中 GPT 为 `unified_exec`、DeepSeek 为 `shell_command`。实际工具记录分别为 `exec`（有时另有 `wait`）和 `exec_command`。每次核实请求名和返回名，并核对会话、输入、工具权限与原件。按会话末轮的累计请求数，GPT 业务 142 条，DeepSeek 业务 187 条。第二轮日志含第一轮，不能重复相加。[提供方分组](providers.json)只存匿名组号，按本地请求记录匹配，GPT 业务与独读为一组，DeepSeek 业务为另一组。离线能查分组是否一致，无法重建本地服务数据库。

在 2026 年 12 月 20 日北京时间，GPT 业务约 11:45 至 15:49，DeepSeek 业务约 16:23 至 16:35。两模型用的基础说明、工具接口和时间段有别，服务端账号、负载和模型快照未知。各自在同一模型内比较，不把模型间差别解释成某一句话的作用。匿名读者始终为 GPT。中断处理见[记录](interruptions.md)。
