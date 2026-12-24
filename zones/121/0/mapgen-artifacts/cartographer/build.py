import json,sys
from shapely.geometry import *
from shapely.ops import unary_union
from shapely import affinity
fs=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
def L(w,*p): return LineString(p).buffer(w,join_style=1)
U=unary_union([fs[0],fs[1],fs[2],fs[3],
 L(4,(706,971),(712,978),(716,984)), L(3.5,(872,1168),(880,1166),(890,1168)), L(3.5,(996,1356),(1004,1357),(1013,1357)),
 box(1176,1229,1194,1238)])
P=[n for n in [U.buffer(0)]]
U=U.buffer(1.5).buffer(-1.5)
if U.geom_type!='Polygon': 
  print([ (g.area,g.bounds) for g in U.geoms]); U=max(U.geoms,key=lambda g:g.area)
def fill(p,a):
  p=max(getattr(p,'geoms',[p]),key=lambda g:g.area)
  return Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>a])
U=fill(U,100)
U=fill(max([U.buffer(3).buffer(-3)],key=lambda g:g.area),100)
def bay(cx,cy,r,ox,oy): 
  return LineString([(cx,cy),(ox,oy)]).buffer(r)
ways=[L(5.2,(658,1024),(665,1033),(665,1048),(668,1060)),
 L(5.2,(896,1048),(910,1050),(922,1047),(924,1034),(926,1026)),
 L(5.2,(917,1246),(920,1254),(921,1264),(917,1276),(902,1280)),
 L(5.2,(1190,1212),(1187,1232),(1194,1244),(1210,1246))]
pits=[bay(652,1040,7,642,1041),bay(910,1036,7.5,903,1026),bay(908,1263,7,900,1255),bay(1201,1231,7.5,1211,1222)]
def big(g): return [h for h in getattr(g,'geoms',[g]) if h.area>14]
U=fill(U.union(unary_union([p.buffer(3) for p in pits]).intersection(U.buffer(3))).difference(unary_union(pits)).union(unary_union(ways)).buffer(.8).buffer(-.8),100)
for i in range(14):
  n=big(U.difference(U.buffer(-5.4).buffer(5.7)))
  if not n: break
  U=fill(U.union(unary_union(n).buffer(0.6)).buffer(.3).buffer(-.3),100)
print(i,[(round(h.area),[round(c) for c in h.bounds]) for h in n])
print(U.geom_type,U.area,[(round(Polygon(r).area),[round(c) for c in r.bounds]) for r in U.interiors])
json.dump(mapping(U),open('scratch/u.json','w'))
