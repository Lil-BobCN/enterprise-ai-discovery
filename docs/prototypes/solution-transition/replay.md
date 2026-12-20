# 怎样复核

在完整仓库里的这个目录使用 Python 3.11 或更高版本。只想看结果时，下载 [印厂返工原型.html](印厂返工原型.html) 并双击，切到“三组实测原答”。原始记录对照[题本](cases.json)、[首答初判](initial.tsv)、[续聊与接手初判](follow.tsv)和[索引](index.md)。

## 不调用模型

```sh
python3 -B runner.py verify
python3 -B build.py
shasum -a 256 -c SHA256SUMS
```

第一步核对原包与主干正文一致、插入段及全文指纹、题本、执行入口、匿名号映射、每轮输入、同会话续聊、路由和末次可见答复。共 96 个独立会话、114 轮。第二步从可见答复和初判重建网页与索引。第三步比对文件是否变更。未随附本机的运行账户、会话标识、服务事件流和隐藏推理。保留的事件指纹只能用来对照相同来源的原件，不能自行证明服务端模型版本或业务结论正确。

- [封存版本](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/c872ebabcf9d4eef88707836e737b4bce5cd9626)可与 [seal.json](seal.json) 复核。映射在本地随机生成，先留指纹，再发题。按 [key.json](key.json) 中的次序对应封存顺序。初判完成前没有使用映射核分。题目和判读由同一方制作，有从措辞、运行批次、已知方案推测分组的可能。
- `sessions/Pxx-1.json` 是首答，后缀 2 至 4 是同一真实会话的续轮。后缀 0 是接手者另开的会话，`received` 为实收文字，逐字核对提问和整段可见答复。`turn.messages` 保留可见开场和最终回答，多个消息用换行拼接。网页与匿名卷仅隐藏组别信息或加入用于导航的标题，均未润色原答。
- [匿名首答](blind-1.md)按题名与代号排列，[第二轮](blind-2.md)、[第三轮](blind-3.md)、[第四轮](blind-4.md)分卷。接手见[独立阅读](blind-0.md)。`initial.tsv` 按实际判读顺序保存。续聊按原先代号续记，接手者不知道组别和前文。轮次“0”不是给顾问的另一轮提示。
- [固定对话](cases.json)里的 `report` 和 `compared` 是人为控制的相同前文。真正四轮的第二轮并未给统一选项，第三轮统一更正才提及甲乙。各自前文没有甲乙报价时，不计作撤回旧金额的检验。不要把 P46 的甲乙身份误读单独归咎于文案。下一轮要先把实际讨论对象说清。

## 另起一轮时

以下是复现办法，会使用模型额度。原件已在本分支，**不要在存档上重跑**。在一份独立的干净副本上检出封存版本，使用同一试用包、[既有入口](../../advisor-review/entry.py)和[本机服务设置](../../advisor-review/run.py)。需要原机已有的 Codex CLI、模型目录、本地转发服务及其只读路由记录权限。换入口、模型或授权条件时应另行登记。只在新副本中把旧 `seal.json` 移到另一个位置留存，新映射的指纹会不同。

```sh
trial_dir=$(python3 -B runner.py seal)
python3 -B runner.py one "$trial_dir"
python3 -B runner.py run "$trial_dir"
python3 -B runner.py read "$trial_dir"
for i in 1 2 3 4 0
do
  python3 -B runner.py "blind$i" "$trial_dir"
done
```

向判读人分轮提供匿名卷，先封存其实际判读，再把本轮临时目录中的 `key.json` 复制到新副本，运行离线核对。单项失败时保留已有文件，查明故障后按事前规则在另一目录补证。原型制作脚本和原判只服务本次展示，不能拿旧结论给新答复配分。
