import json
for f in json.load(open("stops.geojson"))["features"]: print(f["properties"],f["geometry"]["coordinates"])
