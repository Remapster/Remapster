import json
d=["_objd1_h","_objd2_h","_objd3_h","_objd4_h","_objd5_h","_objd6_h"]
back=["back_3_m","back_4_m","back_5_m"]
ops=[
{"op":"drop","names":back,"why":"far mountains round the gully, out of reach: scenery; two of them lie over the south-east tunnel"},
{"op":"cut","above":2,"box":[155,300,178,322],"why":"roof of the south-west tunnel"},
{"op":"cut","above":2,"box":[173,294.5,184,320],"why":"roof of the south-west tunnel at its mouth, and the rock over it"},
{"op":"cut","above":2,"box":[321.5,293.5,370,397],"why":"roof of the south-east tunnel and the rock over its mouth"},
{"op":"cut","above":4,"box":[199,138,240,179],"why":"the rock arch with four legs that spans the northern arena, 9 to 20 yalms over floor people walk on"},
{"op":"drop","names":d,"why":"twelve giant plants with broad leaves over the floor of both southern hollows"},
{"op":"notfloor","names":d,"why":"tops of the leaves of the giant plants (F-05)"},
{"op":"notfloor","box":[172,114,188.6,191],"h":[-1,24],"why":"a shelf of the cliff mesh buried 6 to 13 yalms inside the solid rock west of the arena; no way in"},
{"op":"notfloor","box":[172,114,222,131.5],"h":[10,24],"why":"the same buried shelf north of the arena"},
{"op":"notfloor","box":[251.5,161.5,260.8,182],"h":[0.5,12],"why":"the buried shelf inside the rock east of the arena; no way in"},
{"op":"notfloor","box":[251.5,182,260.8,187.6],"h":[0.5,4],"why":"south end of the same buried shelf, under the rock's slope"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"ground","why":"the gully floor, its hollows and the two tunnels; no floor lies over other floor","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
