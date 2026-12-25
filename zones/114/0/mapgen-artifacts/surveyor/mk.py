import json,sys
T=[("the west tunnel, to Western Altepa Desert",[([162.8,271.9,168,277.2],[-40.1,-29]),([168,274.1,176,277.3],[-32.1,-25]),([176,274.8,181.2,280],[-28,-16]),([178.7,280,181.9,288],[-20.1,-13]),([171.8,288,181.2,292],[-15,-3.6])]),
("the north tunnel, to Western Altepa Desert",[([287.9,178.8,293.2,184],[-20.1,-9.5]),([290.7,184,293.9,192],[-12.1,-5.7]),([288,192,293.2,197.2],[-8.1,3]),([284,195,288,203.2],[0,12.4])]),
("the tunnel to Quicksand Caves in the north-east",[([319.8,210.8,325.2,213.2],[-10.3,0]),([322.8,213.2,325.2,221.2],[-10.3,0]),([325.2,218.8,341.2,221.2],[-10.3,0]),([338.8,221.2,341.2,226.7],[-10.3,0])]),
("the tunnel to Quicksand Caves in the middle",[([253.4,258.8,269.2,261.2],[-10.3,3.9]),([266.8,261.2,269.2,269.2],[-10.3,3.9]),([269.2,266.8,277.2,269.2],[-10.3,3.9]),([274.8,269.2,277.2,272.2],[-10.3,3.9])]),
("the tunnel to the Cloister of Tremors",[([242.8,269.3,245.2,277.2],[-10.3,4.1]),([245.2,274.8,261.2,277.2],[-10.3,4.1]),([258.8,277.2,261.2,285.1],[-10.3,4.1]),([261.2,282.8,264.2,285.1],[-10.3,4.1])]),
("the east tunnel, to Korroloka Tunnel",[([332,260.8,336.2,269.6],[-4,12.4]),([336,266.8,341.2,272],[-8.1,3]),([338.8,272,344,277.2],[-16,-5]),([344,274.7,352.2,277.9],[-20.1,-13])]),
("the tunnel to Quicksand Caves in the south",[([242.7,309.3,245.2,322.7],[-26.3,-4.1]),([231.8,322.7,245.2,325.2],[-26.3,-12])])]
S=[{"source":"main","level":0,"box":b,"h":h} for _,l in T for b,h in l]
d={"format":"remapster-trim/2","trims":[
{"name":"desert","why":"the open desert from above: nothing hides it but what lies over the seven tunnels, which have a trim of their own","target":[{"source":"main","level":0},{"source":"main","level":1}],"exclude":S,"ops":[]},
{"name":"tunnels","why":"the seven tunnels to the exits, under the desert and its cliffs: "+"; ".join(n for n,_ in T),"target":S,
 "ops":[{"op":"cut","above":2,"why":"the ground, the cliffs and the ceilings over the tunnels (a tunnel is about 3 yalms high)"}]}]}
json.dump(d,open("out/trim.json","w"),indent=1)
