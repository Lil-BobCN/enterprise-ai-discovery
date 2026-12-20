"""Resume only unsent work after inspecting a paused lane. Never overwrite or retry recorded business turns."""
from pathlib import Path
import sys
import study as s

if __name__=='__main__':
    tmp=Path(sys.argv[1])
    model=s.MODELS[int(sys.argv[2])]
    key=s.check(tmp)
    pending={}
    for q,x in key.items():
        if x[0]!=model:continue
        spec=s.CASES[x[1]]
        n=len(spec['turns'])
        j=spec['receive_after']
        invalid=[i for i in range(1,n+1) if s.path(q,i).exists() and not s.get(s.path(q,i))['ok']]
        if invalid or (s.path(q,0).exists() and not s.get(s.path(q,0))['ok']):continue
        if not s.path(q,n).exists() or (j and not s.path(q,0).exists()):pending[q]=x
    if pending:
        print(model,len(pending),'unfinished sessions or pending readers',flush=True)
        s.run_lane(tmp,pending,model)
