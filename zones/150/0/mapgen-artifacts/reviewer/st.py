import json
d=json.load(open("stops.geojson"))
print({k:v for k,v in d.items() if k!="features"})
for f in d["features"]: print(json.dumps(f)[:1500])
r=json.load(open("reachable.geojson"))
print({k:v for k,v in r.items() if k!="features"})
for f in r["features"]: print(json.dumps(f["properties"])[:500])
