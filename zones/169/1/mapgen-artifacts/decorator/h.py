import json
p='out/handoff.json'; h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='bridge-ponds':
        h[i]={"id":"no-water","for":["reviewer"],"applies_to":{"box":[726,729,1191,1194]},
        "text":"There is no water on this map, as the remark canal-is-dry says: the five ponds of the last run are taken out. That goes before W-12 and before the brief's tables Water and Hollows with water, the small hollows in the hall included. The sunk canal ends at (922,736) and (1114,1120) are plain dry floor, no ponds and no pits."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
