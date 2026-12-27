import json
d=json.load(open("walkable.geojson"))
print(d.keys(), len(d["features"]))
for f in d["features"][:3]+d["features"][-3:]: print(f["properties"])
