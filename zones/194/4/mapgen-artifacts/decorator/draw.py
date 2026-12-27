import re
p='out/decor.svg'; s=open(p).read()
def line(i,x1,y1,x2,y2): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>'
A={'entrance-stairs':[], 'chamber-grid':[], 'large-hall':[]}
for n,y in enumerate(range(968,1019,5),1): A['entrance-stairs'].append(line(f'stair-entrance-{n}',858,y,870,y))
for n,x in enumerate(range(904,955,5),1): A['chamber-grid'].append(line(f'stair-east-{n}',x,1050,x,1062))
# name, group, centre x, y of the open front, direction the steps go down
for nm,g,x,y,d in [('nw','chamber-grid',992,991,1),('ne','chamber-grid',1120,991,1),('sw','chamber-grid',992,1121,-1),('se','chamber-grid',1120,1121,-1),('north','large-hall',1216,1001,1),('south','large-hall',1216,1111,-1)]:
    for n,k in enumerate((2,6),1): A[g].append(line(f'stair-device-{nm}-{n}',x-3,y+d*k,x+3,y+d*k))
A['large-hall'] += ['<circle id="machine" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1376" cy="1056" r="8"/>',
 '<circle id="machine-top" class="rm-s-decoration" data-layer="landmarks" cx="1376" cy="1056" r="3"/>']
for g,v in A.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>).*?(</g>)',lambda m:m[1]+'\n'+'\n'.join(v)+'\n'+m[2],s,flags=re.S); assert n==1
open(p,'w').write(s)
import json
p='out/labels.json'; L=json.load(open(p)); e=L['labels'][0]
e['label'].update(align='right',offset=[-56,-145],valign='middle'); e["label"].pop("wrap",None)
e['arrow'].update(gap=88,length=72)
e['note']='exits: West Sarutabaruta; gamemap: printed at (592, 861)'
json.dump(L,open(p,'w'),indent=2)
L=json.load(open(p))
L['labels']=[l for l in L['labels'] if l['id']!='place.dahlia-tower']+[{"id":"place.dahlia-tower","type":"place","anchor":{"map":[1216,1166]},"label":{"text":"Dahlia Tower","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1018, 374), under the title; placed under the large hall as F003 asks"}]
json.dump(L,open(p,'w'),indent=2)
