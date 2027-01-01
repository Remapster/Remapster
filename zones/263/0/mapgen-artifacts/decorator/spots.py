import json
from shapely.geometry import shape,Point
fs=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
fs=[g for g in fs if g.area>0]
for p in [(1065,1469),(1152,1388),(1489,976)]:
    print(p,'distance to floor px',round(min(g.distance(Point(p)) for g in fs),1))
