import json,copy
t=json.load(open('out/trim.json'))
nf=[{"op":"notfloor","box":b,"h":[-16.3,-15.9],"why":"SIMULATION ONLY"} for b in ([211,214,237,234],[275,214,301,234],[211,278,237,298],[275,278,301,298])]
W="wall bulge on the inner side of the ramp, over the ramp's own floor, too high to step on"
up=[{"op":"notfloor","box":[244.5,196.2,254.2,200.2],"h":[-8,-6.6],"why":W},{"op":"notfloor","box":[228.2,196.2,232.2,203.5],"h":[0,1.4],"why":W}]
for a in (2.5,2,1.5):
    r=[] if a==2.5 else [{"op":"cut","above":a,"box":[217,185,263,208],"why":"overhanging side walls of the winding ramp"}]
    c=copy.deepcopy(t); c["trims"][0]["ops"]+=r+up+nf; json.dump(c,open(f'scratch/sim2_{a}.json','w'))
