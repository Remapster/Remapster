import json
from shapely.geometry import shape, box, LineString
b=box(1125,1085,1205,1222)
for f in ('barriers','reachable','stops','walkable'):
    for x in json.load(open(f+'.geojson'))['features']:
        g=shape(x['geometry']); 
        if not g.intersects(b): continue
        i=g.intersection(b)
        print(f,{k:v for k,v in x['properties'].items()},i.geom_type,i.bounds,i.wkt[:900] if f!='walkable' else '')
