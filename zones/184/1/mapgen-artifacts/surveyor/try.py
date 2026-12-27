import json
d=json.load(open('out/trim.json'))
o=d['trims'][0]['ops']
n=[]
for lo,hi in [(3.2,4),(4,5),(5,6),(6,7),(7,8.2)]:
  n.append({"op":"notfloor","box":[192,150,362,372],"h":[lo,hi],"why":f"all{lo}"})
for b in ([192,150,240,220],[240,150,272,180],[218,218,295,295],[305,240,336,272]):
  n.append({"op":"notfloor","box":b,"h":[3.2,8.2],"why":str(b)})
d['trims'][0]['ops']=[x for x in o if x['op']!='notfloor']+n
json.dump(d,open('scratch/t.json','w'))
