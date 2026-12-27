import json
halls=[(184,235,216,245),(296,235,328,245),(216,203,248,213),(264,203,296,213),(251,200,261,232),(200,315,232,325),(280,315,312,325)]
ops=[{"op":"cut","above":1.6,"why":"ceilings, arches, door lintels and the sloped upper parts of the walls, which lean in over the edge of the floor; wall feet and thresholds stay"},
{"op":"notfloor","names":["si_tua_p2"],"why":"the crossed ceiling ribs of the round corner chambers, 6 yalm over the floor and out of reach"},
{"op":"notfloor","names":["_sinpla2","_sinpla3","_sinpla4","_sinpla5"],"why":"the shards of light that drift in the towers, warp chambers and broken corridors: no ground to stand on"}]
ops.append({"op":"notfloor","box":[100,116,412,412],"h":[6.7,27],"why":"everything above the upper storey, whose floor lies at 6 yalm: door frame tops, wall ledges, ceiling ribs and the hanging halves of the tower machines"})
for h in halls:
    ops.append({"op":"notfloor","box":list(h),"h":[5,6.7],"why":"the ledges and ribs under the ceiling of this great hall, over 5 yalm above its floor, no way up"})
for n,(x,y) in {"west":(128,240),"north":(256,144),"east":(384,240),"south-west":(192,384),"south-east":(320,384)}.items():
    ops.append({"op":"notfloor","box":[x-4.2,y-4.2,x+4.2,y+4.2],"h":[1.8,6.7],"why":f"the machine in the {n} tower: its core in the open shaft, and its corner posts, above the lower ring people reach"})
t={"format":"remapster-trim/2","trims":[{"name":"palace","why":"the halls, corridors, ramps and chambers of the whole palace, seen under their ceilings",
 "target":[{"source":"main","level":0},{"source":"main","level":1,"box":[252.5,350.8,259.5,355.5],"h":[5.9,6.6]}],"ops":ops}]}
json.dump(t,open("out/trim.json","w"),indent=1)
