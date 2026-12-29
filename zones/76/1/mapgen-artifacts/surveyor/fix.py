import json
d=json.load(open("out/trim.json"));o=d["trims"][0]["ops"]
s="cornices of the walls, ribs of the ceiling, tops of door frames and of the screens, 4 yalms and more over the floor: decoration, no stairs lead up"
o=[x for x in o if x.get("h")!=[0,30]]
k=[x for x in o if x["op"]=="keep"];o=[x for x in o if x["op"]!="keep"]
for b,t in (([200,281,240,336],"south-west, floor at -8 to -4 (a dead-end chamber at -16)"),([272,281,312,336],"south-east, floor at -8 to -4 (a dead-end chamber at -16)"),([240,309,272,336],"south chamber, floor at -4")):
    o.append({"op":"notfloor","box":b,"h":[0,30],"why":t+": "+s})
for x in o: 
    x["why"]=x["why"].replace("5 yalms and more","4 yalms and more")
d["trims"][0]["ops"]=o+k
json.dump(d,open("out/trim.json","w"),indent=1)
