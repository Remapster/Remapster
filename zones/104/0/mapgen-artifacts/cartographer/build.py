import json,sys,re
sys.path.insert(0,'.');sys.path.insert(0,'scratch')
import numpy as np,shapely,measure as M
from shapely.geometry import shape,Point,Polygon,LineString,box,MultiPolygon
from shapely.ops import linemerge,unary_union,snap
from scipy import ndimage as nd
z=np.load('scratch/h.npz');h=z['h'];sl=z['sl'];bad=np.isnan(h)
m=(sl<0.8)&~bad;l,n=nd.label(m)
def reg(seeds,open_=1.6):
    k=np.zeros_like(m)
    for x,y in seeds:k|=l==l[y-440,x-400]
    k=nd.binary_dilation(k,iterations=3)
    r=W.intersection(M.mask_polygon(k,1.0,(400,440))).buffer(-open_).buffer(open_)
    return r
W=shapely.union_all([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['kind']=='walkable'])
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda q:q.area)
R=big(reg([(1105,1105),(700,1080),(1060,1100),(980,1220)]))
V=big(reg([(830,700)]).intersection(box(760,580,950,740)))
print('valley',V.bounds,V.area)
# --- water
river_box=[box(1025,750,1215,1500),box(1030,1160,1180,1520),box(1150,1090,1275,1480)]
rb=unary_union([box(1060,760,1115,885),box(1098,870,1210,1115),box(1065,1110,1180,1212),box(1165,1110,1225,1275),
   box(1035,1205,1080,1300),box(1000,1290,1070,1515),box(1215,1255,1272,1456)])
holes=[Polygon(i) for i in R.interiors]
rawh=[Polygon(i) for q in W.geoms for i in q.interiors]
riv=[p for p in rawh if p.area>50 and p.buffer(-7).is_empty and p.area>90 and rb.contains(p.centroid) and p.area<2000 and not (p.bounds[2]-p.bounds[0]<20 and p.bounds[3]-p.bounds[1]<20 and p.area>150)]
riv=[p for p in riv if not Point(1152,1056).within(p) and not Point(1105,1042).within(p)]
land=[p for p in holes if p.area>100 and not any(p.intersection(q).area>0.5*p.area for q in riv)]
print('rivers',[tuple(round(v) for v in p.bounds) for p in riv]);print('land',[tuple(round(v) for v in p.bounds) for p in land])
low=(h<-3)&~bad;ll,_=nd.label(low);lk=ll==ll[620-440,990-400]
lake=M.mask_polygon(lk,1.0,(400,440)).intersection(box(930,570,1150,757.5))
lake=Polygon(big(lake).exterior).buffer(-6).buffer(6)
isl=Polygon([(1044,660),(1050,657),(1062,658),(1069,661),(1071,672),(1068,684),(1056,688),(1044,685),(1040,673)])
neck=box(1062,744,1082,785).difference(R)
lake=big(unary_union([lake,big(neck)]).buffer(1).buffer(-1))
pool1=Polygon([(1035,1515),(1049,1515),(1053,1541),(1060,1543),(1055,1555),(1046,1562),(1037,1556),(1031,1543),(1036,1541)])
pool2=Polygon([(1255,1454),(1271,1454),(1271,1477),(1278,1480),(1274,1491),(1266,1497),(1258,1492),(1254,1480),(1258,1477)])
small=[p for p in riv if p.centroid.distance(Point(1184,1200))<8]
riv=[p for p in riv if p not in small]
east=[p for p in riv if p.bounds[1]>1190 and p.bounds[1]<1200 and p.bounds[0]>1185]
print('small',small and small[0].bounds,'east',[e.bounds for e in east])
i=riv.index(east[0]);riv[i]=unary_union([east[0],Polygon([(1181,1197),(1196,1198),(1196,1204),(1179,1203)])]).buffer(1).buffer(-1)
R0=R
p1=big(pool1.difference(R0));p2=big(pool2.difference(R0))
W_=[lake,p1,p2]+riv
G=4.6;out=[]
for a,p in enumerate(W_):
    for b,q in enumerate(W_):
        if a!=b and p.distance(q)<9:p=big(p.difference(q.buffer(G)))
    out.append(p)
def rnd(p,t=1.2,o=1.4):
    p=big(p.buffer(-o).buffer(o)).simplify(t)
    return p
def R1(c): return [(int(round(x)),int(round(y))) for x,y,*_ in c]
def ded(c):
    o=[]
    for q in c:
        if not o or o[-1]!=q:o.append(q)
    return o
water=[Polygon(ded(R1(rnd(p).exterior.coords))).buffer(0) for p in out]
# --- land
north=Polygon([(912,606),(926,597),(942,593),(957,594),(966,602),(984,603),(996,598),(1003,586),(1016,578),(1034,575),(1039,562),(1045,552),(1058,548),(1077,557),(1096,568),(1100,585),(1110,596),(1127,595),(1133,607),(1138,622),(1145,629),(1145,660),(1110,670),(1000,700),(940,700),(925,700),(925,640),(906,630)])
seBit=Polygon([(1483,905),(1541,843),(1546,852),(1545,866),(1540,873),(1528,877),(1520,883),(1513,892),(1511,902),(1500,909),(1487,907),(1480,898),(1500,876),(1520,858),(1535,842)]).buffer(0)
westEdge=Polygon([(671,1057),(680,1057),(684,1120),(684,1150),(676,1150),(673,1134),(676,1122),(672,1108),(675,1092),(670,1074)])
tun=[Polygon([(612,730),(634,730),(637,757),(631,763),(618,762)]),Polygon([(770,630),(792,630),(796,662),(789,668),(770,668)]),
     Polygon([(985,1538),(1009,1538),(1015,1541),(1020,1546),(1016,1562),(985,1562)]),Polygon([(1319,1002),(1323,996),(1345,1000),(1345,1035),(1320,1035)])]
mouth=[((637,757),(631,763)),((796,662),(789,668)),((1015,1541),(1020,1546)),((1319,1002),(1323,996))]
fill=unary_union([p.buffer(1) for p in holes if any(p.intersects(q) and q.area>50 for q in riv+small) and p.area<1700]+[Polygon([(917,692),(948,692),(948,716),(918,716),(916,706)])]+[Polygon(lake.exterior),pool1,pool2]+[p.buffer(3) for p in riv+small])
print([(g.is_valid) for g in (V,north,fill,seBit,westEdge)])
L=unary_union([Polygon(R.exterior,[p.exterior for p in land]).buffer(0),V,north.buffer(0),fill,seBit,westEdge.buffer(0)])
L=L.difference(box(660,1050,669.5,1150))
for t in tun:L=L.difference(t)
L=big(L.buffer(1.5).buffer(-1.5))
L=big(L.buffer(-1.5).buffer(1.5))
hs=[Polygon(i) for i in L.interiors if Polygon(i).area>100]
ext=Polygon(L.exterior)
ex=ded(R1(ext.simplify(1.6).exterior.coords))
hs=[ded(R1(p.simplify(1.6).exterior.coords)) for p in hs]
E_=Polygon(ex)
print('ext pts',len(ex),'holes',len(hs),[tuple(map(round,Polygon(q).bounds)) for q in hs])
full=E_.buffer(0)
ctx={'z2w0':(box(520,1300,576,1420),'c0'),'z2w2':(box(1530,540,1576,640),'c2'),'z2w6':(box(840,1502,890,1577),'c6')}
beyond=unary_union([box(400,1290,576,1420),box(1530,540,1700,650),box(836,1502,890,1600)])
floor=full.difference(beyond)
floor=big(floor)
wall=LineString(ex).difference(beyond.buffer(0.01))
for a,b in mouth: wall=wall.difference(LineString([a,b]).buffer(2.2))
wall=linemerge(wall) if wall.geom_type!='LineString' else wall
walls=[ded(R1(g.coords)) for g in getattr(wall,'geoms',[wall]) if g.length>8]
print('walls',[(w[0],w[-1],len(w)) for w in walls])
json.dump(dict(floor=[R1(floor.exterior.coords)]+hs,walls=walls,holes=hs,water=[R1(p.exterior.coords) for p in water],isl=R1(isl.exterior.coords),
  ctx={k:R1(big(full.intersection(b[0])).exterior.coords) for k,b in ctx.items()}),open('scratch/geo.json','w'))
