import re,math,json
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
D=open('drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',D).group(1)
if re.search('[CcQq]',d): print('curves')
rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M') if s.strip()]
P=[Polygon(r).buffer(0) for r in rings]
for i,p in enumerate(P): print(i,round(p.area),[round(v) for v in p.bounds])
big=max(P,key=lambda p:p.area)
holes=[p for p in P if p is not big and p.within(big.buffer(3))]
out={}
def add(area,s): out.setdefault(area,[]).append(s)
sea=("M609,1356 L640,1345 L645,1290 L651,1265 L657,1258 L690,1255 L712,1240 L719,1230 L740,1222 L753,1230 L765,1242 L779,1240 L783,1231 "
"L800,1215 L1030,1215 L1041,1232 L1055,1270 L1070,1285 L1102,1289 L1104,1297 L1106,1299 L1106,1304 L1100,1308 L1099,1314 L1102,1318 L1106,1320 L1106,1326 L1102,1332 "
"L1085,1350 L1088,1380 L1103,1389 L1107,1394 L1110,1398 L1110,1402 L1107,1404 L1108,1416 L1110,1418 L1110,1423 L1116,1428 L1120,1429 "
"L1136,1437 L1147,1449 L1152,1465 L1160,1482 L1174,1487 L1196,1485 L1212,1494 L1240,1505 L1256,1520 L1264,1534 L1290,1534 L1300,1530 L1302,1520 L1294,1505 L1286,1485 L1279,1468 L1282,1450 L1286,1426 "
"L1292,1416 L1293,1404 L1291,1402 L1291,1398 L1294,1393 L1298,1389 L1315,1375 L1315,1345 L1290,1335 L1266,1331 L1262,1327 L1259,1322 L1259,1318 L1261,1317 L1261,1308 L1259,1306 L1259,1302 L1262,1297 L1265,1292 "
"L1285,1285 L1335,1280 L1350,1245 L1357,1233 L1365,1222 L1380,1200 L1420,1185 L1505,1185 L1505,1145 L1440,1140 L1380,1115 L1345,1090 L1345,1030 L1385,1000 L1440,990 L1440,960 L1385,940 L1365,890 L1365,790 L1345,720 L1290,700 L1288,665 L1295,654 L1316,630 L1316,570 L1314,523 ")
add('outer-lands','<path id="water.sea" data-layer="water" class="rm-f-water" d="%sL1314,0 L2048,0 L2048,2048 L570,2048 L570,1420Z"/>'%sea)
def spline(pts,n=6):
    p=[pts[0]]+pts+[pts[-1]];r=[]
    for i in range(1,len(p)-2):
        a,b,c,e=p[i-1:i+3]
        for k in range(n):
            t=k/n
            r.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-e[j])*t*t+(3*b[j]-a[j]-3*c[j]+e[j])*t**3) for j in(0,1)))
    return r+[pts[-1]]
R=[[(621,913),(636,911),(648,916),(655,928),(664,940),(681,945),(706,943),(731,945),(756,944),(773,941),(782,928),(784,911),(785,894),(793,882),(808,879),(851,879),(881,879),(901,881),(910,888),(914,901),(921,909),(936,912),(1006,911),(1081,911),(1096,914),(1103,926),(1107,938),(1118,945),(1156,944),(1206,944),(1262,946)],
[(1265,877),(1264,911),(1262,946),(1263,971),(1264,993),(1273,1006),(1296,1008),(1316,1008),(1326,1016),(1328,1041),(1328,1091),(1328,1123),(1336,1133),(1361,1135),(1393,1134),(1413,1136),(1422,1146),(1427,1161),(1436,1167),(1458,1169)],
[(1006,911),(1008,951),(1006,986),(1011,1002),(1023,1008),(1036,1015),(1041,1028),(1051,1037),(1071,1041),(1116,1039),(1128,1043),(1135,1056),(1137,1075)]]
road=unary_union([LineString(spline(r)).buffer(W:=3) for r in R]).simplify(.4)
polys=[road] if road.geom_type=='Polygon' else list(road.geoms)
dd=' '.join('M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in ring.coords[:-1])+'Z' for p in polys for ring in [p.exterior,*p.interiors])
add('plains','<path id="road.main" data-layer="decorations" class="rm-f-road" d="%s"/>'%dd)
# rocks
hill=[h for h in holes if h.area>2000]
n=0
seen=[Polygon(r) for r in rings]
for m in re.finditer(r'<path id="(wall|ledge)[^"]*" class="rm-s-wall"[^>]* d="([^"]+)"',D):
    q=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',m.group(2))]
    if len(q)>3 and (q[0]==q[-1] or 'Z' in m.group(2)) and Polygon(q).area<400 and not any(o.area<400 and o.distance(Polygon(q))<2 for o in seen): rings.append(q);seen.append(Polygon(q))
for r in rings:
    p=Polygon(r)
    if p.area<400 and not (630<p.centroid.x<650 and 920<p.centroid.y<936) and Point(1488,1166).distance(p)>4:
        n+=1; add('rocks','<path id="rock.%d" data-layer="decorations" class="rm-f-rock" d="M%sZ"/>'%(n,' L'.join('%d,%d'%q for q in r)))
foot=[r for r in rings if Polygon(r).area<400 and Point(1488,1166).distance(Polygon(r))<=4]
print('foot',foot)
add('east-coast','<path id="landmark.lighthouse" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1488,1138 L1484,1150 L1483,1160 L1478,1175 L1488,1177 L1499,1174 L1495,1161 L1491,1149Z"/>')
add('east-coast','<path id="landmark.lighthouse.ridge" data-layer="landmarks" class="rm-s-detail" d="M1488,1150 L1489,1159 L1486,1167"/>')
# peaks: apex x,y,scale,mirror
H=[(798,753,1.05,0),(824,782,.95,1),(794,788,.95,0),(802,819,.9,1),
 (892,794,1.0,0),(895,826,.95,1),(931,824,1.05,0),(967,826,1,1),(1018,784,1.05,0),(1029,819,.95,1),(996,849,1.1,0),(1025,853,.9,1),
 (842,910,1.05,0),(824,945,.95,1),(792,972,1.0,0),(765,980,.9,1),(778,1009,.9,1),(804,1008,.95,0),(842,979,1.0,0),
 (870,985,.95,1),(908,1010,1.05,0),(964,948,.95,1),(963,986,.95,0),(937,1008,1.0,1),
 (606,1139,1,0)]
fp=[]
def use(name,i,ax,ay,s,m,w,h,anx,any_,apx,apy):
    W,Hh=round(w*s,1),round(h*s,1)
    x=round(ax-(apx if not m else w-apx)*s,1);y=round(ay-apy*s,1)
    t=''
    if m: t=' transform="translate(%g 0) scale(-1 1)"'%round(2*x+W,1)
    return '<use id="%s" data-layer="decorations" href="#rm-%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(i,name,x,y,W,Hh,t)
def mf(ax,ay,s): return Polygon([(ax+(x-58)*s,ay+(y-7)*s) for x,y in((58,7),(92,23),(117,76),(3,76),(24,35))])
def hf(ax,ay,s,m):
    k=-1 if m else 1
    return Polygon([(ax,ay),(ax-14*k*s,ay+29.5*s),(ax+16*k*s,ay+26.5*s)])
cand=sorted(((dx,dy) for dx in range(-30,31) for dy in range(-30,31)),key=lambda q:q[0]**2+q[1]**2)
placed=[]
def fit(f,s):
    def ok(p): return any(p.buffer(3.5).within(h) for h in hill) and all(p.distance(q)>=2.5 for q in placed)
    for dx,dy in cand:
        for sc in s:
            p=f(dx,dy,sc)
            if ok(p): placed.append(p);return dx,dy,sc
M=[]
for ax,ay,s,a in((958,747,1,'north-hills'),(905,937,.95,'middle-mountains')):
    r=fit(lambda dx,dy,sc:mf(ax+dx,ay+dy,sc),(s,.95,.9))
    print('mtn',ax,ay,r)
    if r: M.append((ax+r[0],ay+r[1],r[2],0,a))
H2=[]
for ax,ay,s,m in H[:-1]:
    r=fit(lambda dx,dy,sc:hf(ax+dx,ay+dy,sc,m),(s,.9))
    print('hill',ax,ay,r)
    if r: H2.append((ax+r[0],ay+r[1],r[2],m))
H=H2+H[-1:]
for i,(ax,ay,s,m,a) in enumerate(M,1):
    add(a,use('mountain','mountain.%d'%i,ax,ay,s,m,120,80,60,78,58,7))
    fp.append((('mountain',i),mf(ax,ay,s)))
for i,(ax,ay,s,m) in enumerate(H,1):
    a='west-hollow' if ax<640 else 'north-hills' if ay<880 else 'middle-mountains'
    add(a,use('hill','hills.%d'%i,ax,ay,s,m,36,34,18,32,17,2.5))
    k=-1 if m else 1
    fp.append((('hill',i),Polygon([(ax,ay),(ax-14*k*s,ay+29.5*s),(ax+16*k*s,ay+26.5*s)])))
for n_,p in fp:
    if n_!=('hill',len(H)) and not any(p.buffer(3).within(h) for h in hill): print('out',n_,p.centroid)
for i,(a,p) in enumerate(fp):
    for b,q in fp[:i]:
        if p.distance(q)<2: print('touch',a,b,round(p.distance(q),1),round(p.intersection(q).area))
t=open('decor.svg').read()
for a,ss in out.items(): t=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(ss)+'\n',t)
open('out/decor.svg','w').write(t)
