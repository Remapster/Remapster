import json
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
f=json.load(open('walkable.geojson'))['features']
g=[shape(x['geometry']) for x in f if x['geometry']['type'].endswith('Polygon')]
print(f[0]['properties'],g[0].bounds)
u=unary_union([x.buffer(0) for x in g])
for x,y in((1505,922),(1473,910),(1390,990),(678,1214),(1344,544),(1088,800),(512,1248)):
  d=box(x-20,y-20,x+20,y+20).difference(u)
  for p in getattr(d,'geoms',[d]):
    if p.area>5: print((x,y),[round(v,1) for v in p.bounds],round(p.area,1),[round(v,1) for v in p.centroid.coords[0]])
print('scan')
from shapely.geometry import Polygon
for p in getattr(u,'geoms',[u]):
  for r in p.interiors:
    q=Polygon(r); b=q.bounds
    if 40<q.area<400 and min(b[2]-b[0],b[3]-b[1])>6: print([round(v) for v in b],round(q.area),[round(v) for v in q.centroid.coords[0]])
