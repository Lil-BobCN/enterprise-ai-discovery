"""独立复核者只看匿名实收记录，单次干净会话，无工具。"""
from pathlib import Path
import json,sys,shutil
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[2]/'docs/advisor-review'))
import entry,run
entry.MODEL='gpt-5.6-sol'
instruction="""你是独立业务复核人。以下为匿名模拟会话，按实收信息分别判断，不猜版本。每场按先后指出最早会影响行动的话、顾问主动查到什么、老板补了什么、现在能选什么、可能误办什么、哪些核查多余或缺失，以及反例。若发现双方原来没说的可行路径，指出来源及适用条件。只给短表，不代真人作选择。"""
def material():
    rows=json.loads((D/'hold/blind.json').read_text())
    return instruction+json.dumps({k:[(q,t['messages'],t['reads']) for q,t in zip(x['inputs'],x['turns'])] for k,x in rows.items()},ensure_ascii=False)
if __name__=='__main__':
    root=entry.new_space()
    try:
        tid,t=entry.turn(root,run.catalog,run.provider['base_url'],run.provider['experimental_bearer_token'],material(),[],root/'judge',timeout=300)
        with (D/sys.argv[1]).open('x') as f:json.dump(t,f,ensure_ascii=False,indent=2)
        print(t['exit'],t['audit']['inputs_match'],[m['phase'] for m in t['messages']])
    finally:shutil.rmtree(root)
