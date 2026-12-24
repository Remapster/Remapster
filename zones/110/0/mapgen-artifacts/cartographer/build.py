import sys,json,re,pickle,math
sys.path.insert(0,'.')
import numpy as np, shapely
from shapely.geometry import LineString,shape,Polygon,Point,MultiLineString,box
from shapely.ops import linemerge
from lxml import etree
fl=shape(json.load(open('scratch/floor.json')))
SM=lambda p:max((lambda q:q.geoms if q.geom_type!='Polygon' else [q])(p.buffer(-4).buffer(8).buffer(-4)),key=lambda q:q.area)
ext=Polygon(fl.exterior)
ring=[tuple(p) for p in Polygon(ext.buffer(4).buffer(-6.5).buffer(2.5).exterior if False else SM(ext).exterior).simplify(2.4).exterior.coords][:-1]
gaps=[]
def proj(p):
    L=LineString(ring+[ring[0]]);return L.project(Point(p)),L.length
def replace(pts):
    """put pts in place of the short part of the ring between its first and last point"""
    global ring
    a,T=proj(pts[0]);b,_=proj(pts[-1])
    d=[];s=0
    for i in range(len(ring)):
        d.append(s);s+=math.dist(ring[i],ring[(i+1)%len(ring)])
    if (b-a)%T>T/2:a,b=b,a;pts=pts[::-1]
    keep=[(d[i],ring[i]) for i in range(len(ring)) if not (0<=(d[i]-a)%T<=(b-a)%T)]
    keep.sort(key=lambda t:(t[0]-b)%T)
    ring=[p for _,p in keep]+list(pts)
    # drop neighbours too near the new ends
    n=len(pts)
    while math.dist(ring[0],pts[-1])<4:ring.pop(0)
    while math.dist(ring[-n-1],pts[0])<4:ring.pop(-n-1)
def gap(a,b):gaps.append((a,b))
replace([(1078,492),(1078,480),(1082,480),(1091,480),(1097,480),(1098,492)]);gap((1082,480),(1091,480))
replace([(1397,512),(1406,512),(1418,512),(1440,512),(1440,522)]);gap((1406,512),(1418,512))
replace([(1494,608),(1504,608),(1504,626),(1504,638),(1536,640),(1536,650)]);gap((1504,626),(1504,638))
replace([(981,1818),(1002,1818)]);gap((981,1818),(1002,1818))
replace([(817,1674),(824,1677)]);gap((817,1674),(824,1677))
replace([(499,1447),(503,1454)]);gap((499,1447),(503,1454))
R=lambda p:(round(p[0]),round(p[1]))
def clean(pts):
    o=[]
    for p in map(R,pts):
        if not o or o[-1]!=p:o.append(p)
    return o
ring=clean(ring)
mass=[clean(SM(Polygon(i)).simplify(2.4).exterior.coords)[:-1] for i in fl.interiors if Polygon(i).area>3000]
wk=max((shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']),key=lambda s:s.area)
ponds=[]
for i in wk.interiors:
    p=Polygon(i)
    for q in [(588,1180),(544,1390),(688,1200),(1328,1262)]:
        if p.contains(Point(q)) and p.area<4000 and p.area>200:
            ponds.append(clean(SM(p).simplify(1.6).exterior.coords)[:-1])
print('ring',len(ring),'mass',[len(m) for m in mass],'ponds',len(ponds))
# ledges
led=pickle.load(open('scratch/led.pkl','rb'))
drop={'L0','L1','L2','L7','L13','L11','L14','L16','L17','L23','L20','L19'}
rings=[ring]+mass
def insert(p):
    """the nearest ring point; a new vertex when none is near"""
    best=min(((LineString(r+[r[0]]).distance(Point(p)),k) for k,r in enumerate(rings)))
    if best[0]>11:return None
    r=rings[best[1]];L=LineString(r+[r[0]])
    v=min(r,key=lambda q:math.dist(q,p))
    if math.dist(v,p)<best[0]+5:return v
    s=L.project(Point(p));q=R(L.interpolate(s).coords[0]);t=0
    for i in range(len(r)):
        t+=math.dist(r[i],r[(i+1)%len(r)])
        if t>=s:r.insert(i+1,q);break
    return q
ledges=[]
for n,L,s,_ in led:
    if n in drop:continue
    pts=clean(LineString(L).simplify(1.9).coords)
    for e in (0,-1):
        q=insert(pts[e])
        if q:
            while len(pts)>2 and math.dist(pts[1 if e==0 else -2],q)<7:pts.pop(e)
            pts[e]=q
    ledges.append((n,pts))
# traced ids
W=etree.parse('walls.svg');tr={}
for el in W.iter('{*}path'):
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',el.get('d'))]
    tr[el.get('id')]=LineString(list(zip(n[::2],n[1::2])))
used=set()
def tid(pts,near=3.5):
    L=LineString(pts);b=L.buffer(near);c=[(g.intersection(b).length,i) for i,g in tr.items() if i not in used and g.intersects(b)]
    c=[x for x in c if x[0]>8]
    if not c:return None
    i=max(c)[1];used.add(i);return i
D=lambda pts,z=False:'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if z else '')
cnt={'wall':0,'ledge':0,'floor':0,'slope':0}
def new(k):cnt[k]+=1;return f'{k}-{cnt[k]}'
G={}
names={}
def add(area,name,id,layer,cls,d,**x):
    names.setdefault(area,name)
    G.setdefault(area,[]).append(dict(id=id,**{'data-layer':layer,'class':cls},**x,d=d))
F='rm-f-floor_field';B='rm-f-floor_built'
add('fields','The fields',new('floor'),'floor-L0',F,' '.join([D(ring,1)]+[D(m,1) for m in mass]+[D(p,1) for p in ponds]),**{'fill-rule':'evenodd'})
# outer edge in pieces
gs={frozenset(g) for g in gaps}
cuts=[(1186,679),(1360,560),(1360,740),(1549,1035),(1380,1200),(1100,1395),(1226,1610),(700,1580),(700,1300),(560,1290),(700,980),(850,740),(960,1586)]
cv={min(ring,key=lambda q:math.dist(q,c)) for c in cuts}
i0=next(i for i in range(len(ring)) if frozenset((ring[i-1],ring[i])) in gs)
seq=ring[i0:]+ring[:i0];pieces=[[seq[0]]]
for p in seq[1:]:
    if frozenset((pieces[-1][-1],p)) in gs:pieces.append([p]);continue
    pieces[-1].append(p)
    if p in cv:pieces.append([p])
def area_of(pts):
    c=LineString(pts).interpolate(.5,normalized=True);x,y=c.x,c.y
    if y<700 and x>1060:return 'bridge-valleys','The valleys to the bridges'
    if x<640 and y>1130:return 'fountains','The two fountains'
    if y>1290 and x<1000 and y<1700:return 'dietmunds-field',"Dietmund's Field"
    if y>1500:return 'south-way','The way to Pashhow Marshlands'
    if x>1240:return 'east-fields','The fields in the east'
    if y<1000:return 'north-fields','The fields in the north'
    return 'brutuss-field',"Brutus's Field"
for p in pieces:
    if len(p)>1:add(*area_of(p),tid(p) or new('wall'),'walls','rm-s-wall',D(p))
for m in mass:
    add(*area_of(m+[m[0]]),tid(m+[m[0]]) or new('wall'),'walls','rm-s-wall',D(m,1))
for n,p in ledges:
    t=tid(p);add(*area_of(p),t.replace('wall-','ledge-') if t else new('ledge'),'walls','rm-s-wall',D(p))
    print(n,p[0],p[-1])
for s in json.load(open('scratch/slopes.json')):
    s=[tuple(p) for p in s];add(*area_of(s),new('ledge'),'slopes','rm-s-slope',D(s))
# stone walls, open at their arches
bv='bridge-valleys','The valleys to the bridges'
def near(p):return insert(p) or R(p)
for w in ([(1138,646),(1153,626)],[(1167,609),(1179,594)],[(1371,658),(1382,677)],[(1394,697),(1405,716)],
          [(1264,644),(1277,681)],[(1290,689),(1332,682)]):
    c=LineString(w).intersection(Polygon(ring))
    c=max(getattr(c,'geoms',[c]),key=lambda q:q.length)
    w=[R(p) for p in c.coords]
    add(*bv,tid(w,3) or new('wall'),'walls','rm-s-wall_built',D(w))
# the tunnels to Crawlers' Nest
cn='crawlers-nest',"The tunnels to Crawlers' Nest"
l=[(817,1674),(814,1679),(811,1686),(812,1696)];r=[(824,1677),(820,1683),(818,1689),(819,1694)]
u=[(499,1447),(494,1452),(487,1454),(481,1453)];w=[(503,1454),(497,1458),(489,1461),(481,1459)]
for a,b,c in ((l,r,[(809,1730),(816,1730)]),(u,w,[(446,1453),(446,1459)])):
    add(*cn,new('floor'),'floor-L0','rm-f-paper',D(a+b[::-1],1))
    add(*cn,new('floor'),'context','rm-f-paper',D([a[-1],c[0],c[1],b[-1]],1))
    add(*cn,new('wall'),'walls','rm-s-trail',D(a));add(*cn,new('wall'),'walls','rm-s-trail',D(b))
# south way on
s=Polygon(clean(SM(ext).simplify(2.4).exterior.coords)).intersection(box(960,1818,1030,1856))
add('south-way','The way to Pashhow Marshlands',new('floor'),'context',F,D(CTX:=[(981,1818),(982,1836),(981,1856),(1001,1856),(1004,1840),(1002,1818)],1))
# bridges
br='bridges','The three bridges'
add(*br,new('floor'),'context',B,D([(1082,480),(1082,332),(1091,332),(1091,480)],1))
add(*br,new('floor'),'context',B,D([(1504,626),(1640,564),(1788,496),(1791,503),(1643,572),(1504,638)],1))
disk=Polygon([(1467+14*math.cos(t),416+14*math.sin(t)) for t in np.linspace(0,2*math.pi,17)[:-1]])
arm=Polygon([(1406,512),(1456,424),(1467,430),(1418,512)])
nw=Polygon([(1457,411),(1384,282),(1390,279),(1464,408)]);ea=Polygon([(1470,412),(1574,412),(1574,420),(1470,420)])
ea=Polygon([(1474,416),(1574,416),(1574,424),(1474,424)])
pl=Polygon(clean(arm.union(disk).exterior.coords))
add(*br,new('floor'),'floor-L0',B,D([R(p) for p in pl.exterior.coords[:-1]],1))
for a in (nw,ea):
    a=a.difference(pl);a=max(a.geoms,key=lambda q:q.area) if a.geom_type!='Polygon' else a
    add(*br,new('floor'),'context',B,D(clean(a.exterior.coords)[:-1],1))
wl=pl.exterior.difference(nw.buffer(.3)).difference(ea.buffer(.3)).difference(LineString([(1406,512),(1418,512)]).buffer(.6))
wl=linemerge(wl) if wl.geom_type!='LineString' else wl
for q in getattr(wl,'geoms',[wl]):
    c=clean(q.coords)
    if q.length>4:add(*br,tid(c) or new('wall'),'walls','rm-s-wall_built',D(c))
# coast, from the game map
co='coast','The coast'
C1=[(72,556),(88,551),(114,537),(136,547),(157,528),(179,525),(206,513),(222,522),(244,527),(256,545),(272,558),(294,554),(309,572),(326,595),(339,606),(352,594),(369,594),(386,606),(416,602),(446,611),(484,606),(521,611),(557,617),(591,622),(627,607),(657,618),(697,606),(722,604),(745,586),(761,574),(764,546),(785,536),(800,511),(835,501),(890,505),(910,491),(960,496),(985,486),(1020,490),(1060,478),(1078,480)]
C2=[(1097,480),(1111,476),(1135,484),(1167,500),(1178,519),(1192,510),(1212,515),(1246,502),(1280,512),(1310,494),(1345,490),(1382,502),(1397,512)]
C3=[(1440,512),(1452,513),(1477,495),(1505,487),(1535,462),(1562,471),(1602,457),(1617,465),(1600,502),(1565,557),(1527,580),(1510,600),(1504,608)]
C4=[(1536,650),(1557,655),(1542,690),(1536,712),(1547,730),(1536,770),(1545,795),(1540,810),(1550,845),(1565,882),(1589,930),(1575,950),(1574,980),(1597,1017),(1617,1020),(1612,1045),(1622,1067),(1647,1077),(1656,1091),(1637,1115),(1645,1132),(1605,1150),(1582,1185),(1570,1217),(1579,1250),(1591,1272),(1555,1285),(1547,1310),(1510,1340),(1512,1362),(1485,1375),(1460,1402),(1464,1415),(1450,1440),(1422,1457),(1402,1457),(1377,1491),(1355,1500),(1351,1527),(1360,1545),(1355,1572),(1382,1597),(1422,1610),(1447,1602),(1475,1612),(1485,1637),(1472,1665),(1479,1690),(1462,1732),(1425,1752),(1407,1782),(1382,1795),(1380,1812),(1354,1845),(1361,1862),(1320,1887),(1322,1900),(1300,1922),(1276,1950)]
def soft(c):
    o=[c[0]]
    for a,b in zip(c,c[1:]):
        if math.dist(a,b)<14:o.append(((a[0]+b[0])/2,(a[1]+b[1])/2));continue
        for t in (.25,.75):o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    return clean(o+[c[-1]])
for c in map(soft,(C1,C2,C3,C4)):add(*co,new('wall'),'walls','rm-s-water_edge',D(c))
src=open('drawing.svg').read().replace('</svg>','')
out=src.rstrip()+'\n'
for a,els in G.items():
    out+=f'<g id="{a}" data-name="{names[a]}">\n'+''.join('<path '+' '.join(f'{k}="{v}"' for k,v in e.items())+'/>\n' for e in els)+'</g>\n'
open('out/drawing.svg','w').write(out+'</svg>\n')
P=Polygon(ring,mass);print('valid',P.is_valid,shapely.is_valid_reason(P),{k:len(v) for k,v in G.items()})
for q in [(1392,565),(1421,672),(960,772),(926,740),(505,1450),(1283,1023),(737,956),(583,1440),(837,836),(777,1043),(610,1268),(1021,1792),(1089,544),(499,1491),(805,1696)]:print(q,P.contains(Point(q)),end=' ')
