import json
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
g=[shape(f['geometry']).buffer(0) for f in d['features']]
p=max(g,key=lambda q:q.area)
for e in (0,.2,.5):
  for nm,q in(('all',p),('no tunnel',p.difference(box(940,850,1100,950)))):
    q=q.buffer(-e); parts=list(q.geoms) if hasattr(q,'geoms') else [q]
    f=lambda x,y:[i for i,z in enumerate(parts) if z.contains(Point(x,y))]
    print(e,nm,'west camp',f(860,930),'low ground',f(1020,1050),'low east',f(1150,900),'west slope end',f(972,977),'east camp',f(1250,1215))
