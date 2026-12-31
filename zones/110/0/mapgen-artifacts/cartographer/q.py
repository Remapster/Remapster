import json
from shapely.geometry import shape,Point,LineString,box
for f in ['walkable','reachable','barriers','stops']:
    g=json.load(open(f+'.geojson'));print(f,len(g['features']),{k:v for k,v in g.items() if k!='features'})
    print({k:(v if len(str(v))<200 else '..') for k,v in g['features'][0]['properties'].items()},str(g['features'][0]['geometry'])[:200])
    for p in [(1395,1350),(1345,1320),(1365,1335),(560,1310),(580,1285),(1365,900),(1480,1100),(1466,1095),(1440,940)]:
        if f in('walkable','reachable'):
            print(p,[x['properties'] for x in g['features'] if x['geometry']['type'][-7:]!='String' and shape(x['geometry']).buffer(0).contains(Point(p))][:3])
g=json.load(open('stops.geojson'))
for x in g['features']:
    s=shape(x['geometry'])
    for n,b in [('partings',box(550,1270,630,1340)),('chain1',box(1340,785,1385,890)),('c2',box(1410,940,1440,985)),('c3',box(1460,1065,1490,1115)),('c4',box(1335,1280,1420,1390))]:
        if s.intersects(b): print(n,x['properties'],[round(v) for v in s.bounds])
