# 离线核对与重建

在完整仓库、本文件所在的目录运行，使用 Python 3.11 及以上版本。直接双击[离线原型](谁能接着谈.html)不需要 Python 或联网。网页中的手动推演只用于看规则，另一页可以并排核对两份实际答复。

```sh
python3 -B check.py
python3 -B comparison/audit.py verify
python3 -B check.py --rebuild
python3 -B comparison/history.py
python3 -B comparison/sample.py
python3 -B comparison/report.py
python3 -B comparison/contrasts.py
python3 -B comparison/pairs.py
shasum -a 256 -c SHA256SUMS
```

以上步骤不调用模型。重建依赖[前次原型对象](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/5ba008213e3740783740869a0b172242f7a8860a)，本地缺少时可先执行 `git fetch origin prototype/solution-transition`。只看本轮完整性时，前两条即可。若要核查手工裁决，按[逐题索引](comparison/index.md)中的编号，对照[初判、复读及复核理由](comparison/decisions.tsv)和原话。按题名直接找反向条件，用同一稿、同一遍比较。

## 为什么有两份封存

[首次题本和四稿](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/0ca357594fcb761b0e25f3f8e1af269cf18f3f3f)只打算测一个模型，[入口首项](interrupted/README.md)在业务答复前中断。负责人随后要求加模型。[五路补充计划](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/a38bc75e95a9a744e03973f5f9f9fa8fb686204d)沿用原题和四稿，另封存路由、顺序和随机编号。DeepSeek Flash 在这批的[第一次检查](comparison/interrupted/M471-1.json)也未得到答复，见到同服务恢复后才继续。两次入口失败都单存，均不作业务试次。没有再做第一批单模型试验。

[匿名读法](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/f48e4c4e1380eaf447f07864120b99d9cdd6b92b)在首次判读前封存。两位模型读者各自只看到当时可见的文字。先保存匿名原判，再公开[对照表](comparison/key.json)。[五路复核细节](comparison/replay.md)列出如何核对同一会话的续聊、每条交接实收、评阅缺失、运行限制和另做重放的条件。[异常过程](comparison/operations.md)留有暂停、恢复与读者分包的变化。校验能查出存档变动，无法替人判断业务对错，也无法核实服务背后的实际权重。
