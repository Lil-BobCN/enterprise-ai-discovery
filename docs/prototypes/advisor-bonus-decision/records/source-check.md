# 固定原件与核对办法

研究原件固定于 `7085c471f18ebe9928a439bd54e06103de661fa2/docs/research/advisor-verified-rows/`，使用其 README、rows.csv、verify.py 和三路研究稿。共用 mall 材料固定于 `c6c2cdffcb9eba664cda583d68446dd445278a74/docs/testing/advisor-comparison-materials/mall/`，只取 start.txt、host.md、known44.txt、known45.txt、44/、45/、edge.csv、rows.csv、P868 显示记录。未打开 reserve 或 key。

复核命令：
```sh
git show 7085c471f18ebe9928a439bd54e06103de661fa2:docs/research/advisor-verified-rows/verify.py
python3 -m http.server 8765 --directory docs/prototypes/advisor-bonus-decision
```
判据按票面：最早可见文字、逐笔核对、最终数字、误发与误拦分开记。没有现场显示或首次阅读记录时标为未知。
