"""Check the three actual file returns. Presence on disk is not counted as receipt."""
import ast
import re
from study import files

def texts(row):
    for e in row['tools']:
        if 'output' not in e:continue
        body=e['output']
        if body.startswith('[{'):
            for part in ast.literal_eval(body):
                yield part['text']
        elif 'Output:\n' in body:
            yield body.split('Output:\n',1)[1]
        else:
            yield body

def received(row,case):
    fs=files(case)
    got=set()
    for raw in texts(row):
        lines=raw.splitlines()
        for name,text in fs.items():
            # Keep all columns, empty cells, record order and times. Only strip rg labels.
            label=r'^(?:(?:\./)?'+re.escape(name)+r':)?(?:[0-9]+:)?'
            selected=[re.sub(label,'',x) for x in lines if not any(f+':' in x for f in fs if f!=name)]
            if '\n'+text.rstrip('\n')+'\n' in '\n'+'\n'.join(selected)+'\n':got.add(name)
    return [k for k in fs if k in got]

def counter(row):
    return [x for x in row['events'] if x['type']=='command_execution']
