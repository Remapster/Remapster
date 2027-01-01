import json
p='out/handoff.json'
d=json.load(open(p))
d=[e for e in d if e['id']!='low-hall-out-of-reach']
for e in d:
    if e['id']=='no-drop-arrow':
        e['for']=['reviewer']
        e['text']="There is no red arrow at the ledge on purpose (remark no-drop-low-hall): in the game an unseen wall stops people there, both ways. stops.geojson has the same wall. The ledge line ledge-t0d5c8 stays whole. The low terrace beyond it has pale outer walls, as Akaden decided on 2026-12-31 (ticket-2026-12-31); nothing of the decor lies on it."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
