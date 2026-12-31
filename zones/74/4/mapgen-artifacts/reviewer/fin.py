import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and complete. The four teleporter platforms are now the stencil teleporter-aht-urhgan, 20 px, upright and at the places asked for, and the old drawing of them is gone. Walls, doorways, stairs and columns are right; no findings."
d['remarks']={"decorator:platform-stencil":"followed: teleporter-north, -northeast, -south and -southwest are the stencil at 20 px, not turned, with their middles at the four given places; none of the old platform shapes is left."}
json.dump(d,open(p,'w'),indent=1)
