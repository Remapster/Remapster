import json
from collections import Counter
g=json.load(open("walkable.geojson")); print(len(g["features"]), g["features"][0]["properties"])
