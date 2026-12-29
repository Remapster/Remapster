import json,sys
def make(p,above,excl,low=-26.4,drop=False,lv=False):
    W="outside of the cave's rock ceiling and tops of the roots, "
    ops=[{"op":"notfloor","box":[195,236,300,320],"h":[low,10],"why":W+"over the lower tunnels, whose floor lies at -31 to -29"},
     {"op":"notfloor","box":[195,185,279,236],"h":[-16.4,10],"why":W+"over the upper chambers and tunnels, whose floor lies at -20"},
     {"op":"notfloor","box":[279,222.5,300,236],"h":[low,10],"why":W+"over the bend east of the ramp, whose floor lies at -30"},
     {"op":"notfloor","box":[279,207,300,222.5],"h":[-5.9,10],"why":W+"over the end chamber, whose floor lies at -10"},
     {"op":"cut","above":above,"why":"the rock ceiling, its low sides and the roots, which hang over the tunnels and chambers"}]
    if drop: ops.append({"op":"drop","names":["root_*"],"why":"roots along the walls and across the tunnels: no floor, and they hide it"})
    t={"name":"cave","why":"the floor of the tunnels and chambers, without the cave's ceiling and the roots","target":[{"source":"main","level":0}],"ops":ops}
    if excl: t["exclude"]=[{"source":"main","level":1},{"source":"main","level":2}]
    json.dump({"format":"remapster-trim/2","trims":[t]},open(p,"w"),indent=1)
make("scratch/b1.json",1.5,False); make("scratch/b2.json",1.5,True)
make("scratch/b3.json",1.5,True,drop=True); make("scratch/b4.json",1,True); make("scratch/b5.json",1,True,drop=True)
make("scratch/b6.json",2,True,drop=True)
