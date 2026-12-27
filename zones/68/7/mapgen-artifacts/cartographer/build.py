import json,re
from shapely.geometry import shape,Polygon,LineString,Point,box
from shapely.ops import unary_union
T=1.2
d=json.load(open('walkable.geojson'))['features']
u=unary_union([shape(f['geometry']).buffer(.6) for f in d]).buffer(-.6)
print(u.geom_type,[round(Polygon(r).area) for r in u.interiors])
# the exit: the map's floor ends at the zone line
EX=713
u=u.difference(box(EX,1240,760,1292))
if u.geom_type!='Polygon': u=max(u.geoms,key=lambda g:g.area)
u=u.buffer(0)
ring=list(u.exterior.coords)[:-1]
def on(p):
    x,y=p
    if y<800.8 and 1170<x<1200:return 'n'
    if x<896.8 and 1075<y<1100:return 'w'
    if abs(x-EX)<.5 and 1265<y<1292:return 'e'
    if x>1535.2:return 'ne'
n=len(ring)
tags=[on(p) for p in ring]
print([(ring[i],t) for i,t in enumerate(tags) if t])
# walls: runs between the four mouths, mouth end points kept
i0=next(i for i in range(n) if tags[i] and not tags[(i+1)%n])
runs=[];cur=[ring[i0]];st=tags[i0]
for k in range(1,n+1):
    i=(i0+k)%n
    if tags[i]:
        if tags[i-1] is None or len(cur)>1: 
            cur.append(ring[i]); runs.append((st,tags[i],cur))
        cur=[ring[i]];st=tags[i]
    else:cur.append(ring[i])
r=lambda c:(round(c[0]),round(c[1]))
def simp(c):
    o=[]
    for p in LineString(c).simplify(T).coords:
        p=r(p)
        if not o or o[-1]!=p:o.append(p)
    return o
ID={frozenset('nw'):'wall-t9b17d',frozenset(('w','e')):'wall-t39076',frozenset(('e','ne')):'wall-t8f886',frozenset(('ne','n')):'wall-te0102'}
P=lambda c:'M'+' L'.join('%d,%d'%p for p in c)
walls=[];fl=[];mouth={}
for a,b,c in runs:
    s=simp(c)
    for t,p in((a,s[0]),(b,s[-1])):mouth.setdefault(t,[]).append(p)
    walls.append((ID[frozenset((a,b))],P(s)));fl+=s;print(a,b,len(s),s[0],s[-1])
holes=[]
for h in u.interiors:
    q=Polygon(h);c=q.centroid
    if q.area<300:continue
    if abs(c.x-832)<8 and abs(c.y-1248)<8:continue   # round cave: ground, no water
    s=simp(h.coords)[:-1];holes.append(s)
    walls.append(('wall-tcec5d' if c.x<1000 else 'wall-tabef0',P(s)+' Z'))
f=P(fl)+' Z '+' '.join(P(h)+' Z' for h in holes)
pg=Polygon(fl,holes);print('valid',pg.is_valid,len(fl),pg.area,u.area,mouth)
def two(t,k):return sorted(mouth[t],key=lambda p:p[k])
n1,n2=two('n',0);w1,w2=two('w',1);e1,e2=two('e',1);m1,m2=two('ne',1)
ctx=[('floor-2',[n1,(1177,766),(1190,766),n2]),
('floor-3',[w1,(862,1081),(862,1094),w2]),
('floor-4',[m1,(1570,698),(1570,711),m2]),
('floor-5',[e1,(733,1273),(748,1273),(748,1282),(740,1282),(724,1287),e2])]
# r1: four thick columns, and the floor cut where the slopes change shade
import shapely.ops as so


K=[(1412,796,5),(1264,857,5),(1283,869,4),(1361,866,5)]
cols=[]
for x,y,q in K:
    k=2
    cols.append([(x-k,y-q),(x+k,y-q),(x+q,y-k),(x+q,y+k),(x+k,y+q),(x-k,y+q),(x-q,y+k),(x-q,y-k)])
CUT=[((1003,1004),(992,1014)),((987,1027),(976,1034)),((937,1146),(933,1158)),((694,1339),(702,1351)),((660,1356),(650,1370))]
parts=[Polygon(fl,holes+cols)]
for c in []:
    assert c[0] in fl and c[1] in fl,c
    parts=[g for q in parts for g in so.split(q,LineString(c)).geoms]
print('parts',[(round(g.area),g.representative_point().coords[0]) for g in parts])
AT=[('floor-1',(1340,810))]
def pd(g):return ' '.join(P([r(p) for p in h.coords][:-1])+' Z' for h in [g.exterior,*g.interiors])
floors=[(i,pd(next(g for g in parts if g.contains(Point(a))))) for i,a in AT]
assert len(parts)==len(AT)
for n,c in enumerate(cols):walls.append(('wall-%d'%(n+1),P(c)+' Z'))
# r2: the sill at the north-east cave, the outer foot of the two banks
LED=[[(1438,759),(1443,759),(1446,762),(1448,764),(1450,766)],
[(1288,831),(1290,836),(1294,841),(1299,842),(1304,848),(1314,851),(1318,849),(1322,842),(1327,839),(1331,832),(1331,823),(1326,817)],
[(1400,833),(1398,829),(1394,823),(1388,822),(1383,816),(1373,813),(1369,816),(1366,821),(1361,825),(1357,832),(1357,841),(1361,847)],
[(1172,820),(1174,822),(1179,824),(1184,824),(1186,826)]]
for n,c in enumerate(LED):walls.append(('ledge-%d'%(n+1),P(c)))
o='<g id="tunnels" data-name="Tunnels">\n'
for i,p in floors:o+='<path id="%s" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>\n'%(i,p)
for i,c in ctx:o+='<path id="%s" class="rm-f-floor_field" data-layer="context"%s d="%s Z"/>\n'%(i,' data-covered="no"' if i=='floor-5' else '',P(c))

for i,p in walls:o+='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(i,p)
s=open('out/drawing.svg').read();s=re.sub(r'\n<g id="tunnels".*?</g>','',s,flags=re.S)
open('out/drawing.svg','w').write(s.replace('</svg>',o+'</g>\n</svg>').replace('</defs><g','</defs>\n<g'))
