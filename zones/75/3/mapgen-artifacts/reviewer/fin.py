import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The six teleporter platforms are now the stencil teleporter-aht-urhgan, upright, 20 px, at the six places the remark names, and the old squares and discs are gone. Halls, chambers, corridors, stairs, plinths and the wall cross are whole, and every spot can be reached. No fault found."
d['remarks']={"decorator:platform-stencil":"followed"}
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
