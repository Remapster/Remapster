import json
w="cornices of the walls, ribs of the ceiling and tops of door frames, 5 yalms and more over the floor: decoration, no stairs lead up"
def n(box,h,where): return {"op":"notfloor","box":box,"h":[h,30],"why":where+": "+w}
ops=[{"op":"cut","above":3,"why":"ceilings, door lintels and the upper part of the walls over the chambers and corridors"},
 {"op":"notfloor","box":[184,183,328,336],"h":[3,30],"why":"whole map, whose highest floor is at 1: cornices, ribs of the ceiling, tops of columns and of the four posts at the pool; decoration, no stairs lead up"},
 n([184,183,328,232],-9,"north part, floor at -16 to -12"),
 n([184,232,247,248],-9,"corridors in the west, floor at -16 to -12"),
 n([265,232,328,248],-9,"corridors in the east, floor at -16 to -12"),
 n([184,248,240,281],-7,"chambers and corridors in the west, floor at -16 to -8"),
 n([272,248,328,281],-7,"chambers and corridors in the east, floor at -16 to -8"),
 n([216,281,232,297],-9,"dead-end chamber in the west, floor at -16"),
 n([280,281,296,297],-9,"dead-end chamber in the east, floor at -16"),
 n([200,281,216,297],0,"stairs in the west, floor at -8 to -4"),
 n([296,281,312,297],0,"stairs in the east, floor at -8 to -4")]
json.dump({"format":"remapster-trim/2","trims":[{"name":"halls","why":"the whole map: every chamber and corridor shows at once, none lies over another","target":[{"source":"main","level":0}],"ops":ops}]},open("out/trim.json","w"),indent=1)
