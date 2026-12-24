import json
d=json.load(open('out/trim.json'))
s,l,g=d['trims']
s['ops']=[o for o in s['ops'] if o['op']!='drop']
l['target'].append({"source":"main","box":[365,180,435,236],"h":[-9,-1]})
g['target'][0]={"source":"main","box":[365,180,435,236],"h":[3,12]}
json.dump(d,open('out/trim.json','w'),indent=1)
