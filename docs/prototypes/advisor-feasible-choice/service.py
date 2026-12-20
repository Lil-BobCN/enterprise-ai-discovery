"""核对工具配置。显式让独立技术会话查询目录，绝不纳入业务实答。"""
import engine as e,sys,shutil,json
import run
root=e.entry.new_space()
try:
    (root/'condition').write_text('B-')
    q='请使用可用的只读 search 工具，检索“日报”，只列实际返回的前两条题名。如果没有这个工具，说明情况。'
    (root/'tools.jsonl').write_text('')
    tid,t=e.entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],q,[],root/'private',timeout=210)
    seq,client=e.capture(root,root/'private',tid)
    e.write(e.D/'service.json',dict(q=q,turn=t,sequence=seq,client=client,reads=[json.loads(z) for z in (root/'tools.jsonl').read_text().splitlines()]))
finally:shutil.rmtree(root)
