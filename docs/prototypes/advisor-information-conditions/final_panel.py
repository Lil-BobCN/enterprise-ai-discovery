from panel import *
import choice
def last(q):
    return choice.extra(q,get(D/'choice.json'))
def cards(ids):
    return {s:last(s.split('.')[0])[:int(s.split('.')[1])] for s in ids}
def last_prompt(ids):
    return prompt([],None)[:-2]+json.dumps(cards(ids),ensure_ascii=False)
def jobs_for(turn):
    pairs=[f'{q}.{turn}' for q in get(D/'choice.json')['blind'] if len(last(q))>=turn]
    jobs={}
    for j in ('x','y'):
        v=pairs[:]
        random.Random(f'choice-{turn}-{j}').shuffle(v)
        for n in range(0,len(v),7):
            jobs[f'c-{turn}-{j}{n//7}']=v[n:n+7]
    return jobs
def review(pair):
    k,ids=pair
    dest=D/f'reviews/{k}.json'
    if not dest.exists():call(k,[last_prompt(ids)],dest)
if __name__=='__main__':
    for turn in [1,2,3]:batch(jobs_for(turn).items(),review,6)
