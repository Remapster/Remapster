import re,math,pickle,numpy as np
from shapely.geometry import Polygon,LineString,box,Point,MultiLineString
from shapely.ops import unary_union,linemerge,split
from scipy import ndimage as nd
T={}
for m in re.finditer(r'<path [^>]*>',open('walls.svg').read()):
    t=m[0];d=re.search(r' d="([^"]+)',t)[1]
    T[re.search(r'id="wall-(t\w+)',t)[1]]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
A={};n={}
def add(area,layer,cls,pts,kind=None,closed=False,id=None,extra=''):
    if kind is None: kind='floor' if 'rm-f' in cls else 'wall'
    if id is None: n[kind]=n.get(kind,0)+1; id=f'{kind}-{n[kind]}'
    if isinstance(pts,str): d=pts
    else: d='M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)+(' Z' if closed else '')
    A.setdefault(area,[]).append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
def polyd(p):
    out=[]
    for q in getattr(p,'geoms',[p]):
        for r in [q.exterior,*q.interiors]:
            c=[(round(x),round(y)) for x,y in r.coords[:-1]]
            c=[a for i,a in enumerate(c) if a!=c[i-1]]
            out.append('M'+' L'.join(f'{x},{y}' for x,y in c)+' Z')
    return ' '.join(out)
def rnd(p):
    q=Polygon([(round(x),round(y)) for x,y in p.exterior.coords],[[(round(x),round(y)) for x,y in h.coords] for h in p.interiors])
    return q if q.is_valid else q.buffer(0)
pol=pickle.load(open('scratch/pol.pkl','rb'))
main,isle=sorted(pol.geoms,key=lambda p:-p.area)[:2]
main=unary_union([main,box(1108,1212,1140,1231),Polygon([(1376,1192),(1383,1180),(1394,1190),(1394,1194)])]).buffer(1).buffer(-1).simplify(.8)
main=rnd(main);isle=rnd(isle)
# white wall
WW=[(1105,1221),(1114,1216),(1125,1215),(1139,1218),(1154,1216),(1168,1218),(1184,1215),(1202,1218),(1217,1216),(1229,1220),(1234,1221),(1229,1222),(1218,1225),(1202,1223),(1184,1226),(1168,1223),(1154,1225),(1139,1223),(1124,1226),(1113,1226)]
WE=[(1262,1221),(1268,1220),(1280,1216),(1295,1220),(1311,1216),(1328,1220),(1343,1216),(1352,1218),(1359,1221),(1351,1224),(1343,1225),(1328,1222),(1311,1226),(1295,1222),(1280,1225),(1268,1222)]
ww=unary_union([Polygon(WW),Polygon(WE)])
# context
jug=box(690,1100,733,1300); rol=box(1430,1251,1520,1300); jeu=box(1482,1000,1600,1160)
gate=box(1467,1284,1479,1298)
rb=[(1468,1297),(1478,1297),(1458,1542),(1448,1542)]
jb=[(1550,1095),(1652,1203),(1645,1210),(1543,1102)]
croL=rnd(unary_union([main.intersection(box(1430,1251,1520,1290)),Polygon([(1459,1290),(1458,1297),(1486,1297),(1485,1290)])]).buffer(.5,join_style=2).buffer(-.5,join_style=2))
c=[(round(x),round(y)) for x,y in max([main.intersection(jeu)] if main.intersection(jeu).geom_type=='Polygon' else main.intersection(jeu).geoms,key=lambda p:p.area).exterior.coords[:-1]]
if Polygon(c).exterior.is_ccw: c=c[::-1]
a=min(range(len(c)),key=lambda i:math.dist(c[i],(1515,1134)));b=min(range(len(c)),key=lambda i:math.dist(c[i],(1550,1091)))
S1=[(1550,1095),(1543,1102),(1533,1106),(1524,1111),(1522,1119),(1525,1128),(1520,1135)]
for path in (S1,S1[::-1]):
    lo,hi=(b,a) if path is S1 else (a,b)
    ring=[c[(hi+k)%len(c)] for k in range((lo-hi)%len(c)+1)]
    q=Polygon(ring+path)
    if q.is_valid and q.area>3000: cjeu=q
print('jeuno ground',round(cjeu.area),list(cjeu.exterior.coords))
cj=main.intersection(box(699,1100,733,1165));cj=max(getattr(cj,'geoms',[cj]),key=lambda p:p.area);cj=rnd(cj)
F=main.difference(unary_union([jug,rol,jeu]));F=max(getattr(F,'geoms',[F]),key=lambda p:p.area)
# tunnels: (floor polygon, sides)
beau=[(697,567),(692,561),(689,553)],[(691,568),(686,561),(683,553)]
k7=[(1356,902),(1361,907),(1368,910),(1373,910),(1375,913),(1372,916),(1366,916),(1358,913),(1351,908)]
isl=[(1227,1423),(1222,1429),(1218,1441),(1214,1443)],[(1232,1429),(1228,1432),(1224,1441),(1219,1447)]
tb=Polygon(beau[0]+beau[1][::-1]);tk=Polygon(k7);ti=Polygon(isl[0]+isl[1][::-1])
ext=[Polygon([(697,567),(703,572),(697,578),(691,568)]),Polygon([(1356,902),(1351,897),(1345,904),(1351,908)]),Polygon([(1227,1423),(1231,1417),(1238,1425),(1232,1429)])]
F2=rnd(unary_union([F.difference(ww),ext[0],ext[1]]).buffer(.2).buffer(-.2));isle=rnd(isle.union(ext[2]))
F2=max(F2.geoms,key=lambda p:p.area) if hasattr(F2,'geoms') else F2
add('downs','floor-L0','rm-f-floor_field',polyd(F2),extra=' fill-rule="evenodd"')
add('island','floor-L0','rm-f-floor_field',polyd(isle))
for ar,cl,p in (('jugner-road','rm-f-floor_field',cj),('rolanberry-road','rm-f-floor_field',croL),('jeuno-road','rm-f-floor_field',cjeu)):
    add(ar,'context',cl,polyd(p),extra=' data-covered="no"')
# rock walls
def walls(area,p,cuts):
    c=unary_union(cuts)
    for q in getattr(p,'geoms',[p]):
        for r in [q.exterior,*q.interiors]:
            L=LineString(r.coords).difference(c)
            if L.is_empty: continue
            if L.geom_type=='MultiLineString': L=linemerge(L)
            for g in getattr(L,'geoms',[L]):
                if g.length<4: continue
                pts=[]
                for x,y in g.coords:
                    a=(round(x),round(y))
                    if not pts or pts[-1]!=a: pts.append(a)
                cl=pts[0]==pts[-1]
                if cl: pts=pts[:-1]
                add(area,'walls','rm-s-wall',pts,closed=cl)
e=.4
walls('downs',F2,[box(732.4,1100,733.6,1300),box(1430,1250.4,1520,1251.6),box(1481.4,1000,1482.6,1160),
  tb.union(ext[0]).buffer(1),tk.union(ext[1]).buffer(1)])
walls('island',isle,[ti.union(ext[2]).buffer(1)])
# covered ways
def nearest(p):
    b=[]
    for l in A['downs']:
        if 'rm-s-wall"' in l and ' Z"' not in l:
            q=[tuple(map(int,z.split(','))) for z in re.findall(r'\d+,\d+',re.search(r' d="([^"]+)',l)[1])]
            b+=[q[0],q[-1]]
    return min(b,key=lambda z:math.dist(z,p))
for p,t in (((697,578),(691,568)),((1351,897),(1356,902)),((1345,904),(1351,908))):
    w=nearest(p);print('mouth',w,t)
    add('downs','walls','rm-s-wall',[w,t])
add('beaucedine-tunnel','floor-L0','rm-f-paper',[*beau[0],*beau[1][::-1],],closed=True)
add('beaucedine-tunnel','context','rm-f-paper',[(689,553),(688,546),(689,521),(683,521),(682,546),(683,553)],closed=True,extra=' data-covered="yes"')
for s in beau: add('beaucedine-tunnel','walls','rm-s-trail',s)
add('k7-cave','floor-L0','rm-f-paper',k7,closed=True);add('k7-cave','walls','rm-s-trail',k7)
add('island-tunnel','floor-L0','rm-f-paper',[*isl[0],*isl[1][::-1]],closed=True)
for s in isl: add('island-tunnel','walls','rm-s-trail',s)
add('island-tunnel','context','rm-f-paper',[(1214,1443),(1202,1451),(1207,1457),(1219,1447)],closed=True,extra=' data-covered="yes"')
# burrows
Z=np.load('scratch/h.npz');H=Z['H'];ok=np.isfinite(H);S=nd.gaussian_filter(np.where(ok,H,0),12)
def h(x,y): return S[int((y-520)*4),int((x-460)*4)]
bur='t0be4f t5d63f t774cd t0fcf6 tf7f9d tc11f1 tf1c03 t52572 t09e4f t6853a t93b20 ted821 t01d46 t20143 t866c1'.split()
info=[];PASS=[]
import json
from shapely.geometry import shape
L1=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['level']==1]
L1=[g for g in L1 if g.area>300]
for b in bur:
    P=list(T[b]);area='burrows'
    cc=Polygon(P).centroid;m0=((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2)
    dx,dy=(math.copysign(.7071,m0[0]-cc.x),math.copysign(.7071,m0[1]-cc.y))
    pc=min(L1,key=lambda g:g.distance(cc))
    pr=[(x*dx+y*dy,-x*dy+y*dx) for x,y in pc.exterior.coords]
    far=max(t for t,_ in pr);ax=[w for t,w in pr if t>far-4];ax=(min(ax)+max(ax))/2
    side=1 if -P[0][0]*dy+P[0][1]*dx>ax else -1
    pt=lambda t,w:(round(t*dx-w*dy),round(t*dy+w*dx))
    t0=P[0][0]*dx+P[0][1]*dy;t1=P[-1][0]*dx+P[-1][1]*dy
    P=[pt(far,ax+3.6*side),pt(t0,ax+3.6*side)]+P[1:-1]+[pt(t1,ax-3.6*side),pt(far,ax-3.6*side)]
    PASS.append(LineString([pt(min(t0,t1),ax),pt(far+2,ax)]).buffer(7));print(b,P)
    add('burrows','floor-L0','rm-f-paper',P,closed=True)
    big=len(P)==12
    if big:  # tail end open: the exit to The Eldieme Necropolis
        i=min((k for k in range(2,len(P)-3) if 9<=math.dist(P[k],P[k+1])<=12.1),key=lambda k:-abs((P[k][0]+P[k+1][0]-P[0][0]-P[-1][0]))-abs(P[k][1]+P[k+1][1]-P[0][1]-P[-1][1]))
        PASS.append(LineString([P[i],P[i+1]]).buffer(6))
        add(area,'walls','rm-s-trail',P[:i+1],id=f'wall-{b}'); add(area,'walls','rm-s-trail',P[i+1:])
    else: add(area,'walls','rm-s-trail',P,id=f'wall-{b}')
    c=Polygon(P).centroid
    # summit near the chamber
    best=max(((h(x,y),x,y) for x in np.arange(c.x-22,c.x+23,2) for y in np.arange(c.y-22,c.y+23,2)))
    _,x0,y0=best;prof=[h(x0,y0-r) for r in range(0,60,2)]
    r=2*next((k for k in range(5,29) if prof[k]-prof[k+1]<.2*2*1.25),28)
    info.append((b,round(x0),round(y0),round(best[0],1),r,round(prof[r//2],1)))
info=[(b,x,y,t,36,0) if b=='t93b20' else (b,x,y,t,r,lo) for b,x,y,t,r,lo in info]
print(*info,sep='\n')
pickle.dump(info,open('scratch/info.pkl','wb'))
for b,x0,y0,t,r,lo in info:
    if t-lo<5: print('low',b);continue
    r=min(max(r,18),34)
    pts=[(x0+r*1.05*math.sin(a),y0-r*math.cos(a)*.95) for a in np.radians(range(-60,61,12))]
    g=LineString(pts).difference(unary_union(PASS));g=max(getattr(g,'geoms',[g]),key=lambda a:a.length);pts=list(g.coords)
    add('mounds','slopes','rm-s-slope',pts,kind='ledge')
# ledges
L={k:T[k] for k in 'tb6dff tffff2 t47c7f t15332 t35a21 t40f9c tc29ff t2d929 t111f8 t778a1 ta2d24 t79e9c'.split()}
q=L['t40f9c'];q=q if q[0][1]<q[-1][1] else q[::-1]
f=T['tf7c0b'];f=f if f[0][1]<f[-1][1] else f[::-1]
c9=L.pop('tc29ff');c9=c9 if c9[0][0]>c9[-1][0] else c9[::-1]
L['t40f9c']=[(744,752),(728,753)]+q+f+c9
for k,pt in (('t2d929',[(880,650),(878,636)]),('t47c7f',[(816,617),(814,609)])):
    if L[k][0][1]>L[k][-1][1]: L[k]=L[k][::-1]
    L[k]=pt[::-1]+L[k]
L['t40f9c']+=[(684,783),(675,784)]
for k,p in L.items(): add('ledges','walls','rm-s-wall',p,id='ledge-'+k)
# ruins
for p in [[(768,709),(768,721)],[(768,725),(768,735)],[(816,709),(816,721)],[(816,727),(816,750)],[(790,765),(802,765)],[(811,765),(823,765)],
 [(873,704),(884,704)],[(896,692),(896,710)],[(896,738),(896,761)],[(896,767),(896,783)],[(896,793),(896,801)],[(890,801),(913,801)],
 [(1021,760),(1021,791)],[(1021,798),(1021,807)],[(1018,807),(1034,807)],[(1091,794),(1091,819)],[(1091,800),(1098,800)],[(1106,800),(1142,800)],
 [(1120,682),(1120,712)],[(1120,718),(1120,738)],[(1184,826),(1184,838)],[(1194,832),(1212,832)],[(960,830),(960,855)],[(960,860),(960,884)],[(940,894),(964,894)],
 [(760,893),(787,893)],[(792,893),(803,893)],[(796,885),(796,893)],[(853,911),(863,911)],[(877,899),(877,918)],[(973,902),(973,921)],
 [(1169,918),(1202,918)],[(1212,906),(1212,925)],[(739,1017),(739,1031)],[(739,1036),(739,1060)],[(1332,1070),(1349,1055)],[(1405,1050),(1415,1036)],
 [(1406,1138),(1420,1124)],[(1433,1104),(1429,1083)],[(1435,1071),(1456,1063)],[(1421,1154),(1407,1168)],[(1393,1182),(1381,1195)]]:
    g=LineString(p).intersection(F2.buffer(.6))
    g=max(getattr(g,'geoms',[g]),key=lambda a:a.length)
    add('ruins','walls','rm-s-wall_built',list(g.coords))
# coast: data where it has a shore, the game map beyond it
v=lambda s:[(x+64,y+64) for x,y in s]
add('coast','walls','rm-s-wall',v([(1050,172),(1090,150),(1140,126),(1155,128),(1170,172),(1156,205),(1152,320),(1143,400),(1145,480),(1155,532),(1188,562),(1194,600),(1193,628)]))
NE=max((p for p in F.exterior.coords if p[0]>1400 and p[1]<900),key=lambda p:p[0]+p[1])
je=min(((x,y) for x,y in cjeu.exterior.coords if x>1530 and y<1060),key=lambda p:p[1]-p[0]);print('NE',NE,'je',je)
add('coast','walls','rm-s-wall',[NE,(1419,896),(1418,930),(1424,943),(1434,949),(1452,948),(1477,953),(1482,966),(1484,990),(1505,1003),(1536,1010),(1556,1024),je])
add('coast','walls','rm-s-wall',[(1543,1102),(1533,1106),(1524,1111),(1522,1119),(1525,1128),(1531,1137),(1535,1152),(1531,1170),(1534,1190),(1536,1245),(1556,1262),(1570,1268),(1592,1288),(1606,1312),(1620,1322),(1600,1325),(1560,1312),(1500,1304),(1486,1297),(1478,1297)])
add('coast','walls','rm-s-wall',[(1468,1297),(1458,1297),(1440,1303),(1420,1298),(1409,1303),(1407,1314),(1402,1328),(1406,1345),(1398,1372),(1384,1396),(1366,1399),(1334,1390),(1320,1372),(1300,1364),(1280,1370),(1264,1360)])
sw=min((p for p in F.exterior.coords if p[0]>1090 and p[0]<1130 and p[1]>1240 and p[1]<1275),key=lambda p:p[0]-p[1])
add('coast','walls','rm-s-wall',[sw,(1090,1269),(1062,1268),(1044,1264),(1030,1267),(1012,1276),(989,1292),(934,1276),(860,1254),(804,1236),(794,1246),(787,1280),(758,1312),(742,1334),(734,1375),(742,1404),(764,1424),(810,1452),(864,1466),(867,1472),(910,1499),(900,1550),(889,1599),(859,1624),(854,1672),(814,1686),(811,1644),(770,1585),(719,1539),(712,1524),(694,1507),(680,1514),(678,1532),(660,1545),(645,1528),(600,1545),(564,1559),(545,1610),(529,1680),(537,1740),(549,1779),(499,1774),(469,1824),(449,1859),(434,1894),(442,1950)])
add('coast','walls','rm-s-wall',[(1199,1424),(1190,1432),(1190,1447),(1196,1458),(1214,1465),(1230,1463),(1236,1459)])
add('bolieevre-bridge','context','rm-f-floor_built',rb,closed=True,extra=' data-covered="no"')
add('artisan-bridge','context','rm-f-floor_built',jb,closed=True,extra=' data-covered="no"')
def edge(p,a,b,avoid):
    c=[(round(x),round(y)) for x,y in p.exterior.coords[:-1]]
    i=min(range(len(c)),key=lambda k:math.dist(c[k],a));j=min(range(len(c)),key=lambda k:math.dist(c[k],b));n_=len(c)
    f=[c[(i+k)%n_] for k in range((j-i)%n_+1)];g=[c[(i-k)%n_] for k in range((i-j)%n_+1)]
    return [q for q in (f,g) if avoid not in q][0]
for p,ar,a_,b_,av in ((cjeu,'jeuno-road',(1482,1077),(1550,1095),(1543,1102)),(cjeu,'jeuno-road',(1482,1099),(1525,1128),(1550,1095)),
    (croL,'rolanberry-road',(1481,1251),(1486,1297),(1458,1297)),(croL,'rolanberry-road',(1462,1251),(1458,1297),(1486,1297))):
    w=edge(p,a_,b_,av);w=[q for k,q in enumerate(w) if k in(0,len(w)-1) or math.dist(q,w[-1])>4]
    print('edge',w);add(ar,'walls','rm-s-wall',w)
names={'downs':'Batallia Downs','bolieevre-bridge':'Lord Bolieevre Bridge'}
s=open('drawing.svg').read();head=s[:s.index('<g ')] if '<g ' in s else s[:s.rindex('</svg>')]
body=''.join(f'<g id="{a}" data-name="{names.get(a,a.replace("-"," ").title())}">\n'+'\n'.join(x)+'\n</g>\n' for a,x in A.items())
open('out/drawing.svg','w').write(head+body+'</svg>\n')
