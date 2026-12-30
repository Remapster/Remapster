"""Take the rm-hill stencils out of out/decor.svg and set clumps of bushes. Run from decor-in."""
import re, math
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union
from shapely.affinity import translate
d=open('drawing.svg').read(); p='out/decor.svg'; s=open('decor.svg',newline='').read()
def subs(t):
    return [[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m)] for m in t.split('M')[1:]]
def attr(e,a): return (re.search(r'\b'+a+r'="([^"]*)"',e) or [0,''])[1]
bad=[]
for e in re.findall(r'<path[^>]*>',d):
    for q in subs(attr(e,' d'.strip())):
        if 'rm-f-' in attr(e,'class'):
            # floor-1 has the island as a hole: handled by even-odd below
            pass
        else: bad.append(LineString(q).buffer(5.5))
def eo(q):
    r=Polygon()
    for x in q:
        if len(x)>2: r=r.symmetric_difference(Polygon(x).buffer(0))
    return r
for e in re.findall(r'<path[^>]*>',d):
    if 'rm-f-' in attr(e,'class'): bad.append(eo(subs(attr(e,'d'))).buffer(5))
sea=re.search(r'<path id="water-sea"[^>]*>',s)[0]
bad.append(eo(subs(attr(sea,'d'))).buffer(4))
bad.append(box(932,1120,956,1184).buffer(3))         # exit arrow
bad.append(box(1178,749,1318,784).buffer(4))         # Hediva Isle
bad=unary_union(bad)
SZ={1:(88,54,44,51),2:(62,41,31,38),3:(32,25,16,23)}
def outline(k):
    t=open(f'style/stencils/bush-{k}.svg').read()
    q=re.search(r'class="rm-f-floor_field" d="([^"]*)"',t)[1]
    pts=[]
    for c,a in re.findall(r'([MLQ])([^MLQZ]*)',q):
        v=list(map(float,a.split())); v=list(zip(v[::2],v[1::2]))
        if c=='Q':
            a0=pts[-1]; pts+=[tuple(.25*a0[u]+.5*v[0][u]+.25*v[1][u] for u in (0,1)),v[1]]
        else: pts+=v
    return Polygon([(x-SZ[k][2],y-SZ[k][3]) for x,y in pts]).buffer(1.2).simplify(.4)
O={k:outline(k) for k in SZ}
from shapely.affinity import scale
from shapely.prepared import prep
from functools import lru_cache
SC=[1,.93,1.06,.9,1.03,.96]
pb=prep(bad)
@lru_cache(None)
def base(k,ci,m): return scale(O[k],SC[ci]*(-1 if m else 1),SC[ci],origin=(0,0))
def cy(k): return -SZ[k][1]*.42
# group, centre of the game map's cluster, sizes wanted
C=[('hediva-coast',1064,741,[2,3,3]),
('hediva-coast',1020,826,[3,3]),
('hediva-coast',1138,812,[2,3,3,3]),
('hediva-coast',1120,868,[2,3,3]),
('hediva-coast',932,856,[2,3,3]),
('hediva-coast',890,905,[2,3,2,3]),
('hollow',978,918,[3,3]),
('hollow',1012,966,[2,3,3]),
('hediva-coast',1168,892,[2,3,3]),
('hediva-coast',1104,955,[3,3,3]),
('hediva-coast',1204,1020,[3,3]),
('hediva-coast',1180,1046,[2,3,3]),
('hediva-coast',1096,1038,[1,2,3,3]),
('hediva-coast',908,1074,[1,3,3]),
('hediva-coast',1032,1108,[2,3,3]),
('hediva-coast',854,1118,[3,3]),
('hediva-coast',898,1156,[2,3,3])]
def ok(k,ci,m,x,y,here,done):
    q=translate(base(k,ci,m),x,y)
    if pb.intersects(q): return
    if any(q.distance(o)<5 for o in done): return
    if here:
        f=[q.intersection(o).area/min(q.area,o.area) for o in here]
        if not .1<max(f)<.42: return
    return q
def grow(cx,cyy,ks,first,done):
    here=[];ci0=len(done)
    for i,k in enumerate(ks):
        best=None
        for m in ((i+ci0)%2,1-(i+ci0)%2):
            ci=(i*2+ci0)%6
            if i==0: cand=[first]
            else:
                cand=[(here[0][1]+dx,here[0][2]+dy) for dx in range(-66,67,4) for dy in range(-32,33,4)]
            for x,y in cand:
                r=math.hypot(x-cx,y+cy(k)-cyy)+ (3 if here and m==here[-1][5] else 0)
                if best and r>=best[0]: continue
                if here and any(math.hypot(x-h[1],y-h[2])<13 for h in here): continue
                q=ok(k,ci,m,x,y,[h[3] for h in here],done)
                if q is not None: best=(r,x,y,q,k,m,ci)
        if best: here.append(best)
        elif i==0: return []
    return here
out={};n=0;done=[]
for g,cx,cyy,ks in C:
    best=None
    pos=sorted((math.hypot(dx,dy),dx,dy) for dx in range(-32,33,4) for dy in range(-32,33,4))
    for alt in (ks,[2 if k==1 else k for k in ks],[3]*max(2,len(ks))):
        for r,dx,dy in pos:
            if best and r+0>=best[0]: break
            h=grow(cx,cyy,alt,(cx+dx,round(cyy+dy-cy(alt[0]))),done)
            if len(h)<2: continue
            sc=r+25*(len(ks)-len(h))+(0 if alt==ks else 14)
            if best is None or sc<best[0]: best=(sc,h)
    if not best: print('NO ROOM',g,cx,cyy); continue
    u=unary_union([h[3] for h in best[1]])
    print(g,(cx,cyy),'kinds',[h[4] for h in best[1]],'middle',[round(v) for v in u.centroid.coords[0]],'clear',round(u.distance(bad),1))
    done+=[h[3] for h in best[1]]
    for _,x,y,q,k,m,ci in best[1]:
        n+=1; w,hh,ax,ay=[v*SC[ci] for v in SZ[k]]
        t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
        out.setdefault(g,[]).append((y,f'<use id="scrub-{n}" data-layer="decorations" href="#rm-bush-{k}" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w:.1f}" height="{hh:.1f}"{t}/>'))
s,m=re.subn(r'<use id="hill-\d+"[^>]*/>\n','',s); assert m==23
for g,l in out.items():
    i=s.index('</g>',s.index(f'<g id="{g}"')); s=s[:i]+''.join(e+'\n' for _,e in sorted(l))+s[i:]
open(p,'w',newline='').write(s); print(n)
