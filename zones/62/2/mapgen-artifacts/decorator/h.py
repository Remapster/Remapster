import json
p='out/handoff.json';d=json.load(open(p))
for e in d:
  if e['id']=='lava-stays-ochre':
    e['text']="decor.svg has no water: the map has only lava. The cartographer drew the canyons and the small pools as pits, which compose fills (W-12); the two lakes of the cavern (J-9 to K-10) have no fill, by remark lava-lakes. They get none from the decorator either (M-04)."
d.append({"id":"map-1-arrows-place","for":["reviewer"],"applies_to":{"box":[700,1105,1500,1262]},"text":"Remark drops-to-map-1: the arrows stand at (708,1248) at F-10, (1150,1247) at I-10 and (1480,1120) at L-9, K 0.36. The spots in the remark are where the ways fade out; the arrows stand before that, on the whole part and in the middle between the walls. No ledge line crosses them: the remark wants none."})
json.dump(d,open(p,'w'),indent=2)
