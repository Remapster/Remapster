import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=shape(f['geometry']); print(f['properties'],g.bounds)
    for r in [g.exterior,*g.interiors]:
        s=r.simplify(1.2); print(len(r.coords),'->',len(s.coords),' '.join(f'{x:.0f},{y:.0f}' for x,y in s.coords))
