from shapely.geometry import box, LineString, Point
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
import re
CX,CY=928,992
def cor(*p): return LineString(p).buffer(6,cap_style=2,join_style=2,mitre_limit=5)
def rot(p,k):
    x,y=p[0]-CX,p[1]-CY
    for _ in range(k): x,y=-y,x
    return (x+CX,y+CY)
from shapely.ops import transform
def rotg(g,k):
    return transform(lambda x,y:tuple(zip(*[rot(q,k) for q in zip(x,y)])) if hasattr(x,'__len__') else rot((x,y),k),g)
def cross(x,y): return [box(x-16,y-10,x+16,y+10),box(x-10,y-16,x+10,y+16)]
P=[];L=[];T=[]
for k in range(4):
    q=[]
    # north hall, with the corner steps
    q+=[box(889,755,967,845),box(883,761,973,839)]
    # small chamber south of it, and the way that ends at the broken wall
    q+=[cor((928,840),(928,858)),box(924,858,932,861),box(916,861,940,886),box(924,886,932,889),cor((928,889),(928,915))]
    # arm from the ring to the centre, with its side niche
    q+=[cor((928,934),(928,973)),box(924,973,932,976),box(912,934,922,950)]
    # north-west cross, its four doorways and corridors (this quarter: the outer way on both sides, both rings)
    q+=cross(800,864)
    for a in range(4): q.append(transform(lambda x,y:(x,y),[box(796,845,804,848),box(796,880,804,883),box(781,860,784,868),box(816,860,819,868)][a]))
    q+=[cor((800,845),(800,816),(816,800),(884,800)),cor((781,864),(752,864),(736,880),(736,948))]
    q+=[cor((819,864),(848,864),(864,880),(864,912),(880,928),(930,928)),cor((800,883),(800,912),(816,928),(848,928),(864,944),(864,994))]
    P+=[rotg(g,k) for g in q]
    ld=[[(883,794),(893,794),(893,765),(963,765),(963,794),(973,794)],
        [(973,806),(963,806),(963,835),(934,835),(934,845)],
        [(883,806),(893,806),(893,835),(922,835),(922,845)]]
    L+=[[rot(p,k) for p in l] for l in ld]
    T+=[[rot(p,k) for p in l] for l in [[(912,934),(924,934)],[(934,934),(932,934)]]]
P+=cross(928,992)
for s in (1,-1):
    f=lambda p:(p[0],992+s*(p[1]-992))
    P+=[cor(*map(f,[(1106,864),(1120,878),(1120,900)]))] if 0 else []
    P+=[cor(*map(f,[(1120,900),(1120,880),(1136,864),(1168,864),(1184,880),(1184,912),(1200,928),(1248,928),(1248,970)]))]
P+=[box(1229,979,1267,1005),box(1235,973,1261,1011),box(1244,970,1252,973),box(1244,1011,1252,1014),box(1267,988,1270,996),
    cor((1270,992),(1296,992),(1312,1008),(1312,1091)),box(1308,1091,1316,1094),
    box(1299,1094,1325,1145),box(1293,1101,1331,1139),box(1308,1145,1316,1148),cor((1312,1148),(1312,1219)),
    box(1290,1116,1293,1124),cor((1280,1120),(1290,1120))]
rnd=lambda g:transform(lambda x,y:([round(v) for v in x],[round(v) for v in y]),g)
U=unary_union([rnd(g).buffer(0) for g in P])
U=rnd(U.simplify(0.3)); assert U.geom_type=='Polygon' and U.is_valid,(U.geom_type,)
def clean(r):
    c=list(r.coords)[:-1];n=len(c)
    return [(int(b[0]),int(b[1])) for a,b,d in ((c[i-1],c[i],c[(i+1)%n]) for i in range(n)) if (b[0]-a[0])*(d[1]-b[1])!=(b[1]-a[1])*(d[0]-b[0])]
rings=[clean(U.exterior)]+[clean(r) for r in U.interiors]
d=lambda c,z=False:'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')
opens=[{(1306,1219),(1318,1219)},{(1280,1114),(1280,1126)}]
walls=[]
e=rings[0];n=len(e);cuts=[i for i in range(n) if {e[i],e[(i+1)%n]} in opens]
assert len(cuts)==2,cuts
a,b=cuts
walls.append(e[a+1:b+1]);walls.append(e[b+1:]+e[:a+1])
out=[];i=[0,0]
def el(l,cls,pts,z=False,kind='wall',x=''):
    if kind=='floor': idd='floor-'+x 
    else: i[kind=='ledge']+=1; idd=f'{kind}-{i[kind=="ledge"]}'
    return f'<path id="{idd}" class="{cls}" data-layer="{l}" d="{pts if isinstance(pts,str) else d(pts,z)}"/>'
B='rm-s-wall_built';F='rm-f-floor_built'
g1=[el('floor-L0',F,' '.join(d(r,1) for r in rings),kind='floor',x='1').replace('/>',' fill-rule="evenodd"/>')]
g1+=[el('walls',B,w) for w in walls]+[el('walls',B,r,1) for r in rings[1:]]+[el('walls',B,t) for t in T]+[el('walls',B,l,kind='ledge') for l in L]
g2=[el('floor-L1',F,[(1293,1101),(1299,1101),(1299,1139),(1293,1139)],1,'floor','2'),el('walls',B,[(1299,1101),(1299,1139)],kind='ledge'),
 el('context',F,[(1306,1219),(1318,1219),(1318,1254),(1306,1254)],1,'floor','3'),
 el('context',F,[(1280,1114),(1280,1126),(1246,1126),(1246,1114)],1,'floor','4')]
s=open('drawing.svg').read()
s=s.replace('</svg>',f'<g id="necropolis-halls" data-name="Necropolis halls">\n'+'\n'.join(g1)+'\n</g>\n<g id="east-hall" data-name="East hall">\n'+'\n'.join(g2)+'\n</g>\n</svg>')
open('out/drawing.svg','w').write(s)
print(len(rings),[len(r) for r in rings],U.area/2.56)
