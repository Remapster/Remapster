import json
W="cave ceilings over the floor"
def c(b): return {"op":"cut","above":3,"box":b,"why":W+"; in four boxes that leave out the south-east cave, whose floor the data counts as unreached"}
ops=[c([0,0,512,295.9]),c([0,295.9,297.5,512]),c([297.5,325,314,512]),c([314,335,512,512]),
 {"op":"cut","h":-26.5,"box":[297.5,295.9,360,335],"why":"ceiling of the south-east cave, reached by the ivy at (303, 296)"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole dungeon: caves and tunnels, no floor over other floor","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
