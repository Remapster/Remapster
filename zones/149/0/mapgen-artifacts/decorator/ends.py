import json
from shapely.geometry import shape,box
for fn in ('walkable','reachable','barriers','stops'):
    d=json.load(open(fn+'.geojson'))
    for name,b in (('north end',box(960,715,1030,752)),('north beyond',box(960,700,1013,752)),('west end',box(490,905,540,945)),('west beyond',box(485,895,518,945))):
        for f in d['features']:
            g=shape(f['geometry'])
            if not g.is_valid: g=g.buffer(0)
            i=g.intersection(b)
            if not i.is_empty: print(fn,name,f.get('id'),[round(v) for v in i.bounds],round(i.area,1),{k:v for k,v in f['properties'].items() if k in('kind','level','h','beyond','stops','from','doubtful','reach')})
