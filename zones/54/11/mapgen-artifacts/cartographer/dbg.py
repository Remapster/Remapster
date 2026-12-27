import json,sys,re,math
sys.path.insert(0,'scratch')
from data import *
import shapely
from shapely.geometry import shape,Polygon,LineString,Point,MultiLineString,box
from shapely.ops import unary_union,linemerge
P=lambda p:Polygon(p).buffer(0)
G=lambda g:list(getattr(g,'geoms',[g])) if not g.is_empty else []
grid=lambda g:shapely.set_precision(g,1)
fs=json.load(open('walkable.geojson'))['features']
W=unary_union([shape(f['geometry']).buffer(0.4) for f in fs])
hard=unary_union([P(p) for p in CUT.values()]); legs=unary_union([P(p) for p in LEG.values()]); ships=unary_union([P(p) for p in SHIP.values()])
A=W.difference(unary_union([hard,ships]))
A=unary_union([A,*[P(p) for p in LEG.values()]])           # legs are cut again below, so the shore meets them
A=A.buffer(-3).buffer(3.0).intersection(A)
A=unary_union([g for g in G(A) if g.area>900])
A=unary_union([A,*[P(p) for p in ADD]]).difference(hard)
A=A.buffer(1.2).buffer(-1.2)
near=A.buffer(4).intersection(ships.buffer(4)); A=A.union(near.intersection(A.buffer(4)).buffer(0)).difference(ships)
A=A.buffer(-1).buffer(1)
A=unary_union([Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>30]) for g in G(A) if g.area>900])
A=grid(A.simplify(1.5)).difference(hard.buffer(-.8))
A=grid(A.difference(legs))
A=unary_union([Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>30]) for g in G(A) if g.area>500])
exitbox=box(700,680,762,762)
EX=grid(A.intersection(exitbox)); A=grid(A.difference(exitbox))
tun=P(TUNNEL); mouth=[LineString([(1120,948),(1133,948)]),LineString([(1120,972),(1133,972)])]
A=grid(A.difference(tun).difference(unary_union([P(q) for i,q in CHAMBER if q[0]==q[-1]])))
ships=grid(ships)
planks={k:grid(unary_union([P(q) for q in v])) for k,v in PLANK.items()}
K=unary_union(list(planks.values()))

print(planks['wreck-south'].wkt); h=P(SHIP['wreck-south']).exterior.difference(K.buffer(-.4)); print([ (len(g.coords),g.length,g.coords[0],g.coords[-1]) for g in G(h)])
