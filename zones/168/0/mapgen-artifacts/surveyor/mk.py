import json
hollow="floor mesh buried inside the solid stage: nobody stands under it"
N=lambda box,h,why:{"op":"notfloor","box":box,"h":h,"why":why}
ops=[{"op":"cut","above":3,"why":"cave roof and hall ceiling over the floor"},
{"op":"keep","ids":["0:43"],"why":"the stone tablet and its plinth, the hall's landmark, whole; it hides no floor people walk on"},
{"op":"drop","ids":["0:9","0:10"],"box":[264.3,210.0,269.8,214.6],"h":[1.2,12.5],"why":"the arch over the doorway from the corridor to the hall (door _4o0)"},
{"op":"drop","ids":["0:54"],"why":"the door leaf _4o0: an opening (E-01), it stands on the floor"},
{"op":"drop","ids":["0:32"],"box":[236.0,275.0,242.6,277.9],"h":[-2.0,4],"why":"broken corridor wall hanging over the way from the cave up into the corridor"},
{"op":"notfloor","ids":["0:43"],"why":"tops and ledges of the tablet and plinth: an altar stone, no floor"},
N([261.5,105.8,272.7,125.6],[2.2,5.65],"ground buried under the plinth of the tablet"),
N([245.5,130.8,288.5,134.3],[-0.7,0.15],hollow),
N([242.2,130.8,245.5,136.3],[-0.7,0.15],hollow),
N([288.5,130.8,291.9,136.3],[-0.7,0.15],hollow),
N([256.0,134.3,278.0,137.5],[-0.7,0.15],hollow),
N([259.5,137.5,274.5,141.0],[-0.7,0.15],hollow),
N([262.4,141.0,271.6,145.0],[-0.7,0.15],hollow),
N([250.8,151.3,253.6,154.1],[4,9],"shoulder of a pillar"),
N([280.2,166.0,283.0,168.8],[4,9],"shoulder of a pillar"),
N([261.1,210.8,272.9,212.5],[7.1,8.2],"top of the door arch"),
{"op":"notfloor","ids":["0:114","0:96","0:95","0:93","0:94"],"why":"boulders and roots of rock against the tunnel wall, not walked on"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"chamber","why":"the whole map: tunnel, corridor and hall; no walked floor lies over another","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
