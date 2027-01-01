import json,shapely
from shapely.geometry import shape
d=json.load(open('walkable.geojson'));print(d.keys(),len(d['features']),d['features'][0]['properties'])
for i,f in enumerate(d['features']):
    g=shape(f['geometry'])
    if g.area>300: print(i,f['properties'],[round(v) for v in g.bounds],round(g.area),g.geom_type,f['geometry']['coordinates'][0][0][:1])
