import re,math
sq=lambda s:' '.join(f'{x:g},{y:g}' for x,y in s)
out={}
def add(a,s): out.setdefault(a,[]).append(s)
def poly(a,i,pts,cls):
    from shapely.geometry import Polygon
    if cls==G:
        q=Polygon(pts).buffer(-1.5,join_style='mitre'); pts=[(round(x,1),round(y,1)) for x,y in list(q.exterior.coords)[:-1]]
    add(a,f'<polygon id="{i}" data-layer="landmarks" class="{cls}" points="{sq(pts)}"/>')
def line(a,i,p,q,cls='rm-s-detail'): add(a,f'<path id="{i}" data-layer="landmarks" class="{cls}" d="M{p[0]:g},{p[1]:g} L{q[0]:g},{q[1]:g}"/>')
G='rm-f-building'
for a,n,c in(('batallia-gate','tower.north',[(835,692),(878,667),(903,710),(859,735)]),('artisan-bridge','tower.east',[(987,862),(1030,837),(1055,880),(1012,905)])):
    poly(a,n,c,G); line(a,n+'.x1',c[0],c[2]); line(a,n+'.x2',c[1],c[3])
poly('east-court','block.viette-east',[(984,946),(1024,923),(1060,986),(1020,1009)],G)
poly('east-court','block.north-warehouse',[(1043,927),(1131,876),(1160,925),(1072,976)],G)
poly('east-court','block.south-warehouse',[(1093,1038),(1179,988),(1207,1037),(1121,1087)],G)
poly('west-court','block.west-warehouse',[(779,1121),(895,1054),(921,1099),(805,1166)],G)
poly('west-court','block.infirmary-west',[(850,1229),(871,1217),(901,1269),(881,1281)],G)
poly('artisan-bridge','block.eatery-annex',[(748,978),(781,959),(794,981),(762,1001)],G)
add('artisan-bridge','<path id="block.eatery-annex.line" data-layer="landmarks" class="rm-s-building" d="M748,978 L762,1001 L794,981"/>')
rooms={444:[(1077,1048),(1110,1105),(1076,1125),(1043,1068)],445:[(977,1031),(944,974),(978,954),(1011,1011)],446:[(936,1180),(961,1223),(900,1259),(875,1215)],447:[(929,777),(964,756),(984,791),(949,811)],448:[(763,905),(728,925),(745,955),(762,962),(777,953),(782,939)],449:[(1003,1130),(1049,1209),(997,1239),(951,1160)],450:[(861,999),(826,1018),(855,1068),(889,1048)],451:[(827,940),(792,959),(821,1009),(855,989)],452:[(802,885),(782,851),(832,822),(852,856)]}
for k,v in rooms.items(): poly(f'room-{k}',f'gold.{k}',v,G)
line('room-449','temple.ridge',(977.5,1144.5),(1023.5,1223.5))
# hall square
r=9;c,s=math.cos(math.radians(-30)),math.sin(math.radians(-30))
poly('great-tower','tower.hall-square',[(round(1168+x*c-y*s,1),round(1349+x*s+y*c,1)) for x,y in((-r,-r),(r,-r),(r,r),(-r,r))],'rm-s-building')
# rings, cut at drawn floors
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
d=open('drawing.svg').read()
fl=[Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m)]).buffer(0) for m in re.findall(r'<path id="floor-[1-7]"[^>]* d="([^"]+)"',d)]
F=unary_union(fl)
def ring(n,cx,cy,r,a0,a1):
    N=int((a1-a0)*4); L=LineString([(cx+r*math.cos(math.radians(a0+(a1-a0)*i/N)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/N))) for i in range(N+1)])
    g=L.difference(F); gs=sorted(getattr(g,'geoms',[g]),key=lambda q:-q.length)
    k=0
    for q in gs:
        if q.length<12: continue
        k+=1;p,e=q.coords[0],q.coords[-1]; big=1 if q.length/r>math.pi else 0
        print(n,k,p,e,round(q.length))
        add('great-tower',f'<path id="{n}.{k}" data-layer="landmarks" class="rm-s-building" d="M{p[0]:.1f},{p[1]:.1f} A{r},{r} 0 {big} 1 {e[0]:.1f},{e[1]:.1f}"/>')
A=lambda cx,cy,x,y:math.degrees(math.atan2(y-cy,x-cx))%360
ring('ring.outer',1206,1413,212,A(1206,1413,1042,1548),A(1206,1413,1407,1346))
ring('ring.inner',1206,1413,172,A(1206,1413,1064,1511),A(1206,1413,1361,1342))
ring('ring.south',1370,1700,358,A(1370,1700,1048,1857),A(1370,1700,1650,1477))
ring('ring.core',1380,1706,208,A(1380,1706,1197,1806),A(1380,1706,1545,1580))
ring('ring.east',1427,1606,384,A(1427,1606,1320,1237),A(1427,1606,1712,1348))
line('great-tower','ring.wall-west',(1073,1253),(1089,1287),'rm-s-building')
line('great-tower','ring.wall-east',(1139,1212),(1157,1248),'rm-s-building')
t=open('decor.svg').read()
for a,s in out.items():
    t=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(s)+'\n',t)
open('out/decor.svg','w').write(t)
