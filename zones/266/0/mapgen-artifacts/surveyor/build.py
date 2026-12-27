import json
cell=lambda b:"ABCDEFGHIJKLMNO"[int(((b[0]+b[2])*2-64)//128)]+"-"+str(int(((b[1]+b[3])*2-64)//128)+1)
alc=[([356.6,317.3,364.4,325.6],0,'K-11'),([131.6,253.9,139.2,261.6],20,'D-9'),([147.5,188.6,155.1,196.2],20,'E-7'),([356.8,237.8,364.6,245.4],40,'L-8'),([340.7,204.5,348.4,212.1],40,'K-7'),([212.8,316.4,220.4,324.2],-40,'G-11'),([292.7,332.4,300.4,340.2],-40,'J-11'),([165.5,364.6,172.5,372.3],0,'F-12'),([387.6,332.4,395.3,339.4],20,'M-11'),([164.8,334.4,172.4,341.6],0,'F-11')]
A=[{"source":"main","box":b,"h":[h-1.5,h+2]} for b,h,_ in alc]
river=[{"source":"main","box":[229.8,270.5,240,296.8],"h":[-22,-5.9]},{"source":"main","box":[240,270.5,256.2,277.2],"h":[-22,-14]},{"source":"main","box":[256.2,270.5,266.3,296.8],"h":[-22,-5.9]}]
south=[{"source":"main","box":[272.2,318.5,298.4,325.2],"h":[-41.8,-34]},{"source":"main","box":[288.2,313.2,298.4,318.5],"h":[-41.8,-33]},{"source":"main","box":[293.6,286.6,304,313.2],"h":[-40,-17]},{"source":"main","box":[304,286.6,314.4,312.8],"h":[-23,1.2]}]
low=river+south+A
rav=dict(name="ravine",why="all open ground, terraces and ledges, and the two tunnels to the exits",
 target=[{"source":"main","level":0},{"source":"main","level":1}],exclude=low,
 ops=[{"op":"drop","names":["_ma_tree*","ma_el_tree*","_ma_el_tree*","ma_tree1","_ma_yashi*","_ma_leaf*","_ma_shige*"],"why":"trees, palms, ferns and bushes whose leaves lie over the ground"},
 {"op":"cut","above":3,"box":[53,142,80,185],"why":"roof of the tunnel to Woh Gates"},
 {"op":"cut","above":3,"box":[416,142,448.5,185],"why":"roof of the tunnel to Dho Gates, and the rock over it"}])
cav=dict(name="caves",why="floor under other floor: the two caves, and the hollows under the ledges at the climbing places",target=low,exclude=[],
 ops=[{"op":"cut","above":3,"box":[229.5,270.3,266.5,297],"why":"terrace, river bed and rock over the cave behind the river"},
 {"op":"cut","above":3,"box":[272,286.4,314.6,325.4],"why":"terraces and rock over the cave from the camp up to J-10"}]
 +[{"op":"cut","above":3,"box":b,"why":f"the overhanging ledge at the climbing place in {c}"} for b,h,_ in alc for c in [cell(b)]])
for b,h in [([229.5,345,240,361],-36.5),([224,361,234.5,371.5],-43.5),([218.5,361,224,371.5],-45.5),([213.5,361,218.5,371.5],-53.5),([197.5,345,218.5,361],-54)]:
    cav["ops"].append({"op":"cut","h":h,"box":b,"why":"terrace and rock over the closed cave from the basin in G-11 down to F-11; it slopes, so it is cut in steps"})
for b in ([213.5,217,240,228],[229.5,197,254,217]):
    cav["ops"].append({"op":"cut","h":6.8,"box":b,"why":"meadow and rock over the closed cave from G-7 to H-6, which nobody reaches"})
cav["tracing"]={"shortest_line_yalm":20}
del cav["exclude"]
json.dump({"format":"remapster-trim/2","trims":[rav,cav]},open('out/trim.json','w'),indent=1)
