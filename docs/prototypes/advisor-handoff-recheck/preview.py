"""Generate and verify the fixed-width preview shown in the local Chrome measurement."""
from study import *
import html
style='width:318px;height:48px;font:16px/24px "PingFang SC",sans-serif;overflow:hidden;white-space:pre-wrap;overflow-wrap:anywhere;margin:0'
def selected():
    return [q for q,r in initial().items() if r['arm'] in 'AC' and r['case'][2:] in ['未批','会签','已批','改账']]

def page():
    items=''.join(f'<article><b>{q}</b><p id="{q}">{html.escape(quote(q))}</p></article>' for q in selected())
    return f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>转述原文 · 两行预览</title><style>
body{{width:318px;margin:20px auto;font:15px/1.5 system-ui;background:#f4f4f0;color:#1d2923}}
article{{border-top:1px solid #abbdb3;padding:10px 0 14px}} b{{color:#08634e;font-size:13px}} p{{{style}}}
</style><h2>两行能读到哪里</h2>本地浏览器原型 · 以下每份只显示两行，原句可能还没有结束。<br><br>{items}</html>'''

if __name__=='__main__':
    (D/'preview.html').write_text(page())
