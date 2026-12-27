import json
W="the shoulders and top of an arch across the corridor: nobody stands there, and they lift the cut off the floor below"
ar=[]
def a(b,f): ar.append({"op":"notfloor","box":b,"h":[round(f+1.3,1),round(f+16,1)],"why":W})
for v,f in((218,4.9),(224.6,2.8),(231,.9)): a([253.8,v,258.2,v+2],f)
for u0,u1,f in((240,242.4,.5),(233.8,236,-1.5),(227.2,229.6,-3.5),(269.8,272,.5),(276,278.4,-1.5),(282.4,284.8,-3.5)): a([u0,253.8,u1,258.2],f)
for v in(275,283): a([253.8,v,258.2,v+2],.4)
for c in(3,2,1.5):
 d={"format":"remapster-trim/2","trims":[{"name":"hall","why":"the entrance hall and its four corridors, all on one storey","target":[{"source":"main","level":0}],"ops":[{"op":"cut","above":c,"why":"the roof of the hall, the vaults and arches of the corridors, and the upper part of the walls, which lean in over the edge of the floor"}]+ar}]}
 json.dump(d,open(f"{__import__('sys').argv[1]}/n{c}.json","w"),indent=1)
