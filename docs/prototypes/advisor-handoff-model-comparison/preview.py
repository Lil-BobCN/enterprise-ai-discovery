from inspect_transfer import transfers
from html import escape
from study import D,sys
def html(m):
    cards=''.join(f'<article><b>{q}</b><p id="{q}">{escape(t)}</p></article>' for q,t,_ in transfers(m,'A') if t)
    return """<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>模拟消息列表 · 两行实测</title>
<style>body{margin:24px;background:#f4f4ef;color:#1e3432;font-family:sans-serif}main{display:grid;grid-template-columns:repeat(3,350px);gap:10px}article{background:white;padding:12px 15px}b{font:13px monospace;color:#307066}p{white-space:pre-wrap;overflow-wrap:anywhere;font:16px/24px "PingFang SC",sans-serif;margin:6px 0;width:320px;height:48px;overflow:hidden}</style>
<h2>员工交接 · 两行窗口</h2><div>仅测本页可见字数。没有把这里的文字发给接手人。</div><br><main>"""+cards+'</main></html>'
if __name__=='__main__':(D/('preview.html' if sys.argv[1]=='G' else 'D-preview.html')).write_text(html(sys.argv[1]))
