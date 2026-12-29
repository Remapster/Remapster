import json
d=json.load(open("walkable.geojson"))
print(d.keys(), len(d["features"])); f=d["features"][0]
print(f["properties"], f["geometry"]["type"], str(f["geometry"]["coordinates"])[:200])
from collections import Counter
print(Counter(tuple(sorted(x["properties"])) for x in d["features"]))
