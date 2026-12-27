import sys;sys.path.insert(0,'scratch')
import numpy as np,re
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union,split
import ways as W
w,m,lab=W.run()
X0,Y0=W.X0,W.Y0
def poly(mask):
    r=[]
    for j in range(mask.shape[0]):
        row=np.flatnonzero(np.diff(np.concatenate([[0],mask[j].astype(np.int8),[0]])))
        r+= [box(X0+a/2,Y0+j/2,X0+b/2,Y0+j/2+.5) for a,b in zip(row[::2],row[1::2])]
    return unary_union(r)
def smooth(g,o,grow=1.6,tol=1.1):
    g=g.buffer(o).buffer(-2*o).buffer(o+grow)
    return g.simplify(tol)
def parts(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
def R(ring): 
    out=[]
    for x,y in ring.coords[:-1]:
        p=(round(x),round(y))
        if not out or out[-1]!=p: out.append(p)
    return out
main=smooth(poly(nd.binary_closing(w,iterations=2)),1.2)
main=max(parts(main),key=lambda g:g.area)
rings=[R(main.exterior)]+[R(i) for i in main.interiors if Polygon(i).area>300 and not Polygon(i).intersects(Point(782,1136).buffer(9)) and not Polygon(i).intersects(Point(1264,1136).buffer(9))]
print('holes',[ (tuple(round(v) for v in Polygon(r).bounds),round(Polygon(r).area)) for r in rings[1:]])
print('dropped',[tuple(round(v) for v in i.bounds) for i in main.interiors if [1 for r in rings[1:] if Polygon(r).equals(Polygon(i))]==[]])
# openings: nearest boundary points replaced by the given mouth
op=[]
def mouth(p,q):
    """make p and q vertices of the outline, straight between them"""
    best=None
    for k,r in enumerate(rings):
        L=LineString(r+[r[0]]);d=L.distance(Point(p))+L.distance(Point(q))
        if best is None or d<best[0]: best=(d,k,L)
    d,k,L=best;r=rings[k];n=L.length
    a,b=L.project(Point(p)),L.project(Point(q))
    if (b-a)%n>n/2: a,b,p,q=b,a,q,p
    keep=[]
    pos=[L.project(Point(v)) for v in r]
    pos[0]=0
    keep=[(( t-b)%n,v) for t,v in zip(pos,r) if (t-b)%n < (a-b)%n]
    keep.sort()
    nr=[q]+[v for _,v in keep if v not in(p,q)]+[p]
    rings[k]=nr;op.append((p,q));print('mouth',p,q,'moved %.1f'%d)
cavesF={
 'cave-alzadaal':dict(m=((812,776),(820,776)),a=[(812,776),(812,756),(816,750),(826,748),(866,748)],b=[(820,776),(820,758),(824,756),(866,756)],
    ctx=[(866,748),(877,748),(883,752),(885,778),(877,778),(877,758),(875,756),(866,756)]),
 'cave-aydeewa-west':dict(m=((876,934),(884,934)),a=[(876,934),(876,915),(880,909),(897,908)],b=[(884,934),(884,919),(888,916),(897,916)],
    ctx=[(897,908),(936,908),(940,905),(940,896),(948,896),(948,908),(943,915),(936,916),(897,916)]),
 'cave-aydeewa-east':dict(m=((1163,934),(1172,934)),a=[(1163,934),(1163,917),(1160,915),(1152,915)],b=[(1172,934),(1172,913),(1167,908),(1152,908)],
    ctx=[(1152,908),(1113,908),(1109,904),(1108,896),(1101,896),(1101,908),(1107,915),(1152,915)]),
 'cave-halvung':dict(m=((805,1003),(805,1013)),a=[(805,1003),(767,1004)],b=[(805,1013),(767,1013)],
    ctx=[(767,1004),(754,1004),(749,1009),(749,1034),(756,1034),(756,1013),(767,1013)]),
}
for n,c in cavesF.items(): mouth(*c['m'])
def tidy(b,new=()):
    for k,r in enumerate(rings):
        i=[n for n,(x,y) in enumerate(r) if b[0]<=x<=b[2] and b[1]<=y<=b[3]]
        if i:
            s=max(i)+1 if max(i)-min(i)<len(r)/2 else None
            assert s; rings[k]=r[:min(i)]+list(new)+r[s:]; print('tidy',b,[r[n] for n in i]); return
tidy((1048,1023,1066,1034))
tidy((998,1058,1006,1064),[(1001,1060)])
# straight cuts
def cutline(x0,y0,x1,y1): return LineString([(x0,y0),(x1,y1)])
P=Polygon(rings[0],rings[1:])
if not P.is_valid: print('INVALID');
def clip(P,b): 
    g=P.intersection(b); return g
full=P
exitS=box(1000,1274,1070,1400); exitE=box(1150,1200,1260,1330); lim=box(0,1240,1190,2048)
hid=box(1167,1030,1191,1056)
north=box(830,700,900,764)
def ints(g):
    g=max(parts(g),key=lambda q:q.area)
    f=lambda r:[p for i,p in enumerate([(round(x),round(y)) for x,y in r.coords[:-1]]) ]
    return [f(g.exterior)]+[f(i) for i in g.interiors]
def d(rs): return ' '.join('M'+' L'.join('%d,%d'%p for p in r)+' Z' for r in rs)
def pl(r): return 'M'+' L'.join('%d,%d'%p for p in r)
ctxS,ctxE=P.intersection(exitS),P.intersection(exitE).intersection(lim)
cov=P.intersection(hid)
nroom=P.intersection(north)
floor=P.difference(unary_union([exitS,box(1150,1200,1300,1330),hid,north]))
floors=[ints(q) for q in parts(floor) if q.area>30]; print('floor pieces',[tuple(round(v) for v in q.bounds) for q in parts(floor)])
# walls: boundary runs without mouths, exits, covered strip
rm=unary_union([LineString(o).buffer(.4) for o in op]+[exitS,box(1150,1200,1300,1330),hid])
walls=[]
for r in [list(P.exterior.coords)]+[list(i.coords) for i in P.interiors]:
    g=LineString(r).difference(rm); g=parts(g)
    if len(g)>1 and g[0].coords[0]==g[-1].coords[-1]:
        g=[LineString(list(g[-1].coords)+list(g[0].coords)[1:])]+g[1:-1]
    for l in g:
        c=[(round(x),round(y)) for x,y in l.coords]; c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
        if len(c)>1: walls.append(c)
print('walls',[(len(c),c[0],c[-1]) for c in walls])
# covered strip sides
sides=[]
for l in parts(LineString(P.exterior.coords).intersection(hid))+[q for i in P.interiors for q in parts(LineString(i.coords).intersection(hid))]:
    if l.length>5: sides.append([(round(x),round(y)) for x,y in l.coords])
G={}
cnt={}
def add(a,s):
    k=re.search(r'id="(floor|wall|ledge|room)-',s)[1]; cnt[k]=cnt.get(k,0)+1
    G.setdefault(a,[]).append(re.sub(r'id="[^"]*"','id="%s-%d"'%(k,cnt[k]),s,count=1))
for i,f in enumerate(floors,1): add('ways','<path id="floor-%d" data-layer="floor-L0" class="rm-f-floor_field" d="%s"/>'%(i,d(f)))
add('north-field','<path id="floor-north" data-layer="floor-L1" class="rm-f-floor_field" d="%s"/>'%d(ints(nroom)))
add('hidden-way','<path id="floor-hidden-way" data-layer="floor-L0" class="rm-f-paper" d="%s"/>'%d(ints(cov)))
for i,s in enumerate(sides,1): add('hidden-way','<path id="wall-hidden-way-%d" data-layer="walls" class="rm-s-trail" d="%s"/>'%(i,pl(s)))
add('exit-wajaom','<path id="floor-exit-wajaom" data-layer="context" data-covered="no" class="rm-f-floor_field" d="%s"/>'%d(ints(ctxS)))
add('exit-al-zahbi','<path id="floor-exit-al-zahbi" data-layer="context" data-covered="no" class="rm-f-floor_field" d="%s"/>'%d(ints(ctxE)))
for i,c in enumerate(walls,1): add('ways','<path id="wall-%d" data-layer="walls" class="rm-s-wall" d="%s"/>'%(i,pl(c)+(' Z' if 0 else '')))
for n,c in cavesF.items():
    add(n,'<path id="floor-%s" data-layer="floor-L0" class="rm-f-paper" d="%s"/>'%(n,d([c['a']+c['b'][::-1]])))
    for k in 'ab': add(n,'<path id="wall-%s-%s" data-layer="walls" class="rm-s-trail" d="%s"/>'%(n,k,pl(c[k])))
    add(n,'<path id="floor-%s-past" data-layer="context" class="rm-f-paper" data-covered="yes" d="%s"/>'%(n,d([c['ctx']])))
add('watchtower-east','<path id="floor-wt" data-layer="interiors" data-sub-area="watchtower-east" class="rm-s-room" d="M1252,1138 L1252,1142 L1258,1148 L1270,1148 L1276,1142 L1276,1130 L1270,1124 L1258,1124 L1252,1130 L1252,1134"/>')
# pit with the pond
pit=[(931,936),(939,933),(947,936),(954,935),(955,945),(951,954),(943,958),(935,953),(931,947)]
add('ways','<path id="wall-x" data-layer="walls" class="rm-s-wall" d="M%d,%d L%d,%d"/>'%(min(rings[0],key=lambda p:(p[0]-933)**2+(p[1]-937)**2)+min(rings[0],key=lambda p:(p[0]-954)**2+(p[1]-936)**2)))
# beaches
T=(W.s<33)&~W.bad
l2,_=nd.label(nd.binary_opening(T))
def beach(x,y,b):
    q=l2==l2[(y-Y0)*2,(x-X0)*2]
    g=smooth(poly(nd.binary_closing(q,iterations=2)),1.5,1.6,1.5).intersection(b); g=max(parts(g),key=lambda k:k.area); return Polygon(R(g.exterior))
nb=beach(860,650,box(700,600,1000,729)); wb=beach(735,870,box(664,780,770,962))
print('beaches',nb.bounds,wb.bounds, R(nb.exterior), R(wb.exterior))
coast=open('scratch/coast.txt').read().strip().split('\n')
for i,l in enumerate(coast,1): add('coast','<path id="wall-coast-%d" data-layer="walls" class="rm-s-wall" d="%s"/>'%(i,pl([tuple(map(int,p.split(','))) for p in l.split()])))
CL=[LineString([tuple(map(int,p.split(','))) for p in l.split()]) for l in coast]
land=Polygon(CL[0].coords).buffer(0)
def tocoast(b):
    q=b.union(b.buffer(4,join_style=2).intersection(CL[0].buffer(6)))
    q=q.buffer(1).buffer(-1).intersection(land).difference(P.buffer(.5))
    q=max(parts(q),key=lambda k:k.area).simplify(.8)
    return Polygon(R(q.exterior))
nb,wb=tocoast(nb),tocoast(wb)
for n,b in(('north-beach',nb),('west-beach',wb)):
    add(n,'<path id="floor-%s" data-layer="floor-L0" class="rm-f-floor_field" data-unreached="1" d="%s"/>'%(n,d([R(b.exterior)])))
    e=LineString(b.exterior.coords).difference(unary_union([c.buffer(1.5) for c in CL])).difference(P.buffer(3))
    from shapely.ops import linemerge
    e=linemerge(e) if hasattr(e,'geoms') else e
    for i,l in enumerate([q for q in parts(e) if q.length>8],1):
        add(n,'<path id="ledge-%s-%d" data-layer="walls" class="rm-s-wall" data-unreached="1" d="%s"/>'%(n,i,pl([(round(x),round(y)) for x,y in l.coords])))
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
names={'ways':'Ways','north-field':'North Field','hidden-way':'Hidden Way','watchtower-east':'East Watchtower'}
body=''
for a in ['coast','north-beach','west-beach']+list(cavesF)+['exit-wajaom','exit-al-zahbi','hidden-way','ways','north-field','watchtower-east']:
    body+='<g id="%s" data-name="%s">\n%s\n</g>\n'%(a,names.get(a,a.replace('-',' ').title()),'\n'.join(G[a]))
open('out/drawing.svg','w').write(head+'\n'+body+'</svg>\n')
