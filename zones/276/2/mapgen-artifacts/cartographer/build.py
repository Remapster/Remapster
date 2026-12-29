import json
from shapely.geometry import shape, box, Polygon, LineString, Point
from shapely.ops import unary_union
def D(x,y,r): return Polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)])
P=[]
halls=[(732,520),(1308,584),(668,904),(668,1096),(604,1224),(1628,904),(1052,1608),(1180,1544)]
for x,y in halls:
    P.append(box(x-39,y-39,x+39,y+39))
    P+= [D(x+a,y+b,22) for a in(-32,32) for b in(-32,32)]
ch={(604,712):'NW NE',(796,712):'NW',(796,776):'SW SE',(924,584):'NW NE SE',(1052,712):'NW NE',(1372,776):'NW SW',(1436,776):'SE',
(1628,584):'SW SE',(476,1032):'SE',(732,1352):'SW',(796,1352):'NE SE',(988,1416):'SW',(1180,1352):'SE',(1372,1352):'NW NE',(1372,1416):'SE',(1436,1608):'NW SW SE'}
o={'N':-32,'S':32,'W':-32,'E':32}
for (x,y),c in ch.items():
    P.append(D(x,y,42))
    P+=[D(x+a,y+b,14) for a,b in((36,0),(-36,0),(0,36),(0,-36)) if (x+a*32/36,y+b*32/36) not in [(796,744),(1404,776),(764,1352),(1372,1384)]]
    P+=[D(x+o[k[1]],y+o[k[0]],22) for k in c.split()]
sq=[(1148,488),(1020,872),(1276,872),(1532,744),(828,1064),(1276,1000),(508,1256),(892,1256),(1276,1256),(636,1448),(892,1576),(1660,1576),(1276,1640)]
for x,y in sq:
    P.append(box(x-23,y-23,x+23,y+23))
    P+=[Polygon([(x-27,y),(x-22,y-5),(x-22,y+5)]),Polygon([(x+27,y),(x+22,y-5),(x+22,y+5)]),Polygon([(x,y-27),(x-5,y-22),(x+5,y-22)]),Polygon([(x,y+27),(x-5,y+22),(x+5,y+22)])]
P+=[D(x,y,24) for x,y in[(508,616),(1404,616),(1660,680),(1468,1192),(764,1512),(1596,1512)]]
P+=[D(x,y,22) for x,y in[(1148,552),(1532,808),(1404,1064),(828,1512),(1532,1576)]]
cor='''508,616 508,680 572,680|636,680 636,552 700,552|764,488 892,488 892,552|764,552 764,680|956,552 1276,552|1148,488 1148,616 1084,616 1084,680
956,616 956,680 1020,680|1340,616 1404,616|1276,616 1276,744 1340,744|1340,808 1276,808 1276,872 892,872 892,808 828,808|764,808 764,872 700,872
636,872 572,872 572,936 536,936|636,936 636,1064|700,1064 828,1064|508,1064 508,1320 636,1320 636,1256|508,1256 444,1256 444,1292
1468,808 1468,872 1532,872 1532,680 1596,680 1596,616|1660,616 1660,680|1532,808 1660,808 1660,872|1276,1000 1404,1000 1404,1192 1468,1192|1156,1064 1404,1064
828,1320 892,1320 892,1256|700,1384 636,1384 636,1484|828,1384 828,1576 1020,1576|764,1512 828,1512|892,1576 892,1448 956,1448|1212,1384 1212,1512
1276,1256 1276,1320 1340,1320|1404,1320 1440,1320|1404,1448 1404,1576|1276,1640 1404,1640|1468,1640 1532,1640 1532,1512 1596,1512|1532,1576 1660,1576'''
for l in cor.replace('\n','|').split('|'):
    P.append(LineString([tuple(map(int,p.split(','))) for p in l.split()]).buffer(6,cap_style=2,join_style=2))
# dead ends: the stone gate frame, wider than the corridor (u along the way, v across), as the game map draws them
F=[(36,-6),(43,-13),(48,-8),(48,8),(43,13),(36,6)]
for x,y,ux,uy in[(572,936,-1,0),(444,1256,0,1),(636,1448,0,1),(1404,1320,1,0)]:
    P.append(Polygon([(x+u*ux-v*uy,y+u*uy+v*ux) for u,v in [(30,-6)]+F+[(30,6)]]))
P.append(Polygon([(1014,890),(1014,903),(1020,908),(1026,903),(1026,890)]))
U=unary_union(P)
def clean(r):
    p=[(round(a),round(b)) for a,b in r.coords[:-1]]
    q=[a for i,a in enumerate(p) if a!=p[i-1]]
    ch=True
    while ch:
        ch=False
        for i in range(len(q)):
            a,b,c=q[i-1],q[i],q[(i+1)%len(q)]
            if (b[0]-a[0])*(c[1]-b[1])==(b[1]-a[1])*(c[0]-b[0]): q.pop(i);ch=True;break
    return q
names=[('court-north','North halls',(732,520)),('court-west','West halls',(604,1224)),('court-centre','Centre corridors',(1276,1000)),('court-southwest','Southwest halls',(1052,1608)),('court-south','South halls',(1180,1544)),('court-southeast','Southeast halls',(1436,1608))]
src=open('drawing.svg').read(); out='';n=w=0
def d(q,close=True): return 'M'+' L'.join(f'{a} {b}' for a,b in q)+(' Z' if close else '')
U=unary_union(P).buffer(.6,join_style=2).buffer(-.6,join_style=2)
geoms=list(U.geoms); print('pieces',len(geoms))
W=[]
for id,nm,pt in names:
    g=[g for g in geoms if g.contains(Point(pt))][0]
    rings=[clean(g.exterior)]+[clean(r) for r in g.interiors if Polygon(r).area>60]
    n+=1;out+=f'<g id="{id}" data-name="{nm}">\n<path id="floor-{n}" data-layer="floor-L0" class="rm-f-floor_built" fill-rule="evenodd" d="{" ".join(d(q) for q in rings)}"/>\n'
    if id=='court-centre':
        out+='<path id="floor-7" data-layer="context" class="rm-f-floor_built" d="M1156 1058 L1124 1058 L1124 1070 L1156 1070 Z"/>\n'
    for q in rings:
        w+=1; cl=True
        if (1156,1058) in q:
            i=q.index((1156,1058)); r=q[i:]+q[:i]
            if r[1]==(1156,1070): r=r[1:]+r[:1]
            assert {r[0],r[-1]}=={(1156,1058),(1156,1070)}; q=r;cl=False
        print(id,len(q)); W.append(q)
        out+=f'<path id="wall-{w}" data-layer="walls" class="rm-s-wall_built" d="{d(q,cl)}"/>\n'
    out+='</g>\n'
open('out/drawing.svg','w').write(src.replace('</svg>',out+'</svg>'))
data=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['level']==0])
for nm,g in(('drawn, no data',U.difference(data)),('data, not drawn',data.difference(U))):
    for p in sorted(g.buffer(-1.1).buffer(1.1).geoms,key=lambda p:-p.area)[:25]: print(nm,round(p.area),[round(v) for v in p.bounds])
