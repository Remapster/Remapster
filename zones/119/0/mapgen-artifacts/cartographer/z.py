import json
from shapely.geometry import shape
for f in json.load(open('walkable.geojson'))['features']:
    s=shape(f['geometry'])
    print(f['properties'],round(s.area),[round(v) for v in s.bounds])
