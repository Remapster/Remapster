import json,re
from shapely.geometry import LineString,Point,MultiPoint
from shapely.ops import unary_union
d=open('out/drawing.svg').read()
L=[]
for m in re.findall(r'data-layer="walls"[^>]* d="([^"]*)"',d):
    for sub in m.split('M')[1:]:
        q=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',sub)]
        if 'Z' in sub:q.append(q[0])
        if len(q)>1:L.append(LineString(q))
U=unary_union(L)
fl=re.search(r'id="floor-1"[^>]* d="([^"]*)"',d).group(1)
from shapely.geometry import Polygon
r=[Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',x)]).buffer(0) for x in fl.split('M')[1:]]
F=r[0]
for h in r[1:]:F=F.difference(h)
for f in json.load(open('barriers.geojson'))['features']:
    c=f['geometry']['coordinates']; c=c if isinstance(c[0],list) else [c]
    P=[p for p in c if F.contains(Point(p[0]+2,p[1]+2)) and U.distance(Point(p[0]+2,p[1]+2))>6]
    if len(P)>=5:
        xs=[p[0] for p in P];ys=[p[1] for p in P]
        print(f['id'],len(P),'of',len(c),(min(xs),min(ys),max(xs),max(ys)),{k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))})
