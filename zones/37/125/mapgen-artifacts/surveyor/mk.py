import json
sel=[{"source":"main","box":b,"h":h} for b,h in [
([160,224,191,272.5],[-0.3,3.2]),([321,224,352,272.5],[-0.3,3.2]),([208.6,276,256.2,316],[-0.1,3.5]),([256.2,276,303.6,316],[-0.1,3.5])]]
exc=[{"source":"main","box":b,"h":h} for b,h in [
([174,236.5,190,259.5],[-0.1,3.2]),([322,236.5,338,259.5],[-0.1,3.2]),
([208.6,286,220.6,292.1],[-0.1,3.5]),([243.6,300.6,254,306],[-0.1,3.5]),([256.6,286,268.6,292.1],[-0.1,3.5]),([291.6,300.6,302,306],[-0.1,3.5])]]
nf=[{"op":"notfloor","box":[155,95,356,412],"h":[8.2,20],"why":"tops of wall windows, lamps and pillars and the thin beams under the ceilings: ornament 1.5 yalm and more over the highest walked floor (6.6)"},
{"op":"notfloor","box":[222,385,242.5,408],"h":[-4.2,-3.8],"why":"unseen plate across the open shaft under the west portal: nothing is drawn at its height, the first thing below is the dark backdrop at -11 to -13"},
{"op":"notfloor","box":[269.8,385,290.5,408],"h":[-20.2,-19.8],"why":"unseen plate across the open shaft under the east portal: nothing is drawn at its height, the first thing below is the dark backdrop at -27 to -29"}]
json.dump({"format":"remapster-trim/2","trims":[
 {"name":"main","why":"the halls, corridors, balconies and the portal platforms, ceilings off","target":[{"source":"main"}],"exclude":exc,
  "ops":[{"op":"cut","above":2,"why":"ceilings, arches, beams and leaning walls over the halls and corridors"}]+nf},
 {"name":"under","why":"the lower floor of the west, east and two square halls, also where a balcony, ledge or upper walk lies over it","target":sel,
  "ops":[{"op":"cut","above":2,"why":"balconies, ledges, upper walks and ceilings over the lower floor of these four halls"}]}]},open('out/trim.json','w'),indent=1)
