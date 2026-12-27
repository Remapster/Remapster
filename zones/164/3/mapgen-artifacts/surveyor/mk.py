import json
hut=[{"op":"notfloor","ids":["0:6001","0:6009"],"why":"roof of the open hut on the wooden stage"},
 {"op":"drop","ids":["0:6001","0:6009"],"why":"roof of the open hut: its stage is the floor"}]
cut={"op":"cut","above":2.5,"why":"ceilings and overhanging cave walls"}
ops=[
 {"op":"notfloor","box":[286,206,304,222],"h":[12.5,13.2],"why":"top of the ceiling slab of the upper hall"},
 {"op":"notfloor","box":[160,236,325,268],"h":[6.6,7.2],"why":"top of the ceiling slabs of the lower corridors, 7 yalms over their floor"},
 {"op":"notfloor","names":["db02_box*"],"why":"stacked crates"},
 {"op":"notfloor","names":["db02_tana*"],"why":"shelves in the upper hall"}]+hut+[cut]
b=[258.5,216,264,221]
t=[{"name":"tunnels","why":"the caves, halls and stairs with their ceilings off, and the raised platform at the cave's north-east door","target":[{"source":"main"}],
 "exclude":[{"source":"main","box":b,"h":[-8,-4]}],"ops":ops},
 {"name":"under-platform","why":"the cave floor under the raised platform at the north-east door","target":[{"source":"main","box":b,"h":[-8,-4]}],
 "ops":hut+[{"op":"drop","ids":["0:509"],"why":"the raised wooden platform: the cave floor runs on under it"},cut]}]
json.dump({"format":"remapster-trim/2","trims":t},open("out/trim.json","w"),indent=1)
