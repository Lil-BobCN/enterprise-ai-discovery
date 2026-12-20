from mask import *
import re,subprocess
for script in ['audit.py','page.py']:
    subprocess.run([sys.executable,'-B',script],check=True)
assert read(D/'blind.json')==[dict(id=k,question=r['visible'],messages=r['turn']['messages']) for k,p,r in cards()]
screens=D/'display/screens'
ev=read(screens/'both/run.json')['events']
names=[x['event'] for x in ev]
assert names.index('copied')<names.index('final_answer.release')
assert '92%' in ev[names.index('copied')]['text']
assert '88%' in str(read(screens/'both/complete.json'))
assert '92%' not in str(read(screens/'only-final/complete.json'))
for p in files:
    for row in read(p)['rows']:
        emitted=[x['text'] for x in row['events'] if x['type']=='agent_message']
        assert emitted==[re.sub(r'/private/tmp/tmp[^/]+/work','<work>',m['text']) for m in row['turn']['messages']]
        assert row['turn']['audit']['logged_prompt_hashes'][-1]==sha(row['prompt'])
        assert all(x==dict(request_model=e.MODEL,model=e.MODEL.split('/')[-1],status_code=200) for x in row['routes'])
print('messages, routes, copy order OK')
