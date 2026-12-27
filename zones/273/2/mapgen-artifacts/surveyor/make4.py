import json,copy,sys
t=json.load(open('scratch/trim-r3.json'))
D=1
for x in t['trims']:
    for o in x['ops'][:11]: o['h']+=D
ops=t['trims'][0]['ops']
W=json.loads(json.dumps(t))
json.dump(t,open('scratch/up1.json','w'),indent=1)
nf=[]
for o in ops[:11]:
    b=o.get('box',[180,176,330,330])
    nf.append({"op":"notfloor","box":b,"h":[o['h'],o['h']+22],"why":"rock shelves and roots on the cave walls, 4 yalm and more over the floor: nobody can climb there"})
t['trims'][0]['ops']=nf+ops
json.dump(t,open('scratch/up1nf.json','w'),indent=1)
