"""Build an archival index. Every row is a path/content pair, never a test count."""
from pathlib import Path
import subprocess as sp,sys,io,csv,collections
D=Path(__file__).resolve().parent
refs=sorted(set(l.split()[0] for l in (D/'remotes.txt').read_text().splitlines()))
def git(args,stdin=''):
    return sp.check_output(['git','-c','core.quotepath=false',*args],text=True,input=stdin).splitlines()
def scan(refs):
    commits=git(['rev-list','--stdin'],'\n'.join(refs)+'\n')
    items={}
    trees={}
    for sha in sorted(commits):
        # same directory tree can be reused by many commits
        for row in git(['ls-tree',sha,'docs']):
            trees.setdefault(row.split()[2],sha)
    for tree,sha in trees.items():
        for row in git(['ls-tree','-r',tree]):
            meta,path=row.split('\t',1)
            oid=meta.split()[2]
            if path.startswith(('prototypes/','research/','advisor-history/','advisor-review/')):
                items.setdefault(('docs/'+path,oid),sha)
    return items,commits
def report(items):
    stream=io.StringIO()
    out=csv.writer(stream,lineterminator='\n',delimiter='\t')
    out.writerow(('path','blob','one_commit'))
    for (path,oid),sha in sorted(items.items()):
        out.writerow((path,oid,sha))
    return stream.getvalue()
items,commits=scan(refs)
s=report(items)
p=D/'paths.tsv'
if sys.argv[1:]==['--build']:p.write_text(s)
else:assert sys.argv[1:]==['--check'] and p.read_text()==s
print('refs',len(refs),'commits',len(commits),'path/blob',len(items),'paths',len({k for k,b in items}),'blobs',len({b for k,b in items}))
print(collections.Counter(k.split('/')[1] for k,b in items))
