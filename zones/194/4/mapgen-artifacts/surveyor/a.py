import json
t={"format":"remapster-trim/2","trims":[{"name":"halls","why":"the only storey: the stairs down from the entrance, the grid of chambers, the large hall and the round end chamber",
"target":[{"source":"main","level":0}],
"ops":[
{"op":"cut","above":3,"why":"ceilings, vaults and lintels over the halls and stairs"},
{"op":"cut","h":7.4,"box":[338.7,258.9,349.1,269.1],"why":"the upper half of the machine in the round chamber, which hangs from the ceiling with its four arms over the floor; the domed lower half ends at 7.3"},
{"op":"keep","box":[341.8,260.7,346.2,267.3],"h":[-0.9,7.4],"why":"the domed lower half of the machine, which stands on the floor of the round chamber"},
{"op":"notfloor","box":[239,244,338.7,284],"h":[3.2,13],"why":"wall cornices, the top of the collision boxes and orbs on the six devices, and the ledge on one pillar: over 3 yalms up, no way leads there"},
{"op":"notfloor","box":[338.7,258.9,349.1,269.1],"h":[2.6,18],"why":"the sides and top of the machine and its arms, and the cornice of the round chamber"},
{"op":"notfloor","box":[211.9,257,226,271],"h":[10.9,14],"why":"wall cornices and lamps in the chamber at the turn of the stairs, whose floor is at 8"},
{"op":"notfloor","box":[207.9,230.3,224.1,235.4],"h":[19.8,21.7],"why":"wall cornices of the entrance corridor, whose floor is at 16"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
