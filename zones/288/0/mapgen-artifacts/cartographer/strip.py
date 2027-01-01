import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('reachable.geojson'))['features']
print(g[0]['properties'], len(g))
R=unary_union([shape(f['geometry']).buffer(0) for f in g])
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s).group(1)
rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',r)] for r in d.split('M')[1:]]
ps=sorted((Polygon(r).buffer(0) for r in rings),key=lambda p:-p.area)
F=ps[0]
for p in ps[1:]: F=F.difference(p)
print('floor',F.area,'reach',R.area,'walk',W.area,'F-R',F.difference(R).area,'W-R',W.difference(R).area)
