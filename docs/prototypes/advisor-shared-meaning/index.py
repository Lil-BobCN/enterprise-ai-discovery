import json
from pathlib import Path
def summarize(paths):
 lines=['|场次与完整原件|各轮最早一句（以完整原答为准）|追加老板来话数|等待秒数（逐轮）|','|---|---|---:|---|']
 for p in paths:
  rows=json.loads(p.read_text())
  sent=[''.join(m['text'] for m in x['messages']).split('。')[0].replace('\n',' ').replace('|','／')+'。' for x in rows]
  times=' / '.join(str(x['duration_ms']/1000) for x in rows)
  lines.append(f'|[{p.stem}]({p})|{"<br>".join(sent)}|{len(rows)-1}|{times}|')
 return '\n'.join(lines)
Path('index.md').write_text('# 老板先听到什么\n\n按第一处句号机械摘录，遇标题也可能不成句。首段和条件请看原件，不能用摘录判分。等待是本机逐轮调用耗时，不含主持思考或员工调查。多题可以挤在同一轮。\n\n'+summarize(sorted(Path('raw').glob('*.json')))+'\n')
