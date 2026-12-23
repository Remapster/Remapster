import json
trees={"op":"drop","names":["_win_w04l","_win_w05l","_win_m02"],"why":"tree crowns and palms: they hide streets and land, the game's map draws none"}
land=[*range(0,12),14,24,26,29,30,32,33,47,104,40,41,42,53,54,55,62,63,64,65,66,87,95,58,61,67,68,69,70,71,75,76,78,79]
keepland={"op":"keep","ids":[f"0:{i}" for i in sorted(set(land))],"why":"the two wooded capes, the hill west of the harbour and the far shores: the game's map draws them as land and no floor lies under them"}
tow={"op":"keep","ids":["0:114","0:270","0:272"],"why":"the lighthouse and the two stone pillars of the ringed jetties, drawn on the game's map, no floor under them"}
roofs=[
 {"op":"notfloor","box":[16,146,128,433],"h":[12.7,30],"why":"the wooded hilltop and shore west of the harbour, 15 to 20 yalm over the street: no way up"},
 {"op":"notfloor","box":[100.4,186.9,114.8,210],"h":[8.5,21.5],"why":"the roof and roof edges of the third warehouse: no way up"},
 {"op":"notfloor","box":[391,198.4,423.2,228.8],"h":[8.2,14.4],"why":"the grass roof and wall tops of the air travel agency: no way up"},
 {"op":"notfloor","box":[97.4,240,110,279],"h":[6.6,18.5],"why":"the cabin roof, mast and bowsprit of the guild's ship: no way up"},
 {"op":"notfloor","names":["_win_m02"],"why":"palm crown over the street"},
 {"op":"notfloor","box":[163.4,172.4,170,178.8],"h":[10.3,11.8],"why":"ornaments on the consulate's front wall"},
 {"op":"notfloor","box":[436,237,451.2,252],"h":[5.9,6.8],"why":"rim of the airship cabin's roof: not a storey"}]
cuts=[{"op":"cut","above":3,"why":"roofs and rock over the streets and rooms"},
 {"op":"cut","h":6.3,"box":[241,232,275,244.9],"why":"cabin roof and ceiling of Kususu's ship over its shop"},
 {"op":"cut","h":6.3,"box":[241,264,275,276.9],"why":"cabin roof and ceiling of the weapon shop's ship over its shop"},
 {"op":"cut","h":6.3,"box":[97.8,243.8,110,258.2],"why":"cabin roof and ceiling of the guild's ship over its room"},
 {"op":"cut","h":6.3,"box":[234,298.8,268,312],"why":"cabin roof and ceiling of the tailor's ship over its shop"}]
hallbox=[118,204.5,183,259.5]
under={"source":"main","box":[136.4,204,164.4,241],"h":[2.5,5.4]}
t={"format":"remapster-trim/1","layers":[
 {"name":"street","why":"the harbour streets, piers and ships, the shops, and the Orastery's terrace with its two outside stairs",
  "target":[{"source":"main"},{"source":"sub"}],"exclude":[{"source":"sa411"},dict(under,why="")],
  "ops":[trees,*cuts,keepland,tow,*roofs]},
 {"name":"orastery","why":"the Orastery's hall and the ground beside it, which lie under its terrace; the rest is as in street",
  "target":[{"source":"main"},{"source":"sub"}],"exclude":[{"source":"main","box":[136.4,197.8,164.4,241],"h":[5.4,16]}],
  "ops":[dict(trees),*[dict(c) for c in cuts],keepland,tow]}]}
del t["layers"][0]["exclude"][1]["why"]
json.dump(t,open("out/trim.json","w"),indent=1)
