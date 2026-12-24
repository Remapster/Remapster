import sys; sys.path.insert(0,'scratch')
from base import *
import glob
from PIL import Image
from scipy import ndimage as nd
from shapely.ops import substring
W=[] # (area, xml)
def pts(c,close=False): return 'M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in c)+(' Z' if close else '')
def add(area,layer,cls,d,**kw):
    ex=''.join(f' {k.replace("_","-")}="{v}"' for k,v in kw.items())
    W.append((area,f'<path data-layer="{layer}" class="{cls}" d="{d}"{ex}/>' if 'id' in kw else f'<path id="auto" data-layer="{layer}" class="{cls}" d="{d}"{ex}/>'))
def pold(p): return ' '.join(pts(list(r.coords)[:-1],True) for r in [p.exterior,*p.interiors])
def rnd(p): 
    q=Polygon([(round(x),round(y)) for x,y in p.exterior.coords],[[(round(x),round(y)) for x,y in i.coords] for i in p.interiors])
    return q
# water mask
f=glob.glob('views/texture.field-560-360-1480-1700-x1.png')[0]
im=np.asarray(Image.open(f).convert('L')).astype(float); m=nd.median_filter(im,5)<58
m=nd.binary_opening(m,iterations=2); m[1075:1100,330:380]=False # (tunnel is dark too)
lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>100])
dist=nd.distance_transform_edt(~m)
def wd(x,y): 
    i,j=int(round(y))-360,int(round(x))-560
    return dist[i,j] if 0<=i<dist.shape[0] and 0<=j<dist.shape[1] else 99
# floor
allw=unary_union([shape(f['geometry']) for f in d['features'] if f['properties']['level']==0]+[shape(f['geometry']) for f in d['features'] if f['properties']['level']==1])
allw=unary_union([allw]+[Polygon(i) for q in getattr(allw,'geoms',[allw]) for i in q.interiors if Polygon(i).area<2900])
BR=[(838,613,858,620,'h'),(994,1062,1015,1070,'h'),(1192,1093,1199,1119,'v')]
cut=allw
for a in BR: cut=cut.difference(box(*a[:4]) if a[4]=='h' and a[0]<900 else box(*a[:4]))
cut=cut.difference(unary_union([box(880,1430,929,1455),box(970,395,982,407.5),box(1352.5,936,1370,952),box(1226,1445,1238,1470)]))
s=cut.buffer(3.5).buffer(-5).buffer(1.5)
s=MultiPolygon([Polygon(q.exterior,[i for i in q.interiors if Polygon(i).area>1500]).simplify(1.3) for q in getattr(s,'geoms',[s]) if q.area>200])
print('pieces',[ (round(q.area),[round(b) for b in q.bounds]) for q in s.geoms])
ctx={'exit-west-north':box(652,480,684,570),'exit-west-south':box(667,860,749,975),'exit-north':box(1255,465,1302,492)}
beyond=[box(500,480,684,570),box(500,860,749,975),box(1240,300,1400,492)]
floor=s.difference(unary_union([b if i<2 else b.difference(box(1240,493,1262,520)) for i,b in enumerate(beyond)]))
floors=[rnd(q) for q in getattr(floor,'geoms',[floor]) if q.area>200]
for k,b in ctx.items():
    q=s.intersection(b); q=max(getattr(q,'geoms',[q]),key=lambda z:z.area)
    add(k,'context','rm-f-floor_field',pold(rnd(q)))
[add('field','floor-L0','rm-f-floor_field',pold(q)) for q in floors]
def gate(a,b):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    if a[0]==b[0]==684 and 520<my<565: return True
    if a[0]==b[0]==749 and 925<my<970: return True
    if a[1]==b[1]==492 and 1258<mx<1280: return True
    if abs(mx-929)<2 and 1432<my<1448: return True
    return False
tun=(1437,1443)
runs=[]
for ring in [r for q in floors for r in [q.exterior,*q.interiors]]:
    c=list(ring.coords); E=[]
    for a,b in zip(c,c[1:]):
        L=max(1,int(np.hypot(b[0]-a[0],b[1]-a[1])/3)); ds=[wd(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,L+1)]
        E.append('gate' if gate(a,b) else 'shore' if np.median(ds)<4.5 else 'wall')
    # short flips
    n=len(E)
    for i in range(n):
        if E[i]!='gate' and E[i-1]==E[(i+1)%n]!=E[i] and E[i-1]!='gate' and np.hypot(c[i+1][0]-c[i][0],c[i+1][1]-c[i][1])<9: E[i]=E[i-1]
    k=next((i for i in range(n) if E[i]!=E[i-1]),0)
    cur=[c[k]];kind=E[k]
    for j in range(n):
        i=(k+j)%n
        if E[i]!=kind: runs.append((kind,cur)); cur=[c[i]];kind=E[i]
        cur.append(c[i+1])
    runs.append((kind,cur))
bank=[]
for kind,c in runs:
    if kind=='gate': continue
    if kind=='shore': bank.append(c)
    else: add('field','walls','rm-s-wall',pts(c[:-1],True) if c[0]==c[-1] else pts(c))
# bridges
def emit(lines):
    for l in lines: add('field' if l.length<0 else 'rivers','walls','rm-s-water_edge',pts(l.coords) if l.coords[0]!=l.coords[-1] else pts(list(l.coords)[:-1],True))
B=[LineString(c) for c in bank]
rects=[(838,613,858,620),(994,1062,1015,1070),(1192,1093,1199,1119)]
names=['bridge-north','bridge-middle','bridge-south']
for r,nm in zip(rects,names):
    bx=box(*r); v=r[3]-r[1]>r[2]-r[0]; inter=[]
    for l in B:
        for q in ([r[0],r[2]] if v else [r[1],r[3]]):
            sec=LineString([(q,r[1]-6),(q,r[3]+6)] if v else [(r[0]-6,q),(r[2]+6,q)])
            x=l.intersection(sec)
            for p in getattr(x,'geoms',[x]):
                if not p.is_empty: inter.append((q,p.x if not v else p.y))
    print(nm,inter)
    side={}
    for q,o in inter: side.setdefault(q,[]).append(round(o))
    ks=sorted(side); (a0,a1),(b0,b1)=[(min(side[k]),max(side[k])) for k in ks]
    P=[(a0,ks[0]),(a1,ks[0]),(b1,ks[1]),(b0,ks[1])]
    if v: P=[(y,x) for x,y in P]
    P=[(int(x),int(y)) for x,y in P]
    e=3
    F=[(P[0][0],P[0][1]-e),(P[1][0],P[1][1]+e),(P[2][0],P[2][1]+e),(P[3][0],P[3][1]-e)] if v else [(P[0][0]-e,P[0][1]),(P[1][0]+e,P[1][1]),(P[2][0]+e,P[2][1]),(P[3][0]-e,P[3][1])]
    add(nm,'floor-L0','rm-f-floor_built',pts(F,True))
    add(nm,'walls','rm-s-wall_built',pts(P[:2])); add(nm,'walls','rm-s-wall_built',pts(P[2:][::-1]))
    n=[]
    big=bx.union(Polygon(P)).buffer(.01) 
    for l in B:
        dd=l.difference(big)
        for g_ in getattr(dd,'geoms',[dd]):
            if g_.is_empty or g_.length<2: continue
            co=[(min(P,key=lambda p:np.hypot(p[0]-x,p[1]-y)) if min(np.hypot(p[0]-x,p[1]-y) for p in P)<2.5 and i in (0,len(g_.coords)-1) else (x,y)) for i,(x,y) in enumerate(g_.coords)]
            n.append(LineString(co))
    B=n
emit(B)
# lake island
hole=nd.binary_fill_holes(m)&~m; lb,nn=nd.label(hole[730:800,180:270])
# rocks
holes=[Polygon(i) for i in g.interiors]
tr=[(p.get('id'),l) for p,c,l in traced()]; used=set()
def rock(q,area='rocks'):
    q=q.buffer(2).buffer(-2).simplify(1.1); q=rnd(Polygon(q.exterior))
    cand=[(l.distance(q.exterior.centroid),i,l) for i,l in tr if i not in used and l.length>18 and q.buffer(2).contains(l)]
    kw={}
    if cand: 
        i=min(cand,key=lambda t:-t[2].length)[1]; used.add(i); kw['id']=i.replace('wall-','ledge-')
    add(area,'walls','rm-s-wall',pts(list(q.exterior.coords)[:-1],True),**kw)
k=0
for h in holes:
    a=h.area/.64; x,y=h.centroid.coords[0]
    if 200<a<400: rock(h); k+=1
print('rocks',k)
for R in ["1041,1131 1048,1130 1056,1133 1068,1130 1076,1127 1084,1131 1096,1133 1103,1137 1104,1142 1096,1143 1076,1145 1064,1141 1050,1140 1042,1136",
 "1203,1296 1206,1302 1206,1312 1207,1322 1205,1334 1207,1346 1204,1354 1199,1356 1193,1350 1194,1338 1193,1328 1194,1312 1197,1302",
 "1260,1360 1266,1364 1269,1374 1269,1386 1265,1390 1258,1388 1257,1376 1258,1366"]:
    add('rocks','walls','rm-s-wall','M'+' L'.join(R.split())+' Z')
# terraces
wl=unary_union([LineString(c) for kk,c in runs if kk=='wall'])
def end(c,at):
    p=Point(c[at]); q=wl.interpolate(wl.project(p)); 
    vs=[v for kk,r in runs if kk=='wall' for v in r]; v=min(vs,key=lambda v:p.distance(Point(v)))
    c[at if at==0 else len(c)-1]=v; print('join',p.distance(Point(v)))
def terr(s,id=None,join=()):
    c=[tuple(map(int,q.split(','))) for q in s.split()]
    for a in join: end(c,a)
    add('terraces','walls','rm-s-wall',pts(c),**({'id':id} if id else {}))
terr("884,651 880,660 879,670 884,687 878,700 876,718 881,728 881,742 881,754 895,754 906,756 917,751 930,753 946,749 946,734 950,722 966,721",'ledge-t237e0',(-1,))
terr("1112,785 1122,784 1133,780 1144,783 1152,786 1168,788 1176,783 1190,785 1202,783 1203,768 1206,755 1222,752",'ledge-t5516a-b' if 0 else None,(0,-1))
terr("1049,592 1056,593 1069,595 1072,585 1074,570 1072,560 1067,556",'ledge-t4532d',(0,))
terr("1229,1068 1235,1072 1248,1074 1256,1070 1262,1076 1275,1075 1287,1077 1294,1068 1304,1069 1314,1073 1319,1073",'ledge-t8d8b7',(-1,))
terr("1236,1270 1232,1264 1218,1263 1206,1260 1197,1261 1191,1266 1180,1262 1170,1261 1168,1272 1166,1289 1154,1294 1138,1293 1136,1308 1137,1320 1131,1326 1133,1338 1135,1350",'ledge-t52b68',(-1,))
terr("1292,1271 1296,1266 1312,1263 1320,1266 1328,1259 1338,1261 1350,1263",'ledge-ted758',(-1,))
# windurst gate
add('exit-windurst','floor-L0','rm-f-floor_built','M922,1437 L929,1437 L929,1443 L922,1443 Z')
add('exit-windurst','context','rm-f-floor_built','M922,1437 L922,1443 L902,1443 L896,1451 L890,1451 L890,1445 L894,1445 L904,1437 Z')
add('exit-windurst','walls','rm-s-wall_built','M929,1437 L922,1437'); add('exit-windurst','walls','rm-s-wall_built','M929,1443 L922,1443')
# towers: room r 9, door width 3, stairs opposite
def tower(nm,cx,cy,dx,dy,far):
    # dx,dy: direction to the door; far = stairs' end distance
    r=9; h=2; k=np.sqrt(r*r-h*h)
    ox,oy=-dy,dx
    P=lambda a,b:(int(round(cx+dx*a+ox*b)),int(round(cy+dy*a+oy*b)))
    f=lambda p:f'{p[0]},{p[1]}'
    door=(P(9,-h),P(9,h)); st=(P(-9,-h),P(-9,h))
    add(nm,'floor-L0','rm-f-floor_built',f'M{cx-r},{cy} A{r},{r} 0 1 1 {cx+r},{cy} A{r},{r} 0 1 1 {cx-r},{cy} Z')
    add(nm,'interiors','rm-s-detail',f'M{f(door[1])} A{r},{r} 0 0 1 {f(st[1])} M{f(st[0])} A{r},{r} 0 0 1 {f(door[0])}')
    zl=15 if nm!='x' else 0
    add(nm,'floor-L0','rm-f-floor_built',f'M{f(st[0])} L{f(P(-zl,-h))} L{f(P(-zl,h))} L{f(st[1])} Z')
    add(nm,'interiors','rm-s-detail',f'M{f(st[0])} L{f(P(-zl,-h))} M{f(st[1])} L{f(P(-zl,h))}')
    add(nm,'context','rm-f-floor_built',f'M{f(P(-zl,-3))} L{f(P(-far,-3))} L{f(P(-far,3))} L{f(P(-zl,3))} Z')
tower('tower-north',976,432,0,1,31); tower('tower-east',1328,944,-1,0,32); tower('tower-south',1232,1392,0,-1,31)
ev=[tuple(map(round,c[i])) for c in bank for i in (0,-1)]+[tuple(map(round,l.coords[i])) for l in B for i in (0,-1)]
near=lambda x,y,vs: min(vs,key=lambda v:np.hypot(v[0]-x,v[1]-y))
for a,b,md in [((794,486),(788,507),(-3,0)),((1382,778),(1384,791),(3,0)),((1414,1130),(1414,1141),(2,0))]:
    p,q=near(*a,ev),near(*b,ev); print('source',p,q)
    add('rivers','walls','rm-s-wall',pts([p,((p[0]+q[0])/2+md[0],(p[1]+q[1])/2),q]))
fv=[v for q in floors for v in q.exterior.coords]
def J(x,y): v=near(x,y,fv); print('shore join',v); return f'{int(v[0])},{int(v[1])} '
# land behind the ponds and headlands
U={'data_unreached':'1'}
add('land-behind-ponds','context','rm-f-floor_field','M800,1242 L811,1243 L817,1235 L818,1227 L832,1229 L846,1227 L849,1235 L853,1243 L864,1242 L864,1280 L869,1282 L870,1290 L880,1295 L884,1299 L885,1312 L884,1325 L879,1328 L870,1335 L868,1344 L832,1344 L832,1280 L800,1280 Z')
for s_,cl in [("800,1242 811,1243 817,1235 818,1227 825,1220 825,1213 818,1206",0),("864,1242 853,1243 849,1235 846,1227 840,1220 840,1213 846,1206",0),("869,1282 870,1290 880,1295 884,1299 892,1304 900,1304 907,1298",0),("868,1344 870,1335 879,1328 884,1325 892,1320 900,1320 907,1326",0),("818,1227 832,1229 846,1227",1),("884,1299 885,1312 884,1325",1)]:
    add('land-behind-ponds','walls','rm-s-water_edge' if cl else 'rm-s-wall','M'+' L'.join(s_.split()),**U)
SW=J(922,1554)+"911,1551 908,1560 911,1570 909,1580 913,1590 912,1601 908,1611 898,1615 890,1618 878,1621 860,1619 848,1621 838,1616 826,1611 815,1616"
CW="815,1616 820,1606 828,1597 838,1592 850,1596 862,1592 876,1588 885,1580 888,1570 895,1561 911,1551"
SE=J(1003,1579)+"1010,1585 1010,1594 1004,1600 1008,1612 1020,1616 1032,1615 1037,1624 1036,1636 1046,1647 1058,1648 1074,1653 1086,1651 1096,1646 1105,1653"
CE="1105,1653 1098,1640 1094,1628 1082,1618 1072,1610 1066,1598 1055,1590 1040,1595 1024,1593 1010,1585"
add('headlands','floor-L0','rm-f-floor_field','M'+' L'.join(SW.split()[1:]+CW.split()[1:-1])+' Z')
add('headlands','floor-L0','rm-f-floor_field','M'+' L'.join(SE.split()[1:]+CE.split()[1:-1])+' Z')
for s_,c_ in [(SW,'rm-s-water_edge'),(CW,'rm-s-wall'),(SE,'rm-s-water_edge'),(CE,'rm-s-wall')]: add('headlands','walls',c_,'M'+' L'.join(s_.split()),**U)
I='M776,1129 L781,1128 L786,1131 L791,1132 L792,1137 L786,1138 L782,1142 L777,1141 L775,1134 Z'
add('lake-island','floor-L0','rm-f-floor_field',I); add('lake-island','walls','rm-s-water_edge',I,**U)
# coast of the game map: hand-traced, moved onto the data
exec(open('scratch/coast.py').read()) if glob.glob('scratch/coast.py') else None
# write
import subprocess,re as _re
src=open('drawing.svg').read()
order=[]; 
for a,_ in W: 
    if a not in order: order.append(a)
cnt={'floor':0,'wall':0,'ledge':0}
out=[]
for a in order:
    out.append(f'<g id="{a}" data-name="{a.replace("-"," ").title()}">')
    for b,x in W:
        if b!=a: continue
        if 'id="auto"' in x:
            k='floor' if 'data-layer="floor' in x or 'context' in x or 'interiors' in x else 'ledge' if a in('terraces','rocks') else 'wall'
            cnt[k]+=1; x=x.replace('id="auto"',f'id="{k}-{cnt[k]}"')
        x=_re.sub(r'<path (.*?) (id="[^"]*")/>',r'<path \2 \1/>',x) if not x.startswith('<path id') else x
        out.append(x)
    out.append('</g>')
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(len(W),cnt)
