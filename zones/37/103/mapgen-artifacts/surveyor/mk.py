import json
W="the flat square floor low in the lift shafts runs on here behind the walls of the room: no surface is drawn there, and nobody can stand in the wall. The box takes a narrow edge of the open shaft too, which still shows"
ops=[{"op":"cut","above":0.5,"why":"the ring, the bridge and the walls of the lift rooms, which lie over the floor of the shaft"}]
for v0,v1,e in ((293,297,211),(297,304,206.5),(308,315,205.5),(315,323.5,210.5)):
    m=432-e  # mirrored about x 216
    for a,b in ((200,e),(m,e+80),(m+80,312)):
        ops.append({"op":"notfloor","box":[a,v0,b,v1],"h":[-94.2,-77.8],"why":W})
t={"format":"remapster-trim/2","trims":[
 {"name":"halls","why":"the two halls, the corridors south of them, and the bridge, ring and disc in the two lift rooms, without vaults",
  "target":[{"source":"main","box":[170,175,342,261.5]},{"source":"main","box":[170,261.5,342,335],"h":[-77.7,-68.5]}],
  "ops":[{"op":"cut","above":2,"why":"vaults, the lift rooms of the storeys above, and the upper part of the wall feet that lean over the edge of the floor"}]},
 {"name":"shafts","why":"the flat floor low in each lift shaft, under the ring: -78 in the west, -94 in the east",
  "target":[{"source":"main","box":[190,285,242,335],"h":[-78.2,-77.8]},{"source":"main","box":[270,285,322,335],"h":[-94.2,-93.8]}],"ops":ops}]}
json.dump(t,open("out/trim.json","w"),indent=1)
