import json,re
from shapely.geometry import *
from shapely.ops import unary_union as U
from shapely import set_precision
def dia(x,y,r=22): return Polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)])
def room(x,y): return box(x-23,y-23,x+23,y+23).union(dia(x,y,28))
def cor(*p): return LineString(p).buffer(6,cap_style=3 if 0 else 2,join_style=2)
def hall(xs,ys,skip=()):
    g=[box(xs[0]-7,ys[0]-7,xs[-1]+7,ys[-1]+7)]
    g+=[dia(x,y) for x in xs for y in ys if x in(xs[0],xs[-1]) or y in(ys[0],ys[-1])]
    return U(g)
def diag(x,y,*att):
    g=[dia(x,y,41)]
    for dx,dy in((0,-1),(1,0),(0,1),(-1,0)):
        px,py=-dy,dx
        g.append(Polygon([(x+a*dx+b*px,y+a*dy+b*py) for a,b in((50,0),(41,9),(20,9),(20,-9),(41,-9))]))
    for sx,sy in att: g+=[dia(x+32*sx,y+32*sy),Polygon([(x+sx*a,y+sy*b) for a,b in((9,32),(10,32),(32,10),(32,9),(20,9),(9,20))])]
    return U(g)
def cap(x,y,dx,dy):
    px,py=-dy,dx
    return Polygon([(x+a*dx+b*px,y+a*dy+b*py) for a,b in((-10,-6),(-7,-6),(-1,-12),(2,-9),(2,9),(-1,12),(-7,6),(-10,6))])
D,R=dia,room
areas={
'north-west':('North-west halls',[R(404,248),R(916,248),R(1044,632),R(1236,312),cor((404,248),(532,248),(532,312)),hall((468,532),(312,376)),
 cor((468,376),(468,440)),D(468,440),cor((532,376),(660,376)),hall((660,724,788),(312,376)),cor((724,312),(724,248),(916,248)),
 cor((788,376),(916,376)),D(916,376),cor((788,376),(916,376),(916,440),(980,440)),hall((980,1044),(440,504)),cor((1044,504),(1044,632)),
 cor((1044,440),(1172,440)),diag(1204,472,(-1,-1),(1,-1)),cor((1236,440),(1236,312),(1428,312)),hall((1428,1492),(248,312,376)),
 cor((1428,376),(1428,440),(1364,440)),D(1364,440)]),
'north-east':('North-east halls',[R(1684,248),cor((1684,248),(1684,376),(1620,376)),hall((1556,1620),(376,440)),cor((1556,440),(1556,632)),D(1556,568),D(1556,632),
 cor((1556,568),(1620,568),(1620,504)),D(1620,504),cor((1492,632),(1684,632),(1684,760)),R(1684,760),diag(1460,664,(1,-1),(-1,1)),
 cor((1428,696),(1364,696),(1364,760)),R(1364,760),cor((1364,760),(1236,760),(1236,888),(1140,888)),D(1236,888)]),
'east':('East halls',[D(1428,1016),cor((1428,1016),(1492,1016),(1492,1080),(1620,1080),(1620,1144)),D(1620,1144),D(1556,1080),D(1556,1144),
 cor((1556,1080),(1556,1208)),cor((1556,1144),(1457,1144)),cap(1449,1144,-1,0),diag(1588,1240,(-1,-1))]),
'west-and-south':('West and south halls',[hall((468,532),(632,696)),cor((468,696),(404,696),(404,760),(441,760)),cap(448,760,1,0),cor((532,696),(660,696),(660,760)),
 diag(628,792,(1,-1),(-1,1)),cor((596,824),(596,952),(660,952),(660,1080)),D(596,888),cor((596,888),(724,888)),R(724,888),D(660,952),D(660,1080),
 R(468,952),cor((468,952),(468,1016),(532,1016),(532,1144)),D(532,1016),D(532,1080),cor((532,1080),(788,1080),(788,1144),(852,1144),(852,1080),(1013,1080)),
 R(788,1144),R(980,1080),hall((532,596),(1144,1208)),cor((532,1208),(404,1208),(404,1172)),cap(404,1164,0,-1),D(468,1208),cor((468,1208),(468,1336)),
 hall((468,532),(1336,1400,1464)),cor((468,1400),(404,1400),(404,1528)),R(404,1528),cor((532,1400),(596,1400),(596,1364)),cap(596,1356,0,-1),
 cor((980,1080),(980,1336)),D(980,1208),hall((980,1044),(1336,1400)),cor((980,1336),(852,1336),(852,1400)),hall((852,916),(1400,1464)),
 cor((852,1464),(724,1464)),diag(692,1432,(-1,-1),(1,1)),cor((660,1400),(660,1336),(724,1336)),D(724,1336),cor((1044,1336),(1300,1336)),D(1172,1336),
 cor((1172,1336),(1172,1370)),diag(1332,1368,(-1,-1),(1,1),(-1,1)),cor((1364,1400),(1492,1400)),hall((1492,1556,1620),(1400,1464)),
 cor((1620,1400),(1620,1336),(1556,1336)),D(1556,1336),cor((1556,1464),(1556,1528),(1684,1528)),R(1684,1528),cor((1300,1400),(1300,1528),(1108,1528)),R(1108,1528)])}
br=[('north-east',[(1226,921),(1236,918),(1239,944),(1230,947)]),
 ('west-and-south',[(1021,1078),(1044,1076),(1045,1084),(1042,1088),(1021,1090)]),
 ('west-and-south',[(1171,1371),(1181,1376),(1170,1394),(1163,1390),(1162,1385)])]
out=[];tot=[]
def f(c): return ' '.join(f'{round(x)} {round(y)}' for x,y in c)
n=0;fl=0
for k,(name,g) in areas.items():
    u=set_precision(U(g),1).buffer(0).simplify(0.6)
    # small holes / slits under the 9 yalm2 rule
    if u.geom_type!='Polygon': print(k,[(p.area,p.bounds) for p in u.geoms]); u=max(u.geoms,key=lambda p:p.area)
    assert u.geom_type=='Polygon',(k,u.geom_type)
    print(k,'interiors',[ (round(Polygon(i).area),[round(v) for v in Polygon(i).bounds]) for i in u.interiors],len(u.exterior.coords))
    tot.append(u)
    out.append(f'<g id="{k}" data-name="{name}">')
    fl+=1
    out.append(f'<path id="floor-{fl}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="'+' '.join('M '+f(r.coords[:-1])+' Z' for r in [u.exterior,*u.interiors])+'"/>')
    if k=='north-east':
        out.append('<path id="floor-90" class="rm-f-floor_built" data-layer="context" d="M 1106 882 1140 882 1140 894 1106 894 Z"/>')
    B=[p for a,p in br if a==k]
    for p in B:
        fl+=1; out.append(f'<path id="floor-{fl}" class="rm-f-floor_built" data-layer="floor-L0" d="M {f(p)} Z"/>')
    for r in [u.exterior,*u.interiors]:
        c=[(round(x),round(y)) for x,y in r.coords[:-1]]
        if k=='north-east' and r is not None and (1140,882) in c:
            i=c.index((1140,882)); c=c[i:]+c[:i]
            if c[1]==(1140,894): c=c[1:]+c[:1]
        else: c.append(c[0])
        # pieces of about 14 points, cut at a corner
        i=0
        while i<len(c)-1:
            j=min(i+14,len(c)-1)
            if len(c)-1-j<4: j=len(c)-1
            n+=1; out.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M {f(c[i:j+1])}"/>'); i=j
    for p in B:
        n+=1; out.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="M {f(p)} Z"/>')
    out.append('</g>')
s=open('drawing.svg').read().replace('</svg>','\n'.join(out)+'\n</svg>')
open('out/drawing.svg','w').write(s)
w=U([shape(x['geometry']).buffer(0) for x in json.load(open('walkable.geojson'))['features']])
t=U(tot)
for lab,d in(('data not drawn',w.difference(t)),('drawn not data',t.difference(w))):
    d=d.buffer(-1.5).buffer(1.5)
    print(lab,[(round(p.area),[round(v) for v in p.bounds]) for p in getattr(d,'geoms',[d]) if p.area>12])
