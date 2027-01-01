import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The pale cross at H-6 and I-6 is a natural rock arch overhead, not a change of ground, and no skeleton lies under it, so the map rightly stays as it is there. The ways, walls and tunnels can be followed from Attohwa Chasm to both ends of the gully. Nothing new was found; only the line under the title is open, for the editors."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['changes']=[{"id":"F003","status":"open","why":"The title still says \"Map #1 - West Entrance\" over a map of the whole gully. It comes from zone.json, so the editors decide."}]
json.dump(d,open(p,'w'),indent=1)
