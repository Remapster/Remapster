import json
d=json.load(open('out/trim.json'));o=d['trims'][0]['ops']
o[0]={"op":"cut","above":3,"box":[260,80,420,420],"why":"the cave's roof over the walked part, from the pool to the south tunnel"}
o[1]["ids"]=["0:218","0:219","0:316","0:317","0:320","0:326","0:329","0:330"]
o[1]["why"]="upper shelves of the two storage racks and the crates on the first one: chests and crates only, no ladder or ramp up; they hide the rack floor people walk on"
o[2]={"op":"cut","h":10,"box":[90,80,260,320],"why":"the west shore: its rock ledges lie 4 to 9 yalms up, so only the cave's roof goes"}
json.dump(d,open('out/trim.json','w'),indent=1)
