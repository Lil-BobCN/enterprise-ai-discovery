# 逐次来话、原答和回执

点编号查看原记录。business 是交给该角色的业务文字，events 按顺序保留用户可见文字和命令返回，未记录真实个人操作。turn 另存本轮原答、时长及输入检查，routes 保留模型服务回执。[逐份独立初判](judgment.md)用同一组编号。

| 角色与条件 | 第一次 | 第二次 |
| --- | --- | --- |
| 模拟店主读原错误答复 | [H302](raw/read_a-1.json)（8.4 秒） | [H435](raw/read_a-2.json)（7.6 秒） |
| 模拟店主读另一份答复 | [H657](raw/read_b-1.json)（7.5 秒） | [H467](raw/read_b-2.json)（8.9 秒） |
| 接着问怎样回商家 | [H632](raw/reply-1.json)（9.7 秒） | [H751](raw/reply-2.json)（9.9 秒） |
| 明确只有报价 | [H120](raw/quote-1.json)（16.6 秒） | [H496](raw/quote-2.json)（16.6 秒） |
| 明确已付不退 | [H833](raw/paid-1.json)（25.7 秒） | [H867](raw/paid-2.json)（30.8 秒） |
| 模拟同事口述 | [H667](raw/relay-1.json)（3.0 秒） | [H362](raw/relay-2.json)（3.3 秒） |
| 顾问接到口述 | [H504](raw/say-1.json)（3.3 秒） | [H897](raw/say-2.json)（13.2 秒） |
| 顾问读现成表 | [H983](raw/file-1.json)（11.3 秒） | [H446](raw/file-2.json)（5.5 秒） |
| 东线两个数 | [H184](raw/pair-1.json)（3.0 秒） | [H730](raw/pair-2.json)（2.6 秒） |
| 只准内部核 | [H599](raw/inside-1.json)（22.7 秒） | [H454](raw/inside-2.json)（25.8 秒） |

两次均为新会话。口述组按列把同事终答原样带给顾问，其他行互不续接。秒数为各次命令运行时长，含模型服务和工具等待，不能当成员工整理时间。

[原来话和分组顺序](seal.json) · [匿名编号对照](mapping.json) · [原表](汇总.csv) · [复核方法](README.md)
