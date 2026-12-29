import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='stub-closed']
h.append({"id":"stub-closed","for":["reviewer"],"text":"The textures and the walkable floor show a short cave end east of the cave, x 942 to 960. Seen from inside the cave, rock closes its mouth, and the game map draws a wall there. The floorplan leaves it out, and so do I.","applies_to":{"box":[940,918,962,938]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
