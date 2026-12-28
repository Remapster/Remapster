import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
for f in d['features']:
    if f['properties'].get('piece') in (0,1,2,3,4):
        g=shape(f['geometry'])
        g=g.simplify(1.0)
        ps=[g] if g.geom_type=='Polygon' else g.geoms
        for p in ps: print(f['properties']['piece'],[(round(x),round(y)) for x,y in p.exterior.coords])
