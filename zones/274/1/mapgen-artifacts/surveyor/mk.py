import json
O='notfloor'
ops=[{"op":"cut","above":3,"why":"ceilings, roofs and upper walls of the halls, chambers and corridors"},
{"op":O,"box":[271.8,196.9,288.2,198.6],"h":[140.6,167],"why":"ledges of the carved gate front on the north wall of the central shaft, over the way at 140; ornament nobody stands on"},
{"op":O,"box":[271.8,196.9,288.2,198.6],"h":[114,139.5],"why":"ledges of the same gate front below the way at 140, on the shaft's wall; ornament nobody stands on"}]
for b,h,w in [([402.5,231.2,404.5,232.8],[182.5,184.2],"top of a door frame"),([338.5,199.2,340.5,200.8],[172.5,174.2],"top of a door frame"),([219.5,231.2,221.5,232.8],[172.5,174.2],"top of a door frame"),([279.2,91.5,280.8,93.5],[182.5,184.2],"top of a wall lamp"),([279.2,338.5,280.8,340.5],[182.5,184.2],"top of a wall lamp")]:
  ops.append({"op":O,"box":b,"h":h,"why":w+", 13 yalms over the floor"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"halls","why":"all halls, chambers and corridors in one picture; no walkable floor lies over other floor","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
