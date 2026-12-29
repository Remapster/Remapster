import json,re,subprocess
t=json.load(open("out/trim.json"));o=t["trims"][0]["ops"]
o.append({"op":"drop","names":["me3_wl_st1","me3_wl_st2","me3_wl_st3"],"why":"the great walls of the shaft, scenery 50 yalms and more below the halls"})
C=[(119,258,-113.2),(407,146,-103.2),(263,178,-133.2),(295,338,-113.2),(247,354,-113.2),(151,178,-93.2),(231,146,-123.2),(359,402,-103.2)]
# double chambers: two centres in one box
D=[([171.3,326.2,211,350],-93.2),([187.2,166.2,211,206],-103.2),([331.2,182.2,371,206],-103.2),([331.2,326.2,355,366],-93.2)]
for x,y,h in C: o.append({"op":"notfloor","box":[x-12,y-12,x+12,y+12],"h":[h-.15,h+.1],"why":"closed hollow inside the stone sill, 3.4 yalms under the floor of the chamber"})
for b,h in D: o.append({"op":"notfloor","box":b,"h":[h-.15,h+.1],"why":"closed hollow inside the stone sill, 3.4 yalms under the floor of the double chamber"})
json.dump(t,open("out/trim.json","w"),indent=1)
