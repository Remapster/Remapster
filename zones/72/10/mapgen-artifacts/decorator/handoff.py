import json
p='out/handoff.json'
d=json.load(open(p))
e=next(x for x in d if x['id']=='no-arrow-low-hall')
e['for']=['reviewer']
e['text']="No red one-way arrow stands at the ledge in the hall, on purpose (remark no-drop-low-hall): an unseen wall stops people there both ways, as stops.geojson has it too. The ledge line stays whole. Nobody reaches the low terrace south of it, so its outer walls are pale on purpose (the cartographer's ticket-2026-12-31, F-03, Z-01), while the ledge, the walls of the hall and the two pillars keep their full ink. The decor has nothing on the terrace."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
