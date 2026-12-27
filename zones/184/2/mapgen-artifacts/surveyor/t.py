import json
s=[289,289,319,320]
d={"format":"remapster-trim/2","trims":[
 {"name":"floor2","why":"the second floor: halls, corridors and the foot of each spiral stair",
  "target":[{"source":"main","level":0},{"source":"main","level":1,"box":[289,297,304.5,305],"h":[15,17]}],
  "ops":[
   {"op":"cut","above":2.2,"why":"ceilings and the inward-leaning tops of the walls, and the upper turns of the south-east spiral stair"},
   {"op":"notfloor","box":[145,150,360,288.5],"h":[19.4,24.2],"why":"tops of the bulges in the corridor walls, 4 to 8 yalms over the floor; nobody gets up there"},
   {"op":"notfloor","box":[180,288.5,288.5,330],"h":[19.4,24.2],"why":"the same bulges, and the web of strands over the corridor at 256,303"},
   {"op":"notfloor","box":[312.6,311.5,360,330],"h":[19.4,24.2],"why":"the same bulges, along the south-east corridor"},
   {"op":"notfloor","box":[289,297,304.5,304.5],"h":[11,13],"why":"a hollow under the floor of the stair room, the underside of the stair model; the floor at 15.4 to 16 closes it"}]},
 {"name":"stairs-up","why":"the south-east spiral stair up to the third floor, and the piece of third floor over the south room",
  "target":[{"source":"main","box":s,"h":[16.3,29]},{"source":"main","box":[249,313,263,327],"h":[31,32]}],
  "ops":[{"op":"cut","above":2.2,"why":"ceiling over the spiral stair, and the walls leaning over it"}]}]}
json.dump(d,open("out/trim.json","w"),indent=1)
