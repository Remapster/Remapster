import json
cuts=[{"op":"cut","above":3,"why":"ceilings of the tunnels and halls"}]
for b,w in (([114,260,180,318],"ceiling of the deep western tunnels nobody reaches, floor -22.4 to -19.8"),
            ([180,290,194,318],"ceiling of the deep tunnel from the west to the south-west hall"),
            ([221.5,306,238,318],"ceiling of the deep tunnel and basin east of the south-west hall")):
    cuts.append({"op":"cut","h":-18,"box":b,"why":w})
t={"format":"remapster-trim/2","trims":[
 {"name":"canal","why":"the canal's tunnels, halls and basins, their ceilings off",
  "target":[{"source":"main"}],"exclude":[{"source":"main","box":[246,261,270,270],"h":[-14.5,-9]}],"ops":cuts},
 {"name":"lower-corridor","why":"the same without the ramp down from the middle hall, so that the lower corridor and round room under it show",
  "target":[{"source":"main"}],"exclude":[{"source":"main","box":[246,261,268,270],"h":[-4,9]}],
  "ops":cuts+[{"op":"drop","ids":["0:9","0:562","0:481"],"why":"the ramp and its joints, which lie over the lower corridor"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)
