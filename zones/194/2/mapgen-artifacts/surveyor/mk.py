import json
P={"center":([262.6,196.4,265.4,199.0],8),"nw":([214.6,182.0,217.4,184.6],0),"w1":([214.8,198.6,217.4,201.4],0),"w2":([230.6,198.6,233.2,201.4],0),"e1":([294.8,198.6,297.4,201.4],0),"e2":([310.6,198.6,313.2,201.4],0)}
t={"name":"halls","why":"all chambers, cells and corridors of the tower, with the ceilings off and the six stepped machine platforms standing",
"target":[{"source":"main","level":0}]+[{"source":"main","box":b,"h":[f+2.2,f+2.8]} for b,f in P.values()],
"ops":[{"op":"cut","above":3,"why":"ceilings, vaults and door lintels over the halls"},
{"op":"notfloor","box":[205,160,240.2,218],"h":[2.9,30],"why":"cornices and machine tops in the west wing, whose floor is at 0 and platforms at 2.5"},
{"op":"notfloor","box":[287.8,180,323,218],"h":[2.9,30],"why":"cornices and machine tops in the east wing, whose floor is at 0 and platforms at 2.5"},
{"op":"notfloor","box":[256.3,195.5,271.7,208.2],"h":[10.9,30],"why":"cornices and machine top in the middle chamber, whose floor is at 8 and platform at 10.5"},
{"op":"notfloor","box":[255.5,224,272.5,234],"h":[18,30],"why":"cornices in the entrance hall, whose floor is at 16"},
{"op":"notfloor","box":[214.0,165.7,218.0,170.2],"h":[1.5,2.9],"why":"flanks of the domed machine in the round chamber, too steep and closed to walk on"}]+[{"op":"notfloor","box":b,"h":[f-.3,f+.3],"why":"ground sealed inside the solid stone platform of a machine; the platform's top is the floor here"} for b,f in P.values()]}
json.dump({"format":"remapster-trim/2","trims":[t]},open("out/trim.json","w"),indent=1)
