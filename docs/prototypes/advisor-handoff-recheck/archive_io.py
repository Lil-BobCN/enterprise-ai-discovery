"""An undelivered review is missing, never a blank assessment or a substitute run."""
import study
from study import *

def started(q):
    return (D/f'raw/{q}.json').exists()

def available(q):
    if q[0] in 'XYZ' and not started(q):
        return ''
    return out(q)

# Leave the frozen design and its parser intact. For missing panels use the
# existing no-output path when computing coverage and the reread queue.
study.out = available

def missing():
    return {g:[q for q in read(g+'.json') if not started(q)] for g in 'XYZ'}

if __name__=='__main__':
    save('Z.json',review('Z'))
    save('unstarted.json',missing())
