import json
from shapely.geometry import shape, box
for n,b in {'F6':box(750,722,778,752),'K6':box(1370,772,1396,826)}.items():
    print('==',n)
    for f in ('barriers','reachable','walkable'):
        for x in json.load(open(f+'.geojson'))['features']:
            g=shape(x['geometry'])
            if not g.intersects(b): continue
            i=g.intersection(b).simplify(.4)
            print(f,x.get('id'),{k:v for k,v in x['properties'].items() if k in('level','h','kind','doubtful','reach','height','why')},i.wkt[:1100])
