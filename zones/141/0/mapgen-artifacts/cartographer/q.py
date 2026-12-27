import json
from shapely.geometry import shape,LineString
d=json.load(open('walkable.geojson'));P=[shape(f['geometry']) for f in d['features']]
def v(x,a,b):
  for i,p in enumerate(P):
    r=p.intersection(LineString([(x,a),(x,b)]))
    if not r.is_empty: print(x,i,[tuple(round(c) for c in (g.bounds[1],g.bounds[3])) for g in getattr(r,'geoms',[r])],end='; ')
  print()
for x in range(680,722,5): v(x,975,1010)
for x in range(1268,1337,6): v(x,840,880)
for x in range(1262,1326,6): v(x,978,1006)
for x in range(940,982,4): v(x,1180,1210)
for x in (1036,): 
  for y in range(1068,1112,5):
    r=P[0].intersection(LineString([(1025,y),(1060,y)]));print(y,[round(c) for g in getattr(r,'geoms',[r]) for c in (g.bounds[0],g.bounds[2])])
