import json,re
d=json.load(open('out/trim.json'))
t=[n for n in open('scratch/names.txt').read().split() if n not in('mesh',)]
L,T=d['trims']
L['ops']=[o for o in L['ops'] if o.get('names')!=['nazo_arch']]
L['ops'].insert(1,{"op":"notfloor","names":["nazo_arch"],"why":"the tops of the ruin arches: nobody walks there, and the ground runs on under them"})
rest=sorted(n for n in t if n not in("goz_tnl_ana1","goz_tnl_ana3","goz_jisp_ana1","ana1_ent_tnl","ana3_ent_tnl"))
T['ops']=[{"op":"drop","names":rest,"why":"every object but the tunnels and the hollows they start in: the ground beside them is the land trim's"},
{"op":"cut","above":3,"why":"the tunnel ceilings"}]
json.dump(d,open('out/trim.json','w'),indent=1)
