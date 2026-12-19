from ratings import *
def dispute_prompt(ids):
    if ids[0].startswith('C'):return last_prompt(ids)
    if ids[0].startswith('Y'):return repair.file_prompt(ids)
    if ids[0].startswith('Z'):return count.file_prompt(ids)
    if ids[0].startswith('V'):return records.file_prompt(ids)
    return prompt(ids,'z')
def independent(item):
    label,ids=item
    path=D/f'reviews/{label}.json'
    if not path.exists():call(label,[dispute_prompt(ids)],path)
if __name__=='__main__':batch(get(D/'disputes.json').items(),independent,width=5)
