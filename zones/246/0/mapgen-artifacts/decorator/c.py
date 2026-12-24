import json
from shapely.geometry import shape,Point,box
W=json.load(open('walkable.geojson'))
for f in W['features']:
    s=shape(f['geometry']); b=s.intersection(box(946,839,994,902))
    if b.area>5: print(f['properties'],b.geom_type,[ (round(p.area),[round(v) for v in p.bounds]) for p in getattr(b,'geoms',[b])])
