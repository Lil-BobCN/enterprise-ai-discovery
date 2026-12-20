from mask import *
for k,p,r in cards():
 m=r['turn']['messages']
 print(p.stem,k,r['ok'],[e.get('exit_code') for e in r['events'] if 'command' in e],m[0]['text'][:65],m[-1]['text'][:75])
