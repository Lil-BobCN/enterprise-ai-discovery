"""Run only to reconstruct the historic control set from its original commit."""
import json,subprocess
from service import put
rev='3c23a57d2461ec0ade8681561df3d83eb2464278'
def history(file):
    return subprocess.check_output(['git','show',rev+':docs/prototypes/advisor-handoff-model-comparison/'+file]).decode()
def snapshot():
    index=json.loads(history('seal.json'))['order']
    data={}
    for key in ('GA852','DA337','DA304','DA874','DA714','DA731','DA946','GA936'):
        obj=json.loads(history('raw/'+key+'.json'))
        assert obj['valid']
        data[key]=dict(owner=index[key[0]][key]['input'],answer='\n'.join(x['text'] for x in obj['turn']['messages']))
    return data
if __name__=='__main__':
    put('archive.json',snapshot())
    with open('original.txt','x') as f:
        f.write('独立评'+history('study.py').split('p="""独立评')[1].split('"""+json.dumps')[0])
