import json,sys
H=float(sys.argv[1]); R=float(sys.argv[2]); S=float(sys.argv[3])
t={"format":"remapster-trim/2","trims":[
 {"name":"tenth-floor","why":"the whole storey at 143 to 147: halls, corridors, the lift platform, and the foot of both spiral ramps where the corridors meet them",
  "target":[{"source":"main","h":[143,146.5]}],
  "ops":[{"op":"cut","h":H,"why":"vaults and ceilings, the corridor walls that bulge over the floor's edge from 146.4 up, and the upper turns of the ramps"}]},
 {"name":"ramps","why":"the floor above that storey: both spiral ramps up to the eleventh floor (map 158/2)",
  "target":[{"source":"main","h":[146.5,163]}],
  "ops":[{"op":"cut","above":R,"why":"the ceilings over the ramps"}]},
 {"name":"lift-shaft","why":"the ledge at 112 to 127 round the lift shaft, under the great hall",
  "target":[{"source":"main","h":[78,128]}],
  "exclude":[{"source":"main","box":[250.5,250.5,261.5,261.5],"h":[78,82]}],
  "ops":[{"op":"cut","above":S,"why":"the hall floor and the lift platform over the shaft"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)
