import json,re
from shapely.geometry import Polygon,shape
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
w=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties'].get('level')==0])
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',open('out/drawing.svg').read())[1]
R=[Polygon([tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',p)]) for p in d.split('Z') if p.strip()]
F=R[0]
for h in R[1:]: F=F.difference(h)
print('floor valid',F.is_valid,[x.is_valid for x in R])
for n,x in (('drawn, not walkable',F.difference(w)),('walkable, not drawn',w.difference(F))):
    x=x.buffer(-2).buffer(2)
    print(n)
    for p in sorted(getattr(x,'geoms',[x]),key=lambda p:-p.area):
        if p.area>25: print(' ',round(p.area),[round(v) for v in p.bounds])
from shapely.geometry import Point
for q in ((872,1127),(885,1160),(1130,664),(1046,1511),(890,1130)):
    print(q,'floor',F.contains(Point(q)),'outer',R[0].contains(Point(q)),'holes',[h.contains(Point(q)) for h in R[1:]],'walkable',w.contains(Point(q)))
