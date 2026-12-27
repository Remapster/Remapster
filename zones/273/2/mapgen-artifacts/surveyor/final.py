import json,sys
sys.path.insert(0,'scratch')
from make5 import build
old=json.load(open('scratch/up1.json'))['trims'][0]['ops']
b5=build()['trims'][0]['ops']
ramps=[o for o in b5 if 'ramp' in o['why']]
cross=[o for o in b5 if 'crossing' in o['why']]
main=old[:11]
nf=[{"op":"notfloor","box":o.get('box',[180,176,330,330]),"h":[o['h'],o['h']+22],"why":"shelves in the cave wall and roots hanging on it, 4 yalm and more over the floor: the wall under them is steep, no way leads up"} for o in main]
def cut(h,w,b): return {"op":"cut","h":h,"box":b,"why":w}
W=[([215,243,231,269],"west chamber"),([266,240,292,256],"east chamber")]
U=[([215,247,231,265],"west chamber"),([270,240,288,256],"east chamber")]
v=[cut(-28.5,f"vault over the {w}: ledges and bridge at -31 to -33 stay",b) for b,w in W]
u=[cut(-37,f"vault, ledges and bridge of the {w}, to show the floor (-40) under the bridge",b) for b,w in U]
low=[{"source":"main","box":[219,252,227,260],"h":[-41.5,-34]},{"source":"main","box":[275,244,283,252],"h":[-41.5,-34]}]
high=[{"source":"main","box":b,"h":[-36.9,-15]} for b,_ in U]
T=[{"name":"tunnels","why":"all caves, tunnels and ramps from above, with the bridges over the two chambers; the floor right under the bridges is left to under-bridges","target":[{"source":"main"}],"exclude":low,"ops":nf+main+cross+ramps+v},
 {"name":"under-bridges","why":"the same with the two bridges and their ledges removed, for the chamber floors that run through under them; bridges and ledges are left to tunnels","target":[{"source":"main"}],"exclude":high,"ops":main+cross+ramps+v+u}]
json.dump({"format":"remapster-trim/2","trims":T},open('out/trim.json','w'),indent=1)
