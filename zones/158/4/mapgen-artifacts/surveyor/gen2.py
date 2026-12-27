import json,subprocess,sys
above=sys.argv[1]
subprocess.run([sys.executable,"scratch/gen.py",above],check=True)
d=json.load(open("out/trim.json"))
why="shelves in the rock of the tower wall, 2 yalm and more over the ramp beside them: nobody can step up (climb 1 yalm)"
strips=[("west",[240,240,243.4,272]),("north",[240,240,272,243.4]),("east",[268.6,240,272,272]),("south",[240,268.6,272,272])]
for t,tr in enumerate(d["trims"]):
    top=["0:176","0:180","0:184","0:188"][t]; hi=64+16*t
    tr["ops"].append({"op":"keep","ids":[top],"box":[256,260.4,257,269],"h":[hi-1,hi+0.5],"why":"the upper end of this turn: the cut would measure from its low end beside it and open a slit in the ramp"})
    if t==0:
        for n,b in strips: tr["ops"].append({"op":"notfloor","box":b,"h":[46,120],"why":n+" side: "+why})
json.dump(d,open("out/trim.json","w"),indent=1)
