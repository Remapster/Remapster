import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=shape(f['geometry'])
    for p in getattr(g,'geoms',[g]):
        for r in p.interiors:
            from shapely.geometry import Polygon
            q=Polygon(r)
            if q.area>8: print({k:v for k,v in f['properties'].items() if k in('level','kind','id')},[round(x) for x in q.bounds],round(q.area))
