import json
S=lambda b,h:{"source":"main","box":b,"h":h}
lava=[S([232,110,281,161],[-23.2,-22.7]),S([359,207,409,257],[-23.2,-22.7]),S([135,223,153,241],[-23.1,-22.7]),
S([119,255,153,289],[-24.1,-22.5]),S([151,255,169,273],[-23.2,-22.7]),S([247,175,265,193],[6.9,7.3]),
S([279,175,313,209],[5.9,7.45]),S([375,159,393,193],[-4.1,-3.7]),S([375,143,393,161],[-3.1,-2.7]),
S([407,223,425,241],[-3.1,-2.7]),S([359,255,377,273],[-13.1,-12.7]),S([247,239,265,257],[-13.1,-12.7]),
S([183,303,201,321],[-3.1,-2.7]),S([263,367,281,385],[-3.1,-2.7]),S([247,415,265,433],[-13.1,-12.7]),
S([327,239,345,273],[-16.2,-11.9]),S([279,120,345,320],[-41.2,-40.7])]
ch=[[279,224,297,304],[327,144,345,240]]
low=[S(b,[-16.5,-3]) for b in ch]+[S([317,175,329,185],[-16.5,-6]),S([300,215,308,233],[3,21])]
up=[S(b,[0,20]) for b in ch]+[S([317,175,329,185],[0,20]),S([300,215,308,233],[21.01,40])]
T=[{"name":"halls","why":"the whole map as walked: caves, halls, and the upper walks and bridges of the two chasms",
"target":[{"source":"main"}],"exclude":lava+low,
"ops":[{"op":"cut","above":2.5,"why":"ceilings and cave roofs over the floor"}]},
{"name":"lower","why":"the same map without its upper walks: the low walks of the two chasms and the ways under two tunnels",
"target":[{"source":"main"}],"exclude":lava+up,
"ops":[{"op":"cut","above":2.5,"why":"ceilings, and the upper walks and tunnels over the low ways"}]},
{"name":"lava","why":"the flat sheets of lava, which run on under the rock floor",
"target":[{"source":"main","level":0}],"exclude":[],
"ops":[{"op":"cut","above":1,"why":"everything over the lava, also the rock floor that lies on it"}]}]
json.dump({"format":"remapster-trim/2","trims":T},open('out/trim.json','w'),indent=1)
