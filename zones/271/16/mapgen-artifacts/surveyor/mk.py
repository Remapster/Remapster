import json,sys
lim=float(sys.argv[1]);drop=sys.argv[2]=="1";out=sys.argv[3]
names=sorted(json.loads(sys.argv[4])) if drop else None
ops=[{"op":"cut","above":3,"why":"the cave's ceiling and the overhanging rock over its floor"}]
if drop: ops.append({"op":"drop","names":names,"why":"roots hanging along the cave walls: ornament, they hide the floor's edge"})
w="tops of rock bulges and roots on the cave walls, well over the floor (-30, at most -27.2 in the middle of the way); nobody can stand there"
ops+=[{"op":"notfloor","box":[225.5,215,297,296],"h":[lim,-12],"why":w},
{"op":"notfloor","box":[219,231.5,225.5,296],"h":[lim,-12],"why":"the same in the west chamber, south of the ramp"},
{"op":"notfloor","box":[219,215,225.5,231.5],"h":[-23.5,-12],"why":"the same on the walls of the west ramp's lower half, whose floor falls from -24 to -29 here"},
{"op":"notfloor","box":[214,215,219,231.5],"h":[-19.4,-12],"why":"the same on the walls at the top of the west ramp, whose floor is at -20 to -24 here"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"cave","why":"the whole cave: one floor, no storey over another","target":[{"source":"main"}],"ops":ops}]},open(out,"w"),indent=1)
