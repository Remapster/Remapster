import json
box=[232.1,249.5,246.5,262.6]
cut={"op":"cut","above":3,"why":"rock ceilings over the tunnels and chambers"}
ice={"op":"drop","ids":["0:1324","0:545","0:1155"],"why":"two ice columns and the frozen waterfall: they hide walkable floor round their feet, and the game map draws none of them"}
rims={"op":"drop","ids":["0:1618","0:1741"],"why":"ice rims round two doorways: they lie over the floor of the doorway"}
nf=[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in [
 ([316.7,318.3,322.5,321.7],[9.1,17.2],"ledges of the frozen waterfall"),
 ([210.0,256.7,212.4,259.1],[-3.56,-1.96],"flank of an ice column"),
 ([287.1,310.7,290.6,312.2],[9.44,11.54],"ice rim of a doorway"),
 ([285.4,247.1,288.8,249.2],[-1.86,-0.36],"ice rim of a doorway"),
 ([268.9,283.8,271.1,285.7],[4.64,6.54],"shoulder of a rock pillar"),
 ([306.3,300.9,308.2,303.1],[12.64,14.54],"shoulder of a rock pillar"),
 ([226.3,252.9,228.2,255.1],[0.64,2.54],"shoulder of a rock pillar")]]
t=[{"name":"upper","why":"the whole map with the upper of the two chambers at H-8, 28 yalms over the lower one",
 "target":[{"source":"main"}],"exclude":[{"box":box,"h":[-10,18]}],"ops":[cut,ice,rims]+nf},
 {"name":"lower","why":"the whole map with the lower chamber at H-8, the upper one taken away",
 "target":[{"source":"main"}],"exclude":[{"box":box,"h":[18,50]}],
 "ops":[dict(cut,why="rock ceilings, and the upper chamber at H-8 with them: it is excluded from the target, so the cut lies over the lower floor"),ice,rims]}]
json.dump({"format":"remapster-trim/2","trims":t},open('out/trim.json','w'),indent=1)
