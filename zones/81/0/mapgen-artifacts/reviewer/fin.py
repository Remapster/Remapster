import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both things the ticket asks for are on the map: the outer line of San d'Oria's city wall runs on north beside the inner one to the end, and the three trees stand beside their roads. Ways, cliffs, river and both exits are sound. Nothing is left to fix."
d['remarks']={"decorator:ticket-2026-12-31":"followed: city-outer turns at (668, 755) and runs north to y 572, where city-inner-west ends too, 8 px beside it and about 8.5 px on the slanted piece; no loose end stays at the west corner. tree-9, tree-12 and tree-30 stand clear of road-2 and road-6"}
d['new']=[]
d['changes']=[{"id":"F005","status":"fixed","why":"Measured crown against road: tree-9 is 3.1 px clear of road-2, tree-12 2.5 px clear of road-2 and road-6, tree-30 2.3 px clear of road-6 and the cliff, and its crown ends above the tip of wall-17. Both roads read unbroken at zoom 5 and 12."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
