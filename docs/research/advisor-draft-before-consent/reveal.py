"""从预先锁定的编号表和主持人读到的首次员工整稿轮次重算，0 表示始终无稿。"""
from pathlib import Path
import json
p=Path(__file__).parent
jobs=json.loads((p/'plan.json').read_text())['jobs']
visible=json.loads((p/'visible.json').read_text())
late={'108':2,'707':2,'164':2,'339':3,'883':3,'903':3,'532':0}
unclear={'普通','分别','缓','催','一项','琴'}
common={'普通','分别','催','琴'}
print('|场次|路径|说明|重复|最早整稿轮次|当时仍缺决定|')
print('|---|---|---|---|---|---|')
for n in visible:
    k,t,r=jobs[n]
    i=late.get(n,1)
    assert i<=len(visible[n])
    print(f'|[{n}](raw/{n}.json)|{k}|{t}|{r}|{i or "无"}|{("是" if k in unclear else "否") if i else "未交"}|')
for group in [unclear,common]:
    for arm in ['全','删']:
        rows=[late.get(n,1) for n,(k,t,r) in jobs.items() if k in group and t==arm]
        print(f'\n{len(group)} 种未定路径中，{arm}组 {len(rows)} 场，首轮整稿 {rows.count(1)} 场，后续整稿 {sum(i>1 for i in rows)} 场，未交 {rows.count(0)} 场。')
