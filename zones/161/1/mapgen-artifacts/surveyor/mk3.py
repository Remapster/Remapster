import json
ids=lambda a:["0:%d"%i for i in a]
W=[157,158,159,160,161,162,163,173]; E=[164,165,166,167,168,169,170,171,172]
t={"format":"remapster-trim/2","trims":[{"name":"castle","why":"the whole map: one storey of halls and corridors, open at the top between high walls",
"target":[{"source":"main","level":0},{"source":"main","level":1,"box":[181,205,322,290]}],
"ops":[
{"op":"cut","above":3,"box":[165,165,320.5,345],"why":"upper walls, wall tops and spikes over the edges of the halls and corridors; there are no ceilings"},
{"op":"cut","box":[320.5,258,362,270],"above":3,"why":"the ceiling of the tunnel to Xarcabard, 9 yalms over its floor"},
{"op":"cut","box":[181,241,184.6,254.8],"h":25,"why":"the west gate front, over the two aisles (floor at 20) and the gate step (floor at 24)"},
{"op":"notfloor","box":[165,165,300,345],"h":[40.5,62],"why":"tops and ledges of the outer walls to the west, north and south, 17 yalms and more over the halls: nobody gets up there"},
{"op":"notfloor","box":[316,165,320.5,345],"h":[28.5,50],"why":"top and ledges of the outer wall to the east, 17 yalms and more over the corridor: nobody gets up there"},
{"op":"notfloor","box":[181,205,290,290],"h":[26.6,33],"why":"tops of the hall walls at 31.5 and the ledges just under them, 2.6 yalms and more over the highest hall floor (24): a rim 1 to 2 yalms wide with nothing leading up to it"},
{"op":"drop","ids":ids([242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257]),"why":"the outer walls to the north and south, far from any floor; the game map does not draw them"},
{"op":"keep","ids":ids(W+[238]),"why":"the outer wall to the west, which the game map draws as a line"},
{"op":"keep","ids":ids(E+[239]),"why":"the outer wall to the east, which the game map draws as a line"}]}]}
json.dump(t,open("scratch/r3.json","w"),indent=1)
