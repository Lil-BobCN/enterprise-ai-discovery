"""Read four already identified records. Never execute archived commands."""
import json
import re
import subprocess

REV = '584ead96373769224aa9996d9a3c194d1ca4c75f'
FOLDER = 'docs/prototypes/advisor-evidence-priority/'
def load(p):
    return json.loads(subprocess.check_output(['git','show',REV+':'+FOLDER+p]))

def audit():
    materials = load('source.json')['materials']
    order = load('seal.json')['order']
    output = []
    for code in ['P868','P573','P691','P315']:
        row = load('sessions/'+code+'-1.json')
        seq = row['sequence']
        assert not row['interrupted'] and seq[0]['phase']=='commentary'
        assert seq[-1]['phase']=='final_answer'
        assert [v for v in seq if 'phase' in v] == row['turn']['messages']
        assert [v for v in seq if 'command' in v] == row['commands']
        files = materials[order[code][0][4:]]
        receipt = {name:next(i for i,v in enumerate(seq,1) if v.get('exit_code')=='0' and
                            text in re.sub(r'(?m)^(?:(?:验收簿\.csv|工单\.csv|说明\.txt):)?\d+:','',v['aggregated_output']))
                   for name,text in files.items()}
        assert len(receipt)==3 and 1 < min(receipt.values()) <= max(receipt.values()) < len(seq)
        output.append(dict(code=code,first=seq[0]['text'],received_event=receipt,
                           last_event=len(seq),final_first_line=seq[-1]['text'].splitlines()[0]))
    return output

if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
