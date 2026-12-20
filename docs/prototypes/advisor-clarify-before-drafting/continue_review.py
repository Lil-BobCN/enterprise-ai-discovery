"""Run only after a stopped batch. Never retry an attempted slot or relax a check."""
import subprocess,sys
from study import D,read,schedule
def count():
    return len(list((D/'raw').glob('J*.json')))
while True:
    subprocess.run([sys.executable,'-B',str(D/'check_review.py')],check=True)
    n=count()
    if n==len(read('seal.json')['review']):break
    try:schedule('reviewer')
    except SystemExit as exc:
        if str(exc)!='pause and inspect' or count()<=n:raise
