import json
W="tops of wall mouldings and arch caps, over a man's height up the wall: nobody gets there"
def nf(box,lo,why=W): return {"op":"notfloor","box":box,"h":[lo,30],"why":why}
S=W+" (one box for each piece of the stairway, as its floor climbs)"
ops=[{"op":"cut","above":3,"why":"ceilings and vaults over the halls and ways"},
 nf([225,176,290,222],2.4,W+"; also the rails and orbs on the six platforms"),
 nf([242,146,254.5,161],10),
 nf([268,142,285,162],17),
 nf([245,161,251,165],9.5,S),nf([245,165,251,169],7,S),nf([245,169,251,173],4.6,S),nf([245,173,251,176],2.4,S),
 nf([254.5,149,260,155],11,S),nf([260,149,264,155],12.8,S),nf([264,149,268,155],15.2,S)]
for x in ([252.3,254.7],[257.3,259.7]):
  for v in (190.4,200,209.6):
    ops.append({"op":"notfloor","box":[x[0],v-1.15,x[1],v+1.15],"h":[-0.6,-0.4],"why":"the hall's paving runs on inside a solid stone platform: nobody can stand there; the platform's top, 2.5 yalm higher, is the floor here and shows"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"tower",
 "why":"the whole floor of the tower: entrance way, stairways, central hall with its six platforms, and the two side halls",
 "target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
