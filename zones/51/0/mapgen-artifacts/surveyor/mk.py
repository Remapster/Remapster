import json
# (mouth floor height, boxes of the tunnel meshes, mouth end widened into the hollow)
T={"A":(20.1,[[210.6,212.5,213.4,224],[210.9,224,216.1,229.2]]),
"B":(12.1,[[274.8,194.9,283.5,200],[274.6,200,277.3,208],[271.9,208,277.1,213.2]]),
"C":(20.1,[[351.9,292.5,357.2,301.2],[344,298.6,352,301.3],[338.9,298.8,344,303.9]]),
"D":(12.1,[[192,354.6,203.5,357.3],[186.9,354.8,192,359.9]]),
"E":(12.1,[[224,330.7,235.5,333.4],[218.9,328.1,224,333.2]]),
"F":(12.1,[[282.6,304,285.3,315.5],[279.9,298.8,285.1,304]]),
"G":(20.1,[[88,258.6,99.5,261.3],[82.9,258.8,88,263.9]]),
"H":(20.1,[[144,434.7,155.5,437.4],[138.8,434.9,144,440.1]]),
"I":(4.1,[[168,380.5,173.1,389.3],[160,386.6,168,389.3],[154.8,386.9,160,392.1]]),
"J":(4.1,[[114.7,388.5,117.4,400],[112.1,400,117.2,405.1]]),
"K":(4.1,[[172.5,296,181.3,301.1],[178.6,288,181.3,296],[178.8,282.9,184,288]]),
"L":(20.1,[[192,314.7,203.5,317.4],[186.8,311.9,192,317.1]]),
"M":(4.1,[[128,282.8,133.1,291.5],[120,282.7,128,285.4],[114.8,282.9,120,288]]),
"N":(12.1,[[148.5,322.7,160,325.4],[160,320.1,165.1,325.2]])}
sel=[{"source":"main","level":0,"box":b,"h":[round(m-11.5,1),round(m+.6,1)]} for m,bs in T.values() for b in bs]
sea={"op":"notfloor","names":["goz_umi"],"why":"the surface of the sea, in the data as flat floor at 6.2 yalms"}
d={"format":"remapster-trim/2","trims":[
 {"name":"land","why":"the open ground, with the ground that lies over the tunnels",
  "target":[{"source":"main","level":0},{"source":"main","level":1}],"exclude":sel,
  "ops":[sea,{"op":"cut","above":3,"why":"trees, cliffs and hilltops over the ground"}]},
 {"name":"tunnels","why":"the 14 tunnels to Aydeewa Subterrane, Mamook and Halvung, which run down under the ground",
  "target":sel,
  "ops":[{"op":"cut","above":3,"why":"the ground, trees and tunnel ceilings over the tunnels"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
