import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',s).group(1)
F=Polygon()
for r in re.findall(r'M[^MZ]*Z',d):
    F=F.symmetric_difference(Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',r)]).buffer(0))
def load(f): return [(x['properties'],shape(x['geometry']).buffer(0)) for x in json.load(open(f))['features']]
R=load('reachable.geojson'); W=load('walkable.geojson')
print(R[0][0]); print([round(v) for v in R[0][1].bounds],[round(v) for v in F.bounds])
r=unary_union([g for p,g in R]); 
u=F.difference(r.buffer(2)).buffer(-2).buffer(2)
for g in sorted(getattr(u,'geoms',[u]),key=lambda g:-g.area)[:14]:
    q=g.representative_point(); print('unreached floor',round(g.area),'px2 at',round(q.x),round(q.y),[round(v) for v in g.bounds])
o=r.difference(F.buffer(3)).buffer(-2).buffer(2)
for g in sorted(getattr(o,'geoms',[o]),key=lambda g:-g.area)[:8]:
    q=g.representative_point(); print('reached, not drawn',round(g.area),round(q.x),round(q.y),[round(v) for v in g.bounds])
