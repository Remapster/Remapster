import json
R='out/trim.json'
prof=[(317.8,3.2),(320.8,6.6),(320.9,7.4),(323.8,9),(326,10.2),(328.8,11.9),(341.5,4.6)]
def hw(y):
    for (a,b),(c,d) in zip(prof,prof[1:]):
        if a<=y<=c: return b+(d-b)*(y-a)/(c-a)
ys=[317.8,319.3,320.8,323,325,327,330.5,332.5,334.5,336.5,338.5,340,341.5]
tg=[]
for cx,h in ((224,[139,141]),(288,[155,157])):
    for a,b in zip(ys,ys[1:]):
        w=hw((a+b)/2)-0.35
        tg.append({"source":"main","h":h,"box":[round(cx-w,1),a,round(cx+w,1),b]})
d={"format":"remapster-trim/2","trims":[
 {"name":"halls","why":"all chambers and corridors, and the two teleporter halls at the height people walk in from, with the ring and its rails over the shaft",
  "target":[{"source":"main","h":[157.5,168]}],
  "ops":[{"op":"cut","above":1.8,"why":"ceilings, vaults and the upper part of the walls over the halls and corridors"},
   {"op":"notfloor","box":[120,155,392,355],"h":[168,200],"why":"tops of walls and gate frames and the sills of the high windows, 2 to 20 yalms over the floor beside them: nobody gets up there"},
   {"op":"notfloor","box":[211,322,301,342],"h":[167.3,167.8],"why":"tips of the six upright fins round the teleporter rings, 5 yalms over the ring"}]},
 {"name":"shafts","why":"the bottoms of the two shafts under the teleporter rings: the data has a flat floor at 140 (west) and 156 (east). The boxes follow the inside of the shaft; the corners of that flat floor lie outside its walls, where nothing is drawn",
  "target":tg,
  "ops":[{"op":"cut","above":1.5,"why":"the teleporter ring, its rails and the hall round it, over the shaft bottom"}]}]}
json.dump(d,open(R,'w'),indent=1)
