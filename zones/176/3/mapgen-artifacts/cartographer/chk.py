import json
from shapely.geometry import shape,Point,Polygon,box
from shapely.ops import unary_union
import re
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s).group(1)
ps=[Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',sub)]) for sub in d.split('Z') if sub.strip()]
F=ps[0]
for p in ps[1:]:F=F.difference(p)
w10=Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',re.search(r'id="wall-10".*? d="([^"]+)"',s).group(1))])
print('wall-10 yalm2',w10.area/10.24)
G=F.difference(W.buffer(.5)).buffer(-1.5).buffer(1.5)
for p in sorted(getattr(G,'geoms',[G]),key=lambda p:-p.area)[:16]:print('unwalkable in floor',round(p.area/10.24,1),[round(v) for v in p.bounds])
for n,x,y in [('D9',499,1162),('J9',1298,1166),('I6',1169,767),('E9',650,1155),('F9',819,1152),('F9b',807,1172),('E9b',665,1132),('I6b',1162,796),('D10',520,1295)]:
  q=Point(x,y);print(n,'walk',W.contains(q),'reach',R.contains(q),'floor',F.contains(q),'reach area in box',round(R.intersection(q.buffer(25)).area/10.24),'walk',round(W.intersection(q.buffer(25)).area/10.24))
