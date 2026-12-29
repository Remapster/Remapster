import json
d=json.load(open('walkable.geojson'))
from collections import Counter
for f in d['features']:
    g=f['geometry'];p=f['properties']
    polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for po in polys:
        for h in po[1:]:
            xs=[a[0] for a in h];ys=[a[1] for a in h]
            print({k:p[k] for k in list(p)[:4]}, [round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))])
