import json
S=[{"op":"cut","above":3,"box":[140,147,268,366],"why":"roofs, arches, balconies and tree crowns over the western town and the two coalition halls"},
{"op":"cut","above":3,"box":[268,254,362,303],"why":"the tower, the aqueduct and the roofs over the esplanade and the stair court"},
{"op":"cut","above":3,"box":[286,216,362,254],"why":"roofs over the upper street east of the aqueduct"},
{"op":"cut","above":3,"box":[299,303,362,366],"why":"roofs over the gardens and the fountain court south of the esplanade"}]
N=[{"op":"notfloor","box":[184,y0,213,y1],"h":[6.5,20],"why":w+"' Coalition: roof tiles, wall tops and the upper side of the ground floor's ceiling; no stair leads up"} for w,y0,y1 in(("Peacekeepers",225,246),("Scouts",280,300))]
W={"op":"cut","h":-1.5,"box":[177,222,184,227],"why":"the street over the way to Rala Waterways"}
low=[{"source":"main","level":0,"box":[177,222,184,227],"h":[-9,-2]}]
json.dump({"format":"remapster-trim/2","trims":[
{"name":"street","why":"the streets, the bridge, the esplanade and the ground floor of the two coalition halls","target":[{"source":"main"},{"source":"sub"}],"exclude":low,"ops":S+N},
{"name":"waterway","why":"the same map with the street opened over the short covered way under the street from the quay stairs to the exit to Rala Waterways","target":[{"source":"main","level":0},{"source":"sub"}],"ops":S+[W]}]},open("out/trim.json","w"),indent=1)
