from study import *
# A stopped cell remains excluded. Start only the unattempted cells.
def remaining(c):
    try: pair(D/'raw',*c)
    except RuntimeError as err:print('Stopped:',err)
with ThreadPoolExecutor(2) as pool:list(pool.map(remaining,cases()))
