import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='cleft-ledges']
h.append({"id":"cleft-ledges","for":["reviewer"],"applies_to":{"box":[738,822,790,1207]},
"text":"The four ledges in the side clefts of the west terrace (ledge-9 to ledge-12, ticket-2026-12-31, F001) are in the floorplan and lie on the height steps of heightmap.arena. They get no red arrow: nobody is known to reach the clefts, and stops.geojson lists no drop."})
json.dump(h,open(p,'w'),indent=1)
