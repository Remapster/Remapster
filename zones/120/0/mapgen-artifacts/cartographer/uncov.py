import json,re
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
s=open('out/drawing.svg').read();L=[]
for m in re.finditer(r'<path [^>]*data-layer="walls"[^>]* d="([^"]+)"',s):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[1])]
    if m[1].endswith('Z'):p.append(p[0])
    L.append(LineString(p))
U=unary_union(L).buffer(4.5)
W=json.load(open('walkable.geojson'))
for f in W['features']:
  if f['properties']['piece']: continue
  for i,r in enumerate(f['geometry']['coordinates'][1:],1):
    h=Polygon(r).buffer(0); u=h.difference(U)
    for g in getattr(u,'geoms',[u]):
      if g.area>3: print(i,'hole area',round(h.area),'uncovered',round(g.area,1),[round(v) for v in g.bounds])
