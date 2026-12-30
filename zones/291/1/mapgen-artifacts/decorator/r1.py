# r1: moves the large bamboos whose true shape (leaves too) is not clear of walls, floor and water; starts from decor.svg
import re
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
from shapely import affinity
src=open('scratch/r0.py').read(); s=open('decor.svg').read(); dr=open('drawing.svg').read()
exec(src[src.index('def d(pts)'):src.index('floor=unary')]); exec(re.search(r'^WOOD=.*$',src,re.M)[0])
floor=unary_union([poly(t) for t in re.findall(r'id="floor-[^"]*"[^>]*d="([^"]+)"',dr)])
lines=unary_union([LineString(pts(m)) for m in re.findall(r'<polyline[^>]*points="([^"]+)"',dr)])
water=unary_union([poly(t) for t in re.findall(r'id="water\.[^"]*"[^>]*d="([^"]+)"',s)])
domes=unary_union([Point(*c).buffer(r) for *c,r in ((744,968,62),(818,1298,62),(751,1622,62),(1054,807,32))])
def glyph(n):
    t=re.search(r'<symbol.*?<path[^>]* d="([^"]+)"',open(f'style/stencils/{n}.svg').read(),re.S)[1]; G=[]
    for sp in t.split('Z'):
        v=[]
        for c,a in re.findall(r'([MLQ])([^MLQ]*)',sp):
            n_=[float(k) for k in re.findall(r'-?[\d.]+',a)]; q=[tuple(n_[i:i+2]) for i in range(0,len(n_),2)]
            if c=='Q':
                for i in range(0,len(q),2):
                    p0=v[-1]; p1,p2=q[i],q[i+1]
                    v+=[tuple((1-u)**2*p0[k]+2*u*(1-u)*p1[k]+u*u*p2[k] for k in (0,1)) for u in (.25,.5,.75,1)]
            else: v+=q
        if len(v)>2: G.append(Polygon(v).buffer(0))
    return unary_union(G)
SH={n:glyph(n) for n in ('bamboo-1','bamboo-2')}
A={}
for t,i,n in re.findall(r'(<use id="(bamboo-\d+)" href="#rm-(bamboo-\d)"[^>]*/>)',s):
    x,y,w=(float(re.search(rf' {k}="([\d.]+)"',t)[1]) for k in ('x','y','width')); f=re.search(r'translate\(([\d.]+)',t)
    k=w/{'bamboo-1':60,'bamboo-2':38}[n]; g=affinity.translate(affinity.scale(SH[n],k,k,origin=(0,0)),x,y)
    if f: g=affinity.translate(affinity.scale(g,-1,1,origin=(0,0)),float(f[1]),0)
    A[i]=[t,g,x,y,f and float(f[1]),n]
hard=unary_union([floor,water,domes,lines.buffer(1.5)])
D=lambda g:g.distance(hard)
moved=[]
for i,a in A.items():
    if D(a[1])>=1.8: continue
    M=4.5
    others=unary_union([b[1].convex_hull for j,b in A.items() if j!=i]); best=None
    for M in (4.5,4,3.5,3,2.5,2):
        for dx in range(-40,41):
            for dy in range(-40,41):
                c=dx*dx+dy*dy
                if best and c>=best[0]: continue
                g=affinity.translate(a[1],dx,dy)
                if D(g)>=M and not g.intersects(others): best=(c,dx,dy,g)
        if best: break
    print(i,a[5],'clearance was',round(D(a[1]),1),'move',best and best[1:3],'margin',M)
    if not best: continue
    _,dx,dy,g=best; t=a[0]
    t2=t.replace(f' x="{a[2]:.1f}"',f' x="{a[2]+dx:.1f}"').replace(f' y="{a[3]:.1f}"',f' y="{a[3]+dy:.1f}"')
    if a[4]: t2=re.sub(r'translate\([\d.]+',f'translate({a[4]+2*dx:g}',t2)
    if a[4]:   # mirrored: x runs the other way before the mirror
        t2=t2.replace(f' x="{a[2]+dx:.1f}"',f' x="{a[2]+dx:.1f}"')
    assert t2!=t; s=s.replace(t,t2); a[1]=g; moved.append(i)
print('moved',moved,'least clearance',min(round(D(a[1]),1) for a in A.values()))
wp=Polygon(WOOD).buffer(0); base=wp
for a in A.values():
    h=box(*a[1].bounds).buffer(3,join_style=2); c=h.centroid
    e=base.exterior.interpolate(base.exterior.project(c)); l=LineString([c,e]); l=LineString([c,(e.x+(e.x-c.x)*3/l.length,e.y+(e.y-c.y)*3/l.length)])
    wp=wp.difference(h).difference(l.buffer(1,cap_style=2))
wp=sorted([g for g in getattr(wp,'geoms',[wp]) if g.area>400],key=lambda g:-g.area); print('wood parts',len(wp),[len(g.interiors) for g in wp])
W=re.findall(r'<path id="wood\.bamboo[^>]*/>\n',s); 
new=''.join(f'<path id="wood.bamboo{"" if i==0 else f"-{i+1}"}" class="rm-s-wood" data-tree="bamboo" data-layer="decorations" d="{d(g.exterior.coords[:-1])}"/>\n' for i,g in enumerate(wp))
s=s.replace(W[0],new,1)
for w in W[1:]: s=s.replace(w,'',1)
open('out/decor.svg','w').write(s)
