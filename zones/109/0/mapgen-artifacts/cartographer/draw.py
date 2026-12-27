"""Floor and walls of 109/0 from the height map: the marsh is what lies under the banks."""
import sys, re, json
import numpy as np, shapely
sys.path.insert(0,'.')
import measure as M
from shapely.geometry import Polygon, MultiPolygon, box, LineString, Point, shape
from shapely.ops import unary_union, linemerge
LEVEL, TOL, R = -23.3, 1.4, 2.0
f,k,o=M.heights('marsh',400,400,1648,1648)
with np.errstate(invalid='ignore'): m=np.isfinite(f)&(f<LEVEL)
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda p:p.area)
raw=big(M.mask_polygon(m,k,o))
mounds=[Polygon(h).buffer(-.6).buffer(.6) for h in raw.interiors if 30<=Polygon(h).area<=1000]
raw=Polygon(raw.exterior,[h for h in raw.interiors if Polygon(h).area>1000])
g=big(raw.buffer(R).buffer(-2*R).buffer(R))
g=Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>1000])
# cut at the zone lines
for b in (box(500,1578,700,1700),box(1465,400,1600,560),box(1490,1340,1600,1500)):
    g=big(g.difference(b))
g=g.simplify(TOL)
rnd=lambda c:[(int(round(x)),int(round(y))) for x,y in c]
def ring(c):
    p=M._dedupe(rnd(c)); return p[:-1] if p[0]==p[-1] else p
rings=[ring(g.exterior.coords)]+[ring(h.coords) for h in g.interiors]
# the water: holes of the walkable floor lower than the shore
w=json.load(open('walkable.geojson')); fl=[shape(x['geometry']) for x in w['features']]
fl=[p for q in fl for p in getattr(q,'geoms',[q]) if isinstance(p,Polygon)]
P=Polygon(rings[0],rings[1:]); assert P.is_valid
water=[]
for p in fl:
    for h in p.interiors:
        h=Polygon(h)
        if h.area>1500 and P.contains(h.representative_point()): water.append(h)
print('water',[(round(h.area),[round(v) for v in h.bounds]) for h in water])
W=unary_union([h.buffer(2).buffer(-2) for h in water]).simplify(TOL)
F=P.difference(W)
F=big(F.buffer(-3).buffer(3.6,join_style='mitre').intersection(P).difference(W))   # no thin rims behind the water
d=lambda pts,z=True:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
tr=[]
for t in re.findall(r'<path [^>]*>',open('walls.svg').read()):
    q=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r' d="([^"]*)"',t)[1])]
    if len(q)>1: tr.append((re.search(r'id="([^"]*)"',t)[1],LineString(q)))
site=box(1390,715,1420,742); W2=[]; used=set()
for q in mounds:
    q=big(q)
    if q.intersects(site) or q.area<30: continue
    c=[(i,l) for i,l in tr if q.buffer(1.5).covers(l) and i not in used and i!='wall-t77994']
    x,y=q.representative_point().coords[0]; hh=float(np.nanpercentile(f[int((y-402)*k):int((y-398)*k),int((x-402)*k):int((x-398)*k)],90))
    print('mound' if c else 'NO TRACED LINE',[round(v) for v in q.bounds],round(q.area),round(hh,1))
    if hh>-20: continue    # a tree's crown
    i=max(c,key=lambda x:x[1].length)[0] if c else None
    if i: used.add(i)
    if i=='wall-t6f5a0': continue    # F001: it plugs the mouth of a way
    p=ring(q.simplify(.8).exterior.coords); W2.append((i,p)); 
    if not P.contains(Polygon(p)): print('mound over wall',q.bounds)
    F=F.difference(Polygon(p))
hut=[(1408,721),(1415,729),(1405,738),(1398,730)]
F=big(F.difference(Polygon(hut)))
print('mounds',len(W2),'with traced id',len(used))
Fr=[ring(F.exterior.coords)]+[ring(h.coords) for h in F.interiors if Polygon(h).area>12]
bad=Polygon(Fr[0],Fr[1:]); print('floor valid',bad.is_valid,round(bad.area),'points',sum(map(len,Fr)))
# open the outer ring at the exits
r=rings[0]; n=len(r); cuts=[]
E={'z310':lambda a,b:a[1]==b[1]==1578 and a[0]<620,'z312':lambda a,b:a[0]==b[0]==1465 and a[1]<520,'z314':lambda a,b:a[0]==b[0]==1490 and a[1]>1340}
ctx=[]
for i in range(n):
    a,b=r[i],r[(i+1)%n]
    for z,t in E.items():
        if t(a,b):
            cuts.append(i); L=34
            q=[a,b]; q+=[(b[0],b[1]+L),(a[0],a[1]+L)] if z=='z310' else [(b[0]+L,b[1]),(a[0]+L,a[1])]
            ctx.append((z,q)); print(z,a,b)
assert len(cuts)==3,cuts
walls=[]
for j,c in enumerate(cuts):
    e=cuts[(j+1)%3]; s=(c+1)%n; pts=[r[s]]
    while s!=e: s=(s+1)%n; pts.append(r[s])
    walls.append(d(pts,False))
walls+= [d(x) for x in rings[1:]]
out=['<g id="marsh" data-name="Pashhow Marshlands">',
 f'<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" fill-rule="evenodd" d="{" ".join(map(d,Fr))}"/>']
for i,(z,q) in enumerate(ctx,2): out.append(f'<path id="floor-{i}" data-layer="context" class="rm-f-floor_field" d="{d(q)}"/>')
for i,x in enumerate(walls,1): out.append(f'<path id="wall-{i}" data-layer="walls" class="rm-s-wall" d="{x}"/>')
for j,(i,p) in enumerate(W2,len(walls)+1): out.append(f'<path id="{i or "wall-%d"%j}" data-layer="walls" class="rm-s-wall" d="{d(p)}"/>')
out+=['</g>','<g id="outpost" data-name="Outpost">','<path id="wall-t77994" data-layer="walls" class="rm-s-wall_built" d="'+d(hut)+'"/>','</g>']
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'+'\n'.join(out)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
print('wall points',[x.count(',') for x in walls])
