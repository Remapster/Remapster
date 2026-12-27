import json
c=lambda b,w,a=4:{"op":"cut","above":a,"box":b,"why":w}
ops=[
c([165,244,181.5,254],"rock over the tunnel to the west exit, z3x0"),
c([317.5,208,342,221],"rock over the tunnel to the middle east exit, z3x4"),
c([317.5,244,342,254.5],"rock over the tunnel to the upper east exit, z3x2"),
c([258,266.5,263.5,276.5],"rock over the short tunnel between the middle terrace and the way south of it"),
c([282.5,230,293,240],"roof of the big hut in the north of the upper terrace, floor inside"),
c([282.5,256,293,266],"roof of the big hut in the south of the upper terrace, floor inside"),
c([262.4,243,273,253],"roof of the big hut in the west of the upper terrace, floor inside"),
c([308.5,243,317.5,253],"roof of the big hut on the top terrace, floor inside"),
c([310.2,209.8,317.5,218],"roof of the big hut in the north-east, floor inside"),
c([292.8,295.4,300.6,303],"roof of the big hut in the south, floor inside"),
]
T={"west, north":[211.5,201.5,218,208],"west, by the crossing, two towers":[211.5,239,218,256],
"north-east":[296.5,185.5,303.5,192],"middle terrace, north":[240,238,246.5,244.7],
"middle terrace, south":[241.5,248,251,257.5],"upper terrace, north":[265,237,276,243],
"upper terrace, south":[265.5,252.4,272,258.7],"top terrace, north":[298,239.5,304,245.2],
"top terrace, south":[297,248.8,304.5,257.6],"below the upper lift stop":[253,208,263,216.8],
"south-west yard":[230,275,240.5,282.5],"south":[245,299.3,255.2,306],
"above the south terrace":[246.8,283.5,252.6,289.3]}
ops+=[c(b,f"watchtower platform and what hangs from it, floor around its foot ({k})") for k,b in T.items()]
ops.append({"op":"drop","ids":["0:428"],"why":"the winch and its wheels over the lift; the platform at its upper stop lies under it"})
low={"name":"lower","why":"what lies under the fort trim: the tunnel to the south exit z3x6 under the south terrace, and the foot of the lift",
"target":[{"source":"main","box":[236,294,246,303],"h":[19,22.5]},{"source":"main","box":[240.3,215.6,242.7,218],"h":[25,28]}],
"ops":[c([236.5,294,257,305],"rock and terrace over the tunnel to the south exit, z3x6"),
{"op":"drop","ids":["0:428","0:430","0:673"],"why":"the lift's platform at its upper stop, its winch and the bridge from it: they lie over its foot and the slope"}]}
json.dump({"format":"remapster-trim/2","trims":[{"name":"fort","why":"the whole fort: its yards, terraces, huts and tunnels, and the upper stop of the lift",
"target":[{"source":"main"}],"ops":ops},low]},open('out/trim.json','w'),indent=1)
