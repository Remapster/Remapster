import sys; sys.path[:0]=['.','scratch']
import re, numpy as np, measure, shapely
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, Point, box, MultiLineString, MultiPolygon
from shapely.ops import unary_union, linemerge
X0,Y0=320,480
src=open('drawing.svg').read()            # the last run's drawing
def el(i): return re.search(rf'<\w+ id="{i}"[^>]*>',src)[0]
def D(t): return re.search(r' d="([^"]+)"',t)[1]
def subs(d): return [[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',x)] for x in d.split('M')[1:]]
def parts(g): return [p for p in getattr(g,'geoms',[g]) if not p.is_empty]
w=np.load('scratch/way1.npy'); w2=np.pad(np.repeat(np.repeat(w,2,0),2,1).astype(float),20)
m=nd.gaussian_filter(w2,2.6)>.5
P=measure.mask_polygon(m,2,(X0-10,Y0-10))
P=P.buffer(-1.5).buffer(3).buffer(-1.5)
P=unary_union([p for p in parts(P) if p.area>300])
ponds=[Polygon(r) for r in subs(D(el('floor-1'))) if 250<Polygon(r).area<420 and len(r) in (8,10)]
ponds=[p for p in ponds if any(p.distance(Point(q))<3 for q in ((979,1392),(880,1427),(1263,1011),(1199,908)))]; print('ponds',len(ponds))
# the wall runs round the far side of a pond
P=unary_union([P]+[unary_union([p.buffer(3),*[p.buffer(9).intersection(P).buffer(.1)]]).convex_hull.intersection(p.buffer(5)) for p in ponds if P.buffer(3).intersects(p)])
P=P.simplify(1.8)
P=shapely.set_precision(P,1)
P=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>500]) for p in parts(P)])
# tunnels: L0 floors; the way reaches their mouth
T={}
for i in range(5,32,2):
    q=Polygon(subs(D(el(f'floor-{i}')))[0]); T[i]=q
    c=list(q.exterior.coords)[:-1]; e=min((LineString((a,b)) for a,b in zip(c,c[1:]+c[:1]) if Point(a).distance(Point(b))>5 and Point(a).distance(Point(b))<12),key=lambda l:l.distance(P)+l.centroid.distance(P))
    d=e.distance(P); print('mouth',i,[tuple(map(int,x)) for x in e.coords],round(d,1),'in way',round(q.intersection(P).area))
    e_=LineString([e.interpolate(.0,True),e.interpolate(1,True)])
    a=P.intersection(e.centroid.buffer(max(d,1)+7))
    if d<25: P=unary_union([P,unary_union([e_,a]).convex_hull.intersection(e.centroid.buffer(d+9))])
    T[i]=(q,e)
P=shapely.set_precision(P,1); tun=unary_union([q for q,e in T.values()]); P=P.difference(tun)
P=unary_union([p for p in parts(P) if p.area>300]); P=shapely.set_precision(P,1)
# exits
N=box(1300,600,1400,766); E_=box(1548,780,1700,870)
ctxN=P.intersection(N); ctxE=P.intersection(E_); F=P.difference(unary_union([N,E_]))
pond=unary_union(ponds); Ff=shapely.set_precision(F.difference(pond),1)
print('floors',[ [round(v) for v in p.bounds]+[round(p.area)] for p in parts(Ff)]); print('N',ctxN.bounds,'E',ctxE.bounds)
openings=unary_union([e.buffer(1.2,cap_style='flat') for q,e in T.values()]+[N,E_])
f=lambda c:[tuple(map(round,p)) for p in c]
walls=[]
for p in parts(F):
    for r in [p.exterior,*p.interiors]:
        g=LineString(r.coords).difference(openings); g=linemerge(g) if g.geom_type!='LineString' else g
        gs=parts(g)
        # join a ring cut at its start
        for l in gs:
            if l.length>4: walls.append(l)
def dd(l,close=False):
    c=f(l.coords); o=[c[0]]
    for x in c[1:]:
        if x!=o[-1]: o.append(x)
    z=o[0]==o[-1]; o=o[:-1] if z else o
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if z else '')
def pd(p): return ' '.join(dd(r) for r in [p.exterior,*p.interiors])
# areas
A={'giwahb-watchtower':(784,640),'northern-way':(960,800),'bhaflau-way':(1360,800),'al-zahbi-road':(1500,850),'eastern-watchtower':(1600,950),'northeast-woods':(1170,900),'judenah':(1390,1140),'ghuluf-watchtower':(450,980),'western-woods':(640,1100),'halvung-hollow':(530,1230),'central-woods':(1020,1100),'eastern-woods':(1200,1300),'southern-woods':(880,1500),'mamook-woods':(600,1450),'southwest-ridge':(650,1700),'southeast-hollow':(1000,1590),'hazklah-islet':(1280,1690)}
names=dict(re.findall(r'<g id="([^"]+)" data-name="([^"]+)"',src))
grp={k:[] for k in names}
fl=lambda i,p,layer='floor-L0',extra='':f'<path id="{i}" class="rm-f-floor_field" data-layer="{layer}" fill-rule="evenodd"{extra} d="{pd(p)}"/>'
for n,p in enumerate(sorted(parts(Ff),key=lambda p:-p.area)): grp['ground'].append(fl('floor-'+str([1,2,34,35,36,37,38,39,40][n]),p))
grp['bhaflau-way'].append(fl('floor-3',max(parts(ctxN),key=lambda p:p.area),'context',' data-covered="no"')); grp['al-zahbi-road'].append(fl('floor-4',max(parts(ctxE),key=lambda p:p.area),'context',' data-covered="no"'))
for t in re.findall(r'<\w+ id="[^"]+"[^>]*>',re.search(r'<g id="coast".*?</g>',src,re.S)[0]): grp['coast'].append(t) if 'data-name' not in t else 0
for t in re.findall(r'<path id="[^"]+"[^>]*>',re.search(r'<g id="tunnels".*?</g>',src,re.S)[0]): grp['tunnels'].append(t)
grp['giwahb-watchtower'].append(el('wall-t65229')); grp['ghuluf-watchtower'].append(el('wall-329')); grp['eastern-watchtower'].append(el('floor-33'))
k=400
for l in walls:
    c=l.centroid; a=min(A,key=lambda a:Point(A[a]).distance(l)+.3*Point(A[a]).distance(c)); grp[a].append(f'<path id="wall-{k}" class="rm-s-wall" data-layer="walls" d="{dd(l)}"/>'); k+=1
ledge=LineString([(684,1657),(706,1656),(714,1654),(719,1647),(724,1645),(730,1639)])
ledge=max(parts(ledge.intersection(F)),key=lambda l:l.length); print('ledge',list(ledge.coords))
def onwall(p):
    l=min(walls,key=lambda l:l.distance(Point(p))); v=min(l.coords,key=lambda q:Point(q).distance(Point(p))); return v if Point(v).distance(Point(p))<5 else l.interpolate(l.project(Point(p))).coords[0]
c=list(ledge.coords); c[0]=onwall(c[0]); c[-1]=onwall(c[-1]); grp['southwest-ridge'].append(f'<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="{dd(LineString(c))}"/>')
print('walls',len(walls),sum(len(l.coords) for l in walls))
head=src[:src.index('<g id=')]
out=head+'\n'.join(f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(v)+'\n</g>' for g,v in grp.items() if v)+'\n</svg>\n'
open('out/drawing.svg','w').write(out)
