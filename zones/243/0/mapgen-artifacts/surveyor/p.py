import json
b=[[[221.5,288.8,240.6,317],"433 and 434"],[[252.2,307.5,280.5,326],"431 and 432"],[[273.4,263.5,290.8,295.6],"435 and 436"]]
hall=[243,176,269,236]
t={"format":"remapster-trim/2","trims":[
{"name":"plaza","why":"the plaza and its courts, the hall's gallery and the palace, as the game map draws them",
 "target":[{"source":"main"}],
 "exclude":[{"box":x,"h":[-13,-2.4]} for x,r in b]+[{"source":"main","box":hall,"h":[-5,1.5]}],
 "ops":[{"op":"cut","above":3,"why":"roofs and trees over the plaza, the gallery and the palace"}]},
{"name":"below","why":"the embassy rooms under the plaza, and the hall's floor under its gallery",
 "target":[{"source":"main","level":0},{"source":"sub"}],
 "exclude":[{"source":"main","box":x,"h":[-3.5,3]} for x,r in b],
 "ops":[{"op":"cut","above":3,"why":"the gallery and the roofs over the lower floor"}]+
 [{"op":"cut","h":-3.4,"box":x,"why":"the plaza and the ceilings (at -3) over rooms "+r} for x,r in b]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
