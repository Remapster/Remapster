import json,re
from shapely.geometry import shape,Polygon
D=open('out/drawing.svg').read()
R=[(shape(x['geometry']).buffer(0),x['properties']) for x in json.load(open('reachable.geojson'))['features']]
W=[(shape(x['geometry']).buffer(0),x['properties']) for x in json.load(open('walkable.geojson'))['features']]
for i in list(range(37,47))+[49,50,51,52]:
    d=re.search(f'id="floor-{i}" .*? d="([^"]*)"',D).group(1)
    p=Polygon([tuple(map(float,t.split(','))) for t in re.findall(r'[\d.]+,[\d.]+',d)])
    print('floor-%d'%i,[int(v) for v in p.bounds],round(p.area/10.24))
    for n,S in(('W',W),('R',R)):
        for g,q in S:
            a=g.intersection(p).area/10.24
            if a>3: print('   ',n,round(a,1),{k:v for k,v in q.items() if k!='kind'}, [int(v) for v in g.bounds] if g.area<9000 else 'big')
