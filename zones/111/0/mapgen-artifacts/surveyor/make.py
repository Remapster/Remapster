import json
T=[("H-8",252,264,"v",60),("H-10",268,328,"v",0),("I-8",304,260,"h",0),("G-9",216,300,"h",40),("I-7",276,224,"v",20),("F-7",188,224,"v",100)]
towers=[[249.0,265.0,255.0,271.9],[265.0,321.0,271.0,327.0],[304.9,257.0,311.0,263.0],[217.0,297.0,223.0,303.0],[273.0,225.0,279.0,231.0],[185.0,225.0,191.0,231.0]]
full=[[248.1,264.0,255.9,272.0],[264.1,320.0,271.9,328.0],[304.0,256.1,312.0,263.9],[216.0,296.1,224.0,303.9],[272.1,224.0,279.9,232.0],[184.1,224.0,191.9,232.0]]
kai=[[251.1,260.1,252.9,267.9],[267.1,324.1,268.9,331.9],[300.1,259.1,307.9,260.9],[212.1,299.1,219.9,300.9],[275.1,220.1,276.9,227.9],[187.1,220.1,188.9,227.9]]
base=[60,0,0,40,20,100]
trees={"op":"drop","names":["_gar_w13_h","_gar_w14_h"],"why":"the fir trees: their crowns hide snow people walk on"}
g=[trees,
 {"op":"cut","above":3,"box":[309,127.9,315,144],"why":"the roof of the Fei'Yin gate's tunnel"},
 {"op":"cut","above":3,"box":[293,144,330.4,152.5],"why":"the front wall and arches of the Fei'Yin gate, which lean over the floor"},
 {"op":"cut","above":3,"box":[304,152.5,321,158],"why":"the two fangs in front of the Fei'Yin gate"},
 {"op":"cut","above":3,"box":[138,330.2,167,342],"why":"the rock over the tunnel to Ranguemont Pass"},
 {"op":"cut","above":3,"box":[167,337,173,342],"why":"the rock over the tunnel to Ranguemont Pass, its mouth"},
 {"op":"cut","above":3,"box":[265.5,352,272,368],"why":"the rock over the tunnel to Batallia Downs, its mouth"},
 {"op":"cut","above":3,"box":[257,368,272,398],"why":"the roof of the tunnel to Batallia Downs"}]
for b,k in zip(full,base): g.append({"op":"cut","above":3,"box":b,"why":"upper part of the Pso'Xja tower with its floor at %d: its foot and inner floor stay"%k})
s=[trees]+[{"op":"cut","above":3,"box":b,"why":"snow and tower over the stairs down from the Pso'Xja tower at height %d"%k} for b,k in zip(kai,base)]
P=[[251.1,260.1,252.9,264.6],[267.1,327.4,268.9,331.9],[300.1,259.1,304.6,260.9],[212.1,299.1,216.6,300.9],[275.1,220.1,276.9,224.6],[187.1,220.1,188.9,224.6]]
s+=[{"op":"cut","h":k-1.5,"box":b,"why":"the snow over the lower half of the stairs at height %d"%k} for b,k in zip(P,base)]
json.dump({"format":"remapster-trim/1","layers":[
 {"name":"glacier","why":"the open glacier, its canyons, tunnels and tower floors","target":[{"source":"main"}],
  "exclude":[{"source":"main","box":b,"h":[k-11.3,k-0.9]} for b,k in zip(kai,base)],"ops":g},
 {"name":"tower-stairs","why":"the six stairways that go down under the snow from the Pso'Xja towers","target":[{"source":"main","box":b,"h":[k-11.3,k-0.9]} for b,k in zip(kai,base)],"ops":s}]},open("out/trim.json","w"),indent=1)
