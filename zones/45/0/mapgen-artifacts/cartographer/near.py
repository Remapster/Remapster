import json
from shapely.geometry import shape,box
b=box(1140,580,1215,650)
for f in('barriers','stops','features'):
    d=json.load(open(f+'.geojson'))
    for x in d['features']:
        g=shape(x['geometry'])
        if g.intersects(b): print(f,[round(v) for v in g.bounds],json.dumps(x['properties'])[:300])
