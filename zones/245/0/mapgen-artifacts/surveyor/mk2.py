import json,re
d=json.load(open('out/trim.json')); s,l=d['trims']
ids=sorted({m for m in re.findall(r'^(466:\d+) ',open('scratch/meshes.txt').read(),re.M)},key=lambda x:int(x[4:]))
o466={"op":"drop","ids":ids+["0:369"],"why":"the Merchant's House, room and shell, which merchants-house leaves out"}
ring=[o for o in s['ops'] if o.get('ids')==["0:306"]][0]; ring['box']=[307,188,334,200]
stair=[o for o in s['ops'] if 'stairway' in o['why']]+[ring]
s['ops'].append({"op":"drop","ids":["0:248"],"h":[1.8,6],"why":"the red canopies over the stalls by the walkway"})
s['ops'].append(o466)
l['ops']+=stair+[o466]
json.dump(d,open('out/trim.json','w'),indent=1)
