import json
p="out/trim.json"; d=json.load(open(p))
a=d["trims"][0]["ops"]
a[3]={"op":"cut","above":3,"box":[318,236,410,280],"why":"the rock over the lower cave, with the upper cave in it; elsewhere the cliffs and rock pillars stay whole"}
b=d["trims"][1]["ops"]
b[1]={"op":"cut","above":3,"box":[318,236,410,280],"why":"the rock over the upper cave"}
json.dump(d,open(p,"w"),indent=1)
