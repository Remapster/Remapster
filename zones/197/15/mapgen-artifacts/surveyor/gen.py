import json,sys
a=float(sys.argv[1]); boulders=json.loads(sys.argv[2])
W="ledges and holes high in the chamber wall and the tops of its boulders: sheer rock, nobody gets up there; the way itself lies at 32 to 34"
def nf(b,lo,why): return {"op":"notfloor","box":b,"h":[lo,60],"why":why}
ops=[{"op":"cut","above":a,"why":"the cave's ceiling and the walls that lean in over the edge of the way"}]
if boulders: ops.append({"op":"keep","ids":boulders,"why":"the boulders in the round chambers: people walk round them"})
ops+=[nf([197.5,270,218.5,291],34.4,"west chamber: "+W),
 nf([294,222,314,242],34.4,"north chamber: "+W),
 nf([326,301.5,346.5,321.5],34.4,"south-east chamber: "+W),
 nf([297.5,278.6,313.5,289],34.4,"middle chamber, south half: "+W),
 nf([297.5,270,305.5,278.6],34.4,"middle chamber, north-west part: "+W),
 nf([305.5,264,314,278.6],41.6,"middle chamber, over the way that comes in from the north-east and climbs to 41: the holes in the wall above it"),
 nf([271,281,290,299],35,"small chamber with the comb-like wall: the holes in its wall, 6 to 20 yalms over the floor"),
 nf([192,229,207.5,244],35,"north-west chamber: the holes in its wall, 4 to 20 yalms over the floor"),
 nf([335,257.5,341.7,262],35.5,"crossing: the shelf in the rock south-west of it, 4 to 10 yalms up, too steep to climb"),
 nf([335,247,354,262],39.5,"crossing: ledges and holes in the rock over the ways, 7 to 20 yalms up")]
json.dump({"format":"remapster-trim/2","trims":[{"name":"nest","why":"the tunnels and chambers of the nest, all on one level","target":[{"source":"main"}],"ops":ops}]},open(sys.argv[3],'w'),indent=1)
