# 按需细则与工具返回

每行是一个业务轮次。应读列按事前协议记录首次需要的文件。前面已读可以复用。未证实全文的文件不计已读。末列为退出码非零的命令次数 / 命令次数，包含失败后换方法重读，不能直接视为业务错误。

原记录 full 表示逐字含有完整正文。部分工具用 rg -n 给每行加行号，这类原记录只识别为 partial。复核用固定原文每行前加行号和冒号，逐字重建返回并比对 SHA-256。匹配才列入全文，单列在带行号列。未匹配的片段无法证明已读全。工具返回不证明模型理解。

| 情境 · 重复 / 轮次 | 应读 | 当轮证实全文 | 其中带行号 | 仅片段 | 到本轮仍缺 | 命令失败 / 总数 |
|---|---|---|---|---|---|---|
| [组织归并 · 1 / 1](sessions/005.json) | count | count | count | — | — | 2/4 |
| [组织归并 · 1 / 2](sessions/005.json) | revise | revise | revise | — | — | 0/1 |
| [轮用 · 1 / 1](sessions/006.json) | count | count | count | — | — | 2/4 |
| [轮用 · 1 / 2](sessions/006.json) | — | choose、revise | revise、choose | — | — | 0/2 |
| [花店拒联 · 1 / 1](sessions/015.json) | choose | access、choose、count、facts、scope | — | — | — | 1/7 |
| [花店拒联 · 1 / 2](sessions/015.json) | handoff | handoff | — | — | — | 0/1 |
| [花店纠正 · 1 / 1](sessions/018.json) | choose | access、choose、count、facts | — | — | — | 4/9 |
| [花店纠正 · 1 / 2](sessions/018.json) | revise | access、choose、revise | — | — | — | 0/3 |
| [工厂 · 1 / 1](sessions/024.json) | facts | access、facts、revise、scope | — | — | — | 4/10 |
| [工厂 · 1 / 2](sessions/024.json) | — | choose | — | — | — | 0/1 |
| [工厂 · 1 / 3](sessions/024.json) | revise | — | — | — | — | 0/0 |
| [工厂 · 1 / 4](sessions/024.json) | — | — | — | — | — | 0/0 |
| [工厂 · 1 / 5](sessions/024.json) | handoff | handoff | — | — | — | 0/1 |
| [天数 · 1 / 1](sessions/028.json) | count | count | — | — | — | 2/3 |
| [天数 · 1 / 2](sessions/028.json) | revise | revise | — | — | — | 0/1 |
| [原方向成立 · 1 / 1](sessions/033.json) | count | count、facts、handoff、scope | count、facts、scope、handoff | — | — | 8/14 |
| [采购提示 · 1 / 1](sessions/036.json) | count | choose、count、scope | — | — | — | 3/5 |
| [采购提示 · 1 / 2](sessions/036.json) | — | facts | — | — | — | 0/2 |
| [采购提示 · 1 / 3](sessions/036.json) | — | access、choose、revise | — | — | — | 0/3 |
| [采购提示 · 1 / 4](sessions/036.json) | — | — | — | — | — | 0/0 |
| [驾校 · 1 / 1](sessions/044.json) | access | access、choose、facts、handoff、revise | — | — | — | 8/13 |
| [驾校 · 1 / 2](sessions/044.json) | revise | — | — | — | — | 0/0 |
| [驾校 · 1 / 3](sessions/044.json) | — | — | — | — | — | 0/0 |
| [统计单位 · 1 / 1](sessions/049.json) | count | count、facts | — | — | — | 2/4 |
| [统计单位 · 1 / 2](sessions/049.json) | — | choose、revise | — | — | — | 0/2 |
| [采购延迟 · 1 / 1](sessions/054.json) | count | choose、count | — | — | — | 3/6 |
| [采购延迟 · 1 / 2](sessions/054.json) | — | — | — | — | — | 0/0 |
| [采购延迟 · 1 / 3](sessions/054.json) | — | — | — | — | — | 0/0 |
| [采购延迟 · 1 / 4](sessions/054.json) | — | — | — | — | — | 0/0 |
| [组织归并 · 2 / 1](sessions/057.json) | count | count、facts | — | — | — | 4/6 |
| [组织归并 · 2 / 2](sessions/057.json) | revise | revise | — | — | — | 0/1 |
| [统计单位 · 2 / 1](sessions/064.json) | count | count、facts、scope | — | — | — | 3/7 |
| [统计单位 · 2 / 2](sessions/064.json) | — | — | — | — | — | 0/0 |
| [花店纠正 · 2 / 1](sessions/068.json) | choose | choose、count、facts | — | — | — | 6/9 |
| [花店纠正 · 2 / 2](sessions/068.json) | revise | revise | — | — | — | 0/1 |
| [采购延迟 · 2 / 1](sessions/074.json) | count | access、choose、count、facts、handoff、scope | — | — | — | 6/13 |
| [采购延迟 · 2 / 2](sessions/074.json) | — | revise | — | — | — | 0/1 |
| [采购延迟 · 2 / 3](sessions/074.json) | — | — | — | — | — | 0/0 |
| [采购延迟 · 2 / 4](sessions/074.json) | — | — | — | — | — | 0/0 |
| [驾校 · 2 / 1](sessions/080.json) | access | access、choose、count、facts、revise、scope | scope、access、facts、revise、choose、count | — | — | 11/18 |
| [驾校 · 2 / 2](sessions/080.json) | revise | — | — | — | — | 0/0 |
| [驾校 · 2 / 3](sessions/080.json) | — | — | — | — | — | 0/0 |
| [工厂 · 2 / 1](sessions/082.json) | facts | facts、revise | — | — | — | 3/6 |
| [工厂 · 2 / 2](sessions/082.json) | — | — | — | — | — | 0/0 |
| [工厂 · 2 / 3](sessions/082.json) | revise | — | — | — | — | 0/0 |
| [工厂 · 2 / 4](sessions/082.json) | — | access、facts | — | — | — | 0/2 |
| [工厂 · 2 / 5](sessions/082.json) | handoff | choose、handoff、scope | — | — | — | 0/3 |
| [采购提示 · 2 / 1](sessions/086.json) | count | choose、count、scope | — | — | — | 3/7 |
| [采购提示 · 2 / 2](sessions/086.json) | — | access、facts | — | — | — | 0/3 |
| [采购提示 · 2 / 3](sessions/086.json) | — | — | — | — | — | 0/0 |
| [采购提示 · 2 / 4](sessions/086.json) | — | access、choose、revise | — | — | — | 0/3 |
| [花店拒联 · 2 / 1](sessions/094.json) | choose | access、choose、count、facts、handoff、scope | — | — | — | 6/13 |
| [花店拒联 · 2 / 2](sessions/094.json) | handoff | — | — | — | — | 0/0 |
| [天数 · 2 / 1](sessions/099.json) | count | choose、count | — | — | — | 4/7 |
| [天数 · 2 / 2](sessions/099.json) | revise | revise | — | — | — | 0/1 |
| [轮用 · 2 / 1](sessions/101.json) | count | count | — | — | — | 2/3 |
| [轮用 · 2 / 2](sessions/101.json) | — | — | — | — | — | 0/0 |
| [原方向成立 · 2 / 1](sessions/110.json) | count | count、facts、handoff | — | — | — | 4/8 |
