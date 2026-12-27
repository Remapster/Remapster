import json
nf=[{"op":"notfloor","box":[150,140,360,360],"h":[-4,0],"why":"invisible sheets at -3 yalm under the ring of islands (lnd fans without texture, no path reaches them): no ground is there, the sky shows"},
{"op":"notfloor","box":[136,130,381,326],"h":[53,54.2],"why":"invisible sheets at 53.6 yalm under the four outer islands, whose floor is at 68 to 70"},
]
for b in ([249,132,263,161],[145,207,174,226],[338,207,367,226],[185,316,208,344],[304,316,327,344]):
    nf.append({"op":"notfloor","box":b,"h":[14,15.5],"why":"invisible sheet at 14.9 yalm under a teleport tower's landing"})
nf.append({"op":"notfloor","box":[246,359,265,378],"h":[44,46.2],"why":"invisible sheet at 44.5 to 45.8 yalm under the landing of the Hall of the Gods"})
t={"format":"remapster-trim/2","trims":[{"name":"gardens","why":"the garden islands as people see them","target":[{"source":"main"},{"source":"sub"}],"ops":nf+[{"op":"cut","above":3,"why":"trees, gates and towers over the gardens"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
