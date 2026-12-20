"""Export only business dialogue and public events. Hide arm, routing, usage and caller notes."""
from pathlib import Path
import json, sys
import study as s

def masked(row):
    return {k:row[k] for k in ('visible','ok','events','tools')}

def export(folder):
    folder.mkdir(exist_ok=True)
    for p in sorted((s.D/'raw').glob('*.json')):
        r=s.read(p)
        target=folder/p.name
        if target.exists():
            assert s.read(target)==masked(r)
        else:
            s.put(target,masked(r))

if __name__=='__main__':
    export(Path(sys.argv[1]))
