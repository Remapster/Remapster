import json,re
from shapely.geometry import shape,Polygon,box
from shapely.ops import unary_union
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s).group(1)
from shapely.geometry import Polygon
rs=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',q)] for q in d.split('Z') if q.strip()]
F=Polygon(rs[0],[r for r in rs[1:]]).buffer(0)
R=F.difference(W)
for g in sorted(R.geoms,key=lambda g:-g.buffer(-3).area):
    a=g.area/10.24
    if g.buffer(-2).area/10.24>8: print(round(a,1),round(g.buffer(-3).area/10.24,1),[round(v) for v in g.bounds],len(g.interiors),tuple(round(c) for c in g.representative_point().coords[0]))
print('---')
for i,g in enumerate(sorted(R.geoms,key=lambda g:-g.buffer(-3).area)[:11]):
    g=g.buffer(-2.5).buffer(2.5) 
    g=max(getattr(g,'geoms',[g]),key=lambda q:q.area).simplify(1.2)
    print(i,' '.join(f'{x:.0f},{y:.0f}' for x,y in g.exterior.coords))
    for r in g.interiors: print('   hole',round(Polygon(r).area/10.24,1),' '.join(f'{x:.0f},{y:.0f}' for x,y in r.coords))
