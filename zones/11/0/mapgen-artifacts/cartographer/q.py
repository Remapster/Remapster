import json
from shapely.geometry import shape,box
from shapely.validation import make_valid
d=json.load(open('walkable.geojson'))
G={f['properties']['piece']:make_valid(shape(f['geometry'])) for f in d['features']}
c=G[0].intersection(box(1380,1260,1480,1380)).simplify(0.6)
for g in getattr(c,'geoms',[c]): print([(round(x),round(y)) for x,y in g.exterior.coords], [ [(round(x),round(y)) for x,y in r.coords] for r in g.interiors])
f=json.load(open('features.geojson'))
from collections import Counter
print(Counter((x['properties'].get('kind'),) for x in f['features']))
print([x['properties'] for x in f['features']][:3])
