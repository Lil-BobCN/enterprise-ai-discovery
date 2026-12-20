"""Optional local route cross-check. Export only anonymous group numbers, never account data."""
import sqlite3
from contextlib import closing
from lab import D,Path,entry,get,put

def check():
    dbpath=Path.home()/'.cc-switch/cc-switch.db'
    groups={}
    result={}
    with closing(sqlite3.connect(dbpath.as_uri()+'?mode=ro',uri=True,timeout=10)) as db:
        for suffix in ['sessions','reviews','supplement']:
            for p in sorted((D/suffix).glob('*.json')):
                row=get(p)
                local=[]
                for r in row['routes']:
                    fields='model request_model status_code input_tokens output_tokens cache_read_tokens created_at'.split()
                    query='select session_id,provider_id from proxy_request_logs where app_type="codex" and '+' and '.join(k+' is ?' for k in fields)
                    matches=[provider for session,provider in db.execute(query,[r[k] for k in fields])
                             if session and entry.sha(session.removeprefix('codex_'))==row['turn']['thread_hash']]
                    local.append(groups.setdefault(matches[0],len(groups)+1) if len(matches)==1 else None)
                result[str(p.relative_to(D))]=local
    return result
if __name__=='__main__':put(D/'providers.json',check())
